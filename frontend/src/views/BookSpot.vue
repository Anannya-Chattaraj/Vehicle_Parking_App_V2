<template>
  <div class="container p-4 bg-white shadow rounded" style="max-width: 500px; margin: 40px auto;">
    <h3 class="mb-4 text-center">Book the parking spot</h3>
    <form @submit.prevent="handleReserve">
      <div class="mb-3">
        <label class="form-label">Spot ID:</label>
        <input type="text" class="form-control" :value="spotId" readonly>
      </div>
      <div class="mb-3">
        <label class="form-label">Lot ID:</label>
        <input type="text" class="form-control" :value="lotId" readonly>
      </div>
      <div class="mb-3">
        <label class="form-label">User ID:</label>
        <input type="text" class="form-control" :value="userId" readonly>
      </div>
       <div class="mb-3">
        <label class="form-label">Price per hour:</label>
        <input type="text" class="form-control" :value="pricePerHour" readonly>
      </div>
      <div class="mb-3">
        <label class="form-label">Vehicle Number:</label>
        <input type="text" class="form-control" v-model="vehicleNumber" required>
      </div>
      <div class="d-flex justify-content-between mt-4">
        <button type="submit" class="btn btn-primary px-4">Reserve</button>
        <button type="button" class="btn btn-secondary px-4" @click="handleCancel">Cancel</button>
      </div>
    </form>
    <div v-if="error" class="alert alert-danger mt-3">{{ error }}</div>
    <div v-if="success" class="alert alert-success mt-3">{{ success }}</div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue';
import { useRoute, useRouter } from 'vue-router';
import { useAuthStore } from '@/stores/auth';

const route = useRoute();
const router = useRouter();
const authStore = useAuthStore();

const spotId = ref('');
const lotId = ref('');
const userId = ref('');
const vehicleNumber = ref('');
const error = ref('');
const success = ref('');
const pricePerHour = ref('');

onMounted(() => {
  lotId.value = route.params.lot_id || '';
  // Get user ID from auth store (or localStorage)
  const user = JSON.parse(localStorage.getItem('user'));
  userId.value = user && user.id ? user.id : '';
  fetchSpotId();
});

async function fetchSpotId() {
  // Fetch available spot for the lot using GET
  try {
    const response = await fetch(`http://localhost:5000/book-spot/${lotId.value}`, {
      method: 'GET',
      headers: {
        'Content-Type': 'application/json',
        'Authentication-Token': authStore.getAuthToken()
      }
    });
    if (response.ok) {
      const data = await response.json();
      spotId.value = data.spot_id;
      lotId.value = data.lot_id;
      userId.value = data.user_id;
      pricePerHour.value = data.price_per_hour;
    } else {
      const data = await response.json();
      error.value = data.message || 'No available spot found.';
    }
  } catch (e) {
    error.value = 'Error fetching spot.';
  }
}

async function handleReserve() {
  error.value = '';
  success.value = '';
  try {
    const response = await fetch(`http://localhost:5000/book-spot/${lotId.value}`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'Authentication-Token': authStore.getAuthToken()
      },
      body: JSON.stringify({ vehicle_number: vehicleNumber.value })
    });
    if (response.ok) {
      const data = await response.json();
      success.value = 'Spot booked successfully!';
      spotId.value = data.spot_id;
      router.push('/user-dashboard');
    } else {
      const data = await response.json();
      error.value = data.message || 'Booking failed.';
    }
  } catch (e) {
    error.value = 'Network error.';
  }
}

function handleCancel() {
  router.push('/user-dashboard');
}
</script>