<template>
  <div class="login-wrapper d-flex align-items-center justify-content-center min-vh-100">
    <div class="container">
      <div class="row justify-content-center">
        <div class="col-md-8 col-lg-6">
          <div class="text-center mb-4">
            <h3 class="fw-bold text-uppercase tracking-wide mb-3" style="letter-spacing: 2px; text-shadow: 0 0 10px rgba(0,242,254,0.5);">
              CKT HARDWARE MANAGEMENT SYSTEM
            </h3>
          </div>
          
          <div class="glass-card p-5">
            <div class="text-center mb-4">
              <h4 class="fw-bold mb-2">Welcome Back</h4>
              <p class="text-white text-opacity-75 small">Sign in to continue to your dashboard</p>
            </div>

            <form @submit.prevent="handleLogin">
              <!-- Error Alert -->
              <div v-if="errorMessage" class="alert alert-danger py-2 small fw-medium d-flex align-items-center bg-danger bg-opacity-10 text-danger border-danger border-opacity-25" role="alert">
                <i class="bi bi-exclamation-triangle-fill me-2"></i> {{ errorMessage }}
              </div>

              <!-- Username / Email Field -->
              <div class="mb-4">
                <label for="username" class="form-label text-white fw-medium small text-uppercase" style="letter-spacing: 1px;">Username or Email</label>
                <div class="input-group">
                  <span class="input-group-text border-end-0 bg-transparent text-white"><i class="bi bi-person-fill"></i></span>
                  <input
                    type="text"
                    id="username"
                    class="form-control border-start-0 ps-0"
                    v-model.trim="form.username"
                    :class="{ 'is-invalid': errors.username }"
                    placeholder="Enter your username or email"
                  />
                  <div class="invalid-feedback" v-if="errors.username">
                    {{ errors.username }}
                  </div>
                </div>
              </div>

              <!-- Password Field -->
              <div class="mb-4">
                <label for="password" class="form-label text-white fw-medium small text-uppercase" style="letter-spacing: 1px;">Password</label>
                <div class="input-group has-validation">
                  <span class="input-group-text border-end-0 bg-transparent text-white"><i class="bi bi-lock-fill"></i></span>
                  <input
                    :type="showPassword ? 'text' : 'password'"
                    id="password"
                    class="form-control border-start-0 border-end-0 ps-0"
                    v-model="form.password"
                    :class="{ 'is-invalid': errors.password }"
                    placeholder="Enter your password"
                  />
                  <button
                    type="button"
                    class="btn border border-start-0 border-light border-opacity-10 text-white text-opacity-75"
                    :class="{ 'border-danger': errors.password }"
                    @click="showPassword = !showPassword"
                  >
                    <i class="bi" :class="showPassword ? 'bi-eye-slash' : 'bi-eye'"></i>
                  </button>
                  <div class="invalid-feedback" v-if="errors.password" style="display: block;">
                    {{ errors.password }}
                  </div>
                </div>
              </div>

              <!-- Remember Me -->
              <div class="mb-5 d-flex justify-content-between align-items-center">
                <div class="form-check">
                  <input class="form-check-input border-secondary" type="checkbox" id="rememberMe" v-model="form.rememberMe" />
                  <label class="form-check-label text-white text-opacity-75 small" for="rememberMe">
                    Remember me
                  </label>
                </div>
              </div>

              <!-- Submit Button -->
              <div class="d-grid">
                <button type="submit" class="btn btn-glow btn-lg py-3" :disabled="isLoading">
                  <span v-if="isLoading" class="spinner-border spinner-border-sm me-2" role="status" aria-hidden="true"></span>
                  {{ isLoading ? 'AUTHENTICATING...' : 'SIGN IN' }}
                </button>
              </div>
            </form>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted } from 'vue';
import { useRouter } from 'vue-router';
import api from '../api/axios';

const router = useRouter();

const form = reactive({
  username: '',
  password: '',
  rememberMe: false
});

const errors = reactive({
  username: '',
  password: ''
});

const errorMessage = ref('');
const isLoading = ref(false);
const showPassword = ref(false);

// Check if there's a saved username on load
onMounted(() => {
  const savedUsername = localStorage.getItem('ckt_saved_username');
  if (savedUsername) {
    form.username = savedUsername;
    form.rememberMe = true;
  }
});

const validateForm = () => {
  let isValid = true;
  errors.username = '';
  errors.password = '';
  errorMessage.value = '';

  if (!form.username) {
    errors.username = 'Username or email is required';
    isValid = false;
  }
  
  if (!form.password) {
    errors.password = 'Password is required';
    isValid = false;
  }

  return isValid;
};

const handleLogin = async () => {
  if (!validateForm()) return;

  isLoading.value = true;
  errorMessage.value = '';

  try {
    const response = await api.post('/api/v1/auth/login', {
      username: form.username,
      password: form.password
    });

    const { access_token, role } = response.data;

    // Store auth data securely
    localStorage.setItem('ckt_token', access_token);
    localStorage.setItem('ckt_role', role);

    // Handle remember me
    if (form.rememberMe) {
      localStorage.setItem('ckt_saved_username', form.username);
    } else {
      localStorage.removeItem('ckt_saved_username');
    }

    // Role-based redirection
    if (role === 'admin') {
      router.push('/dashboard');
    } else {
      router.push('/employee/dashboard');
    }
    
  } catch (error) {
    console.error('Login error:', error);
    if (error.response && error.response.status === 401) {
      errorMessage.value = 'Invalid username or password. Please try again.';
    } else {
      errorMessage.value = 'An error occurred during login. Please try again later.';
    }
  } finally {
    isLoading.value = false;
  }
};
</script>

<style scoped>
.login-wrapper {
  /* Using global body background */
  background: transparent;
}
</style>
