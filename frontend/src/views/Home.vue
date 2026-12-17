<template>
  <div class="card shadow-sm p-4 mt-5 mx-auto w-100" style="max-width: 500px; text-align: center;">
    <h2 class="mb-3 text-primary">Welcome to the Vehicle Parking App</h2>
    <p class="mb-4">Find and book parking spots easily. Please login or register to continue.</p>
    <div v-if="!authStore.isAuthenticated" class="d-flex flex-column flex-sm-row justify-content-center gap-3">
      <router-link to="/login" class="btn btn-primary">Login</router-link>
      <router-link to="/register" class="btn btn-outline-primary">Register</router-link>
    </div>
    <div v-else class="mt-3">
      <span class="text-success">You are logged in!</span>
    </div>
  </div>
</template>

<script setup>
import { useAuthStore } from '@/stores/auth';
const authStore = useAuthStore();
</script>

