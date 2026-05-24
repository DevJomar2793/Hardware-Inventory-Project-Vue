"""
database.py — Centralized Database Connection Module
=====================================================
Supports three database backends controlled by environment variables:

    1. SQLite   — lightweight local development (default fallback)
    2. MySQL    — local / staging via PyMySQL driver
    3. PostgreSQL — production on Render via psycopg2 driver

Priority order when resolving the connection:
    DATABASE_URL  ➜  used as-is (Render / production)
    DATABASE_TYPE ➜  selects MYSQL_URL or SQLITE_URL
    (no vars set) ➜  falls back to local SQLite file

Environment variables (set in .env or host environment):
    DATABASE_TYPE   = sqlite | mysql | postgres
    DATABASE_URL    = full connection string (production / Render)
    MYSQL_URL       = mysql+pymysql://user:pass@host:port/dbname
    SQLITE_URL      = sqlite:///./my_database.db
"""

import os
import logging
from pathlib import Path

from sqlalchemy import create_engine, text
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# ---------------------------------------------------------------------------
# Logging — emits connection status to the console
# ---------------------------------------------------------------------------
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# ---------------------------------------------------------------------------
# Load .env file (if present) — python-dotenv is an optional dependency
# ---------------------------------------------------------------------------
try:
    from dotenv import load_dotenv

    env_path = Path(__file__).parent / ".env"
    if env_path.exists():
        load_dotenv(env_path)
        logger.info("✅ Loaded .env file from %s", env_path)
    else:
        logger.info("ℹ️  No .env file found at %s — using host environment", env_path)
except ImportError:
    logger.warning("⚠️  python-dotenv not installed — relying on host environment variables")

# ---------------------------------------------------------------------------
# Read environment variables
# ---------------------------------------------------------------------------
DATABASE_TYPE: str = os.getenv("DATABASE_TYPE", "sqlite").lower()        # sqlite | mysql | postgres
DATABASE_URL: str | None = os.getenv("DATABASE_URL")                     # Full URL (Render / prod)
MYSQL_URL: str | None = os.getenv("MYSQL_URL")                           # MySQL connection string
SQLITE_URL: str = os.getenv(
    "SQLITE_URL",
    f"sqlite:///{Path(__file__).parent / 'inventory.db'}",               # Default SQLite path
)

# ---------------------------------------------------------------------------
# Resolve the final connection URL
# ---------------------------------------------------------------------------

def _resolve_database_url() -> str:
    """
    Determine which database URL to use based on the following priority:

        1. DATABASE_URL is set         → use it (production / Render)
        2. DATABASE_TYPE == "mysql"     → use MYSQL_URL
        3. DATABASE_TYPE == "postgres"  → error if no DATABASE_URL
        4. Anything else (incl. sqlite) → use SQLITE_URL (safe fallback)

    Also handles Render's legacy ``postgres://`` scheme by converting it
    to ``postgresql://`` which SQLAlchemy requires.
    """

    # --- Priority 1: explicit DATABASE_URL (Render / production) -----------
    if DATABASE_URL:
        url = DATABASE_URL

        # Render sometimes provides the legacy "postgres://" scheme.
        # SQLAlchemy ≥ 1.4 requires "postgresql://".
        if url.startswith("postgres://"):
            url = url.replace("postgres://", "postgresql://", 1)

        # Ensure the psycopg2 driver is specified for PostgreSQL URLs
        if url.startswith("postgresql://"):
            url = url.replace("postgresql://", "postgresql+psycopg2://", 1)

        logger.info("🗄️  Using DATABASE_URL (production / Render)")
        return url

    # --- Priority 2: DATABASE_TYPE == "mysql" ------------------------------
    if DATABASE_TYPE == "mysql":
        if not MYSQL_URL:
            raise RuntimeError(
                "DATABASE_TYPE is set to 'mysql' but MYSQL_URL is not defined. "
                "Please set MYSQL_URL in your .env or environment."
            )
        logger.info("🗄️  Using MySQL database via MYSQL_URL")
        return MYSQL_URL

    # --- Priority 3: DATABASE_TYPE == "postgres" (without DATABASE_URL) ----
    if DATABASE_TYPE == "postgres":
        raise RuntimeError(
            "DATABASE_TYPE is set to 'postgres' but DATABASE_URL is not defined. "
            "Please set DATABASE_URL in your .env or environment."
        )

    # --- Priority 4: default fallback → SQLite -----------------------------
    logger.info("🗄️  Using SQLite database (local development): %s", SQLITE_URL)
    return SQLITE_URL


# Resolve once at module load
RESOLVED_DATABASE_URL: str = _resolve_database_url()

# ---------------------------------------------------------------------------
# Engine configuration — adapts connect_args per backend
# ---------------------------------------------------------------------------

def _build_engine_kwargs() -> dict:
    """
    Return a dict of keyword arguments for ``create_engine`` that are
    appropriate for the resolved database backend.
    """
    kwargs: dict = {
        "pool_pre_ping": True,  # Verify connections before checkout
    }

    if RESOLVED_DATABASE_URL.startswith("sqlite"):
        # SQLite requires check_same_thread=False when used with FastAPI
        # (which serves requests across multiple threads).
        kwargs["connect_args"] = {"check_same_thread": False}
    elif RESOLVED_DATABASE_URL.startswith("postgresql"):
        # Require SSL for Render-hosted PostgreSQL
        kwargs["connect_args"] = {"sslmode": "require"}
    # MySQL (pymysql) works without extra connect_args by default

    return kwargs


engine = create_engine(RESOLVED_DATABASE_URL, **_build_engine_kwargs())

# ---------------------------------------------------------------------------
# Session factory
# ---------------------------------------------------------------------------
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# ---------------------------------------------------------------------------
# Declarative base for ORM models
# ---------------------------------------------------------------------------
Base = declarative_base()

# ---------------------------------------------------------------------------
# FastAPI dependency — yields a database session per request
# ---------------------------------------------------------------------------

def get_db():
    """
    FastAPI dependency that provides a SQLAlchemy session.

    Usage in a route::

        @app.get("/items")
        def list_items(db: Session = Depends(get_db)):
            return db.query(Item).all()
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# ---------------------------------------------------------------------------
# Auto-create tables (called from main.py or at startup)
# ---------------------------------------------------------------------------

def init_db():
    """
    Create all tables defined on ``Base.metadata`` that do not yet exist.
    Call this once during application startup.
    """
    Base.metadata.create_all(bind=engine)
    logger.info("✅ Database tables created / verified")

# ---------------------------------------------------------------------------
# Connection test utility
# ---------------------------------------------------------------------------

def test_connection() -> bool:
    """
    Attempt a lightweight query (``SELECT 1``) to verify the database is
    reachable.  Returns ``True`` on success, ``False`` on failure.
    """
    try:
        with engine.connect() as conn:
            conn.execute(text("SELECT 1"))
        logger.info("✅ Database connection successful!")
        return True
    except Exception as exc:
        logger.error("❌ Database connection failed: %s", exc)
        return False