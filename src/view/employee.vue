<script setup>
import { useRouter } from"vue-router";

const router = useRouter();
</script>

<template>
  <div
    class="min-vh-100 d-flex flex-column align-items-center justify-content-center bg-transparent"
    style="position: relative; overflow: hidden;"
  >
    <!-- Background blobs -->
    <div style="position:absolute;top:-100px;right:-100px;width:350px;height:350px;background:rgba(0,242,254,0.15);border-radius:50%;filter:blur(80px);"></div>
    <div style="position:absolute;bottom:-100px;left:-100px;width:300px;height:300px;background:rgba(178,36,239,0.2);border-radius:50%;filter:blur(60px);"></div>

    <!-- Content -->
    <div style="z-index:1;" class="text-center px-4">
      <div
        class="d-inline-flex align-items-center justify-content-center rounded-4 mb-4 glass-panel"
        style="width:80px;height:80px;"
      >
        <i class="bi bi-person-badge-fill text-white fs-1" style="text-shadow: 0 0 10px rgba(255,255,255,0.5);"></i>
      </div>

      <h2 class="text-white fw-bold mb-2 tracking-wide" style="letter-spacing: 1px;">Employee Portal</h2>
      <p class="text-white-50 mb-5" style="max-width:420px;margin:0 auto;">
        This portal is under development. Employee-facing features will be available here soon.
      </p>

      <div
        class="d-inline-block px-4 py-4 mb-4 glass-card"
      >
        <div class="d-flex align-items-center gap-3 text-white">
          <i class="bi bi-hourglass-split fs-3 text-warning"></i>
          <div class="text-start">
            <div class="fw-semibold">Coming Soon</div>
            <div class="small text-white-50">Employee dashboard is being built.</div>
          </div>
        </div>
      </div>

      <br />

      <button
        class="btn btn-outline-glow px-4 py-2 mt-3 shadow-sm"
        @click="router.push('/')"
      >
        <i class="bi bi-arrow-left me-2"></i>Back to Role Selection
      </button>
    </div>

    <p class="text-white-50 small mt-5" style="z-index:1;">
      &copy; {{ new Date().getFullYear() }} CKT Hardware Inventory &mdash; DevJMR
    </p>
  </div>
</template>
