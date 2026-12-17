<script setup>
import { RouterLink, RouterView, useRouter } from 'vue-router';
import { useAuthStore } from '@/stores/auth';


const router = useRouter();
const authStore = useAuthStore();
const handleLogout = async () => {
  const token = authStore.getAuthToken();
  if (token) {
    await fetch('http://localhost:5000/Logout', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'Authentication-Token': token
      }
    });
    authStore.clearUserCreds();
  }
  router.push('/');
};
</script>

<template>
  <div class="container-fluid px-0">
    <nav class="navbar navbar-expand-lg navbar-light bg-light shadow-sm mb-4">
      <div class="container">
        <RouterLink class="navbar-brand fw-bold" to="/">Vehicle Parking App</RouterLink>
        <button class="navbar-toggler" type="button" data-bs-toggle="collapse" data-bs-target="#navbarNav" aria-controls="navbarNav" aria-expanded="false" aria-label="Toggle navigation">
          <span class="navbar-toggler-icon"></span>
        </button>
        <div class="collapse navbar-collapse" id="navbarSupportedContent">
          <ul class="navbar-nav me-auto mb-2 mb-lg-0 gap-3">
            <li class="nav-item" v-if="!authStore.isAuthenticated">
              <RouterLink class="nav-link active" to="/login">Login</RouterLink>
            </li>
            <li class="nav-item" v-if="!authStore.isAuthenticated">
              <RouterLink class="nav-link active" to="/register">Register</RouterLink>
            </li>
            <li class="nav-item" v-if="authStore.isAuthenticated">
              <a class="nav-link active" href="#" @click.prevent="handleLogout">Logout</a>
            </li>

            <li class="nav-item" v-if="authStore.getUserRoles().includes('user')">
              <RouterLink class="nav-link active" to="/user-dashboard">Home</RouterLink>
            </li>

             <li class="nav-item" v-if="authStore.getUserRoles().includes('user')">
              <RouterLink class="nav-link active" to="/summary">Summary</RouterLink>
            </li>


            <li class="nav-item" v-if="authStore.getUserRoles().includes('admin')">
              <RouterLink class="nav-link active" to="/admin-dashboard">Home</RouterLink>
            </li>

             <li class="nav-item" v-if="authStore.getUserRoles().includes('admin')">
              <RouterLink class="nav-link active" to="/admin/users">Users</RouterLink>
            </li>


            <li class="nav-item" v-if="authStore.getUserRoles().includes('admin')">
              <RouterLink class="nav-link active" to="/admin/search">Search</RouterLink>
            </li>

             <li class="nav-item" v-if="authStore.getUserRoles().includes('admin')">
              <RouterLink class="nav-link active" to="/admin/summary">Summary</RouterLink>
            </li>
          </ul>
        </div>
      </div>
    </nav>
    <RouterView/>
  </div>
</template>