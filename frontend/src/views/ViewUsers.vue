<template>
  <div class="container-fluid p-3 bg-white shadow-sm rounded mb-4">
    <div class="row text-center">
      <h3 class="text-center mb-3">Registered Users</h3>
      <div class="row fw-bold text-center py-2 border-bottom">
        <div class="col-3 col-md-4">ID</div>
        <div class="col-4 col-md-4">Username</div>
        <div class="col-3 col-md-4 mt-md-0">Email</div>
      </div>
    </div>
    <RegisteredUsers v-for="user in reg_users" :key="user.id" :users="user"></RegisteredUsers>
  </div>
</template>

<script setup>
import { onMounted, ref } from 'vue';
import { useAuthStore } from '@/stores/auth';
import RegisteredUsers from '@/components/RegisteredUsers.vue';

const authStore = useAuthStore();
const reg_users = ref([]);

onMounted(async () => {
  try {
    const response = await fetch('http://localhost:5000/admin/users', {
      method: 'GET',
      headers: {
        'Content-Type': 'application/json',
        'Authentication-Token': authStore.getAuthToken()
      }
    });
      if (response.ok) {
        const data = await response.json();
        reg_users.value = Array.isArray(data) ? data : [];
      } else {
        console.error('Failed to fetch registered users');
    }
  } catch (e) {
    console.error('Network error while fetching registered users');
  }
});
</script>