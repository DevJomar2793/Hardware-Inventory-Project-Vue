<script setup>
import { ref, onMounted } from"vue";
import { useRouter, useRoute } from"vue-router";
import api from"../api/axios";

const router = useRouter();
const route = useRoute();
const user = ref(null);

// Load user from localStorage
const loadUser = () => {
  const stored = localStorage.getItem("ckt_user");
  if (stored) {
    try {
      user.value = JSON.parse(stored);
    } catch {}
  }
};

onMounted(loadUser);

// Map route path to a readable page title
const pageTitle = {"/":"Dashboard","/equipment":"Equipment List","/deployment":"Deployment","/reports":"Reports & Analytics",
};

const title = () => pageTitle[route.path] ||"CKT Inventory";

const handleLogout = async () => {
  try {
    await api.post("/api/v1/auth/logout");
  } catch {}
  localStorage.removeItem("ckt_token");
  localStorage.removeItem("ckt_user");
  router.push("/");
};

const avatarUrl = () => {
  const name = user.value?.username ||"Admin";
  return `https://ui-avatars.com/api/?name=${encodeURIComponent(name)}&background=302b63&color=fff`;
};
</script>

<template>
  <nav
    class="navbar navbar-expand-lg glass-panel rounded-4 mb-4 px-4 py-3 border-0"
  >
    <div class="container-fluid px-0">
      <span class="navbar-brand mb-0 h5 fw-bold text-white tracking-wide" style="letter-spacing: 1px;">{{ title() }}</span>
      <div class="d-flex align-items-center gap-3">
        <div class="position-relative cursor-pointer" role="button">
          <i class="bi bi-bell fs-5 text-white hover-lift d-inline-block" style="opacity: 0.8;"></i>
          <span
            class="position-absolute top-0 start-100 translate-middle p-1 bg-danger border border-dark rounded-circle"
          >
            <span class="visually-hidden">New alerts</span>
          </span>
        </div>

        <!-- User info + logout dropdown -->
        <div class="d-flex align-items-center gap-2 border-start border-secondary ps-3 ms-2 border-opacity-25">
          <img
            :src="avatarUrl()"
            alt="Profile"
            class="rounded-circle shadow-sm border border-light border-opacity-25"
            width="36"
            height="36"
          />
          <div class="d-none d-md-block me-2">
            <p
              class="mb-0 fw-semibold fs-6 lh-1 text-white"
            >
              {{ user?.username ||"Admin" }}
            </p>
            <small
              class="text-white text-opacity-50 d-block text-truncate"
              style="max-width: 120px; font-size: 0.75rem"
            >
              {{ user?.email ||"" }}
            </small>
          </div>
          <button
            @click="router.push('/settings')"
            class="btn btn-sm btn-outline-glow rounded-pill px-3 d-flex align-items-center gap-1 me-2"
            style="font-size: 12px"
            title="Settings"
          >
            <i class="bi bi-gear-fill"></i>
            <span class="d-none d-md-inline fw-medium">Settings</span>
          </button>
          
          <button
            @click="handleLogout"
            class="btn btn-sm btn-outline-danger rounded-pill px-3 d-flex align-items-center gap-1"
            style="font-size: 12px; background: rgba(220,53,69,0.1);"
            title="Logout"
          >
            <i class="bi bi-box-arrow-right"></i>
            <span class="d-none d-md-inline">Logout</span>
          </button>
        </div>
      </div>
    </div>
  </nav>
</template>
