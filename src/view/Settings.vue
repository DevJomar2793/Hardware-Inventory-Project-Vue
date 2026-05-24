<template>
  <div class="settings-container min-vh-100 py-4">
    <div class="container">
      <div class="d-flex justify-content-between align-items-center mb-4">
        <div>
          <h2 class="fw-bold mb-1 text-white tracking-wide" style="letter-spacing: 1px;">Account Settings</h2>
          <p class="text-white text-opacity-75">Manage your profile, preferences, and security.</p>
        </div>
        <button @click="router.back()" class="btn btn-outline-glow rounded-pill px-4">
          <i class="bi bi-arrow-left me-2"></i> Back
        </button>
      </div>

      <div class="row g-4">
        <!-- Settings Sidebar -->
        <div class="col-md-4 col-lg-3">
          <div class="glass-card p-2">
            <div class="list-group list-group-flush bg-transparent">
              <button 
                class="list-group-item list-group-item-action py-3 px-4 fw-medium border-0 bg-transparent text-white"
                :class="{ 'active': activeTab === 'profile' }"
                @click="activeTab = 'profile'">
                <i class="bi bi-person-fill me-2"></i> Profile
              </button>
              <button 
                class="list-group-item list-group-item-action py-3 px-4 fw-medium border-0 bg-transparent text-white"
                :class="{ 'active': activeTab === 'preferences' }"
                @click="activeTab = 'preferences'">
                <i class="bi bi-sliders me-2"></i> Preferences
              </button>
              <button 
                class="list-group-item list-group-item-action py-3 px-4 fw-medium border-0 bg-transparent text-white"
                :class="{ 'active': activeTab === 'security' }"
                @click="activeTab = 'security'">
                <i class="bi bi-shield-lock-fill me-2"></i> Security
              </button>
            </div>
          </div>
        </div>

        <!-- Settings Content -->
        <div class="col-md-8 col-lg-9">
          
          <!-- Profile Settings -->
          <div v-if="activeTab === 'profile'" class="glass-card">
            <div class="border-bottom border-light border-opacity-10 p-4">
              <h5 class="fw-bold mb-0 text-white">Profile Information</h5>
            </div>
            <div class="p-4">
              <div v-if="profileMessage" class="alert alert-success py-2 d-flex align-items-center small bg-success bg-opacity-10 text-success border-success border-opacity-25">
                <i class="bi bi-check-circle-fill me-2"></i> {{ profileMessage }}
              </div>
              <div v-if="profileError" class="alert alert-danger py-2 d-flex align-items-center small bg-danger bg-opacity-10 text-danger border-danger border-opacity-25">
                <i class="bi bi-exclamation-triangle-fill me-2"></i> {{ profileError }}
              </div>

              <form @submit.prevent="updateProfile">
                <div class="mb-3">
                  <label class="form-label fw-medium text-white text-opacity-75 small text-uppercase">Username</label>
                  <input type="text" class="form-control text-white text-opacity-75" :value="user.username" disabled />
                  <div class="form-text text-white text-opacity-50 mt-1">Username cannot be changed.</div>
                </div>
                <div class="mb-3">
                  <label class="form-label fw-medium text-white text-opacity-75 small text-uppercase">Full Name</label>
                  <input type="text" class="form-control" v-model="profileForm.full_name" placeholder="Enter full name" />
                </div>
                <div class="mb-4">
                  <label class="form-label fw-medium text-white text-opacity-75 small text-uppercase">Email Address</label>
                  <input type="email" class="form-control" v-model="profileForm.email" required placeholder="Enter email address" />
                </div>
                <button type="submit" class="btn btn-glow rounded-pill px-5" :disabled="isSavingProfile">
                  <span v-if="isSavingProfile" class="spinner-border spinner-border-sm me-2"></span>
                  Save Changes
                </button>
              </form>
            </div>
          </div>

          <!-- Preferences Settings -->
          <div v-if="activeTab === 'preferences'" class="glass-card">
            <div class="border-bottom border-light border-opacity-10 p-4">
              <h5 class="fw-bold mb-0 text-white">Account Preferences</h5>
            </div>
            <div class="p-4">
              <div class="d-flex justify-content-between align-items-center mb-4 pb-3 border-bottom border-light border-opacity-10">
                <div>
                  <h6 class="fw-bold mb-1 text-white">Email Notifications</h6>
                  <p class="text-white text-opacity-75 small mb-0">Receive alerts when hardware is assigned to you.</p>
                </div>
                <div class="form-check form-switch fs-4 mb-0">
                  <input class="form-check-input" type="checkbox" role="switch" checked disabled>
                </div>
              </div>
            </div>
          </div>

          <!-- Security Settings -->
          <div v-if="activeTab === 'security'" class="glass-card">
            <div class="border-bottom border-light border-opacity-10 p-4">
              <h5 class="fw-bold mb-0 text-white">Security</h5>
            </div>
            <div class="p-4">
              <h6 class="fw-bold mb-4 text-white text-opacity-75">Change Password</h6>
              
              <div v-if="securityMessage" class="alert alert-success py-2 d-flex align-items-center small bg-success bg-opacity-10 text-success border-success border-opacity-25">
                <i class="bi bi-check-circle-fill me-2"></i> {{ securityMessage }}
              </div>
              <div v-if="securityError" class="alert alert-danger py-2 d-flex align-items-center small bg-danger bg-opacity-10 text-danger border-danger border-opacity-25">
                <i class="bi bi-exclamation-triangle-fill me-2"></i> {{ securityError }}
              </div>

              <form @submit.prevent="changePassword">
                <div class="mb-3">
                  <label class="form-label fw-medium text-white text-opacity-75 small text-uppercase">Current Password</label>
                  <input type="password" class="form-control" v-model="securityForm.current_password" required />
                </div>
                <div class="mb-3">
                  <label class="form-label fw-medium text-white text-opacity-75 small text-uppercase">New Password</label>
                  <input type="password" class="form-control" v-model="securityForm.new_password" required />
                </div>
                <div class="mb-4">
                  <label class="form-label fw-medium text-white text-opacity-75 small text-uppercase">Confirm New Password</label>
                  <input type="password" class="form-control" v-model="securityForm.confirm_password" required />
                </div>
                <button type="submit" class="btn btn-glow rounded-pill px-5" :disabled="isSavingSecurity">
                  <span v-if="isSavingSecurity" class="spinner-border spinner-border-sm me-2"></span>
                  Update Password
                </button>
              </form>
            </div>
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

const activeTab = ref('profile');
const user = ref({});

const profileForm = reactive({
  full_name: '',
  email: ''
});

const securityForm = reactive({
  current_password: '',
  new_password: '',
  confirm_password: ''
});

const isSavingProfile = ref(false);
const profileMessage = ref('');
const profileError = ref('');

const isSavingSecurity = ref(false);
const securityMessage = ref('');
const securityError = ref('');

const loadProfile = async () => {
  try {
    const res = await api.get('/api/v1/user/profile');
    user.value = res.data;
    profileForm.full_name = res.data.full_name || '';
    profileForm.email = res.data.email || '';
    localStorage.setItem('ckt_user', JSON.stringify(res.data)); // update local cache
  } catch (error) {
    console.error("Failed to load profile", error);
  }
};

const updateProfile = async () => {
  isSavingProfile.value = true;
  profileMessage.value = '';
  profileError.value = '';

  try {
    await api.put('/api/v1/user/profile/update', profileForm);
    profileMessage.value = 'Profile updated successfully.';
    await loadProfile(); // refresh data
  } catch (error) {
    profileError.value = error.response?.data?.detail || 'Failed to update profile.';
  } finally {
    isSavingProfile.value = false;
  }
};

const changePassword = async () => {
  securityMessage.value = '';
  securityError.value = '';

  if (securityForm.new_password !== securityForm.confirm_password) {
    securityError.value = 'New passwords do not match.';
    return;
  }

  isSavingSecurity.value = true;

  try {
    await api.put('/api/v1/user/change-password', {
      current_password: securityForm.current_password,
      new_password: securityForm.new_password
    });
    securityMessage.value = 'Password updated successfully.';
    securityForm.current_password = '';
    securityForm.new_password = '';
    securityForm.confirm_password = '';
  } catch (error) {
    securityError.value = error.response?.data?.detail || 'Failed to change password.';
  } finally {
    isSavingSecurity.value = false;
  }
};

onMounted(() => {
  loadProfile();
});
</script>

<style scoped>
.list-group-item {
  transition: all 0.2s ease;
  border-radius: 8px !important;
  margin-bottom: 4px;
}
.list-group-item:hover {
  background-color: rgba(255, 255, 255, 0.05) !important;
  color: white !important;
}
.list-group-item.active {
  background: linear-gradient(135deg, rgba(0, 242, 254, 0.2), rgba(178, 36, 239, 0.2)) !important;
  border-left: 3px solid var(--neon-blue) !important;
  color: white !important;
}
</style>
