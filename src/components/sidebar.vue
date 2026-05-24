<template>
  <nav
    class="col-md-2 d-md-block glass-panel border-top-0 border-start-0 border-bottom-0 p-4"
    style="min-height: 100vh"
  >
    <div class="d-flex align-items-center mb-5 mt-2">
      <div
        class="d-inline-flex align-items-center justify-content-center bg-primary text-white rounded me-3 shadow-sm"
        style="
          width: 40px;
          height: 40px;
          background: linear-gradient(
            135deg,
            var(--neon-blue),
            var(--neon-purple)
          ) !important;
        "
      >
        <i class="bi bi-cpu-fill fs-5"></i>
      </div>
      <h5
        class="text-white mb-0 fw-bold tracking-wide"
        style="letter-spacing: 1px"
      >
        CKT ADMIN
      </h5>
    </div>
    <ul class="nav flex-column gap-2">
      <li class="nav-item mb-1">
        <router-link
          to="/dashboard"
          class="nav-link sidebar-link d-flex align-items-center px-3 py-2"
          active-class="active"
          exact-active-class="active"
        >
          <i class="bi bi-grid-1x2-fill me-3 fs-5"></i> Dashboard
        </router-link>
      </li>
      <li class="nav-item mb-1">
        <router-link
          to="/equipment"
          class="nav-link sidebar-link d-flex align-items-center px-3 py-2"
          active-class="active"
          exact-active-class="active"
        >
          <i class="bi bi-laptop me-3 fs-5"></i> Equipment List
        </router-link>
      </li>
      <li class="nav-item mb-1">
        <router-link
          to="/deployment"
          class="nav-link sidebar-link d-flex align-items-center px-3 py-2"
          active-class="active"
          exact-active-class="active"
        >
          <i class="bi bi-person-circle me-3 fs-5"></i> Deployment
        </router-link>
      </li>

      <li class="nav-item mb-1">
        <router-link
          to="/reports"
          class="nav-link sidebar-link d-flex align-items-center px-3 py-2"
          active-class="active"
          exact-active-class="active"
        >
          <i class="bi bi-bar-chart-fill me-3 fs-5"></i> Reports
        </router-link>
      </li>

      <li
        class="nav-item mt-auto pt-4 border-top border-secondary border-opacity-25"
      >
        <router-link
          to="/support"
          class="nav-link sidebar-link d-flex align-items-center px-3 py-2"
          active-class="active"
          exact-active-class="active"
        >
          <i class="bi bi-question-circle-fill me-3 fs-5"></i> Help & Support
        </router-link>
      </li>
    </ul>
  </nav>
</template>
