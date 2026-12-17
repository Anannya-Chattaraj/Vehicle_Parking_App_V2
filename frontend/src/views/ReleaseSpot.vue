<template>
  <div class="container p-4 bg-white shadow rounded" style="max-width: 500px; margin: 40px auto;">
    <h3 class="mb-4 text-center">Release the parking spot</h3>
    <form @submit.prevent="handleRelease">
      <div class="mb-3">
        <label class="form-label">Spot ID:</label>
        <input type="text" class="form-control" :value="spotId" readonly>
      </div>
      <div class="mb-3">
        <label class="form-label">Vehicle Number:</label>
        <input type="text" class="form-control" v-model="vehicleNumber" required>
      </div>
      <div class="mb-3">
        <label class="form-label">Parking Time:</label>
        <input type="text" class="form-control" :value="parkingTime" readonly>
      </div>
      <div class="mb-3">
        <label class="form-label">Release Time:</label>
        <input type="text" class="form-control" :value="releaseTime" readonly>
      </div>
      <div class="mb-3">
        <label class="form-label">Total Cost:</label>
        <input type="text" class="form-control" :value="totalcost" readonly>
      </div>
      <div class="d-flex justify-content-between mt-4">
        <button type="submit" class="btn btn-primary px-4">Release</button>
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
const parkingTime = ref('');
const releaseTime = ref('');
const vehicleNumber = ref('');
const totalcost = ref(0);
const error = ref('');
const success = ref('');
const userId = ref('');

onMounted(() => {
  spotId.value = route.params.spot_id || '';
  // Get user ID from auth store (or localStorage)
  const user = JSON.parse(localStorage.getItem('user'));
  userId.value = user && user.id ? user.id : '';
  fetchBookingDetails();
});

async function fetchBookingDetails() {
  try {
    const response = await fetch(`http://localhost:5000/release-spot/${spotId.value}`, {
      method: 'GET',
      headers: {
        'Content-Type': 'application/json',
        'Authentication-Token': authStore.getAuthToken()
      }
    });
    if (response.ok) {
      const data = await response.json();
      spotId.value = data.spot_id;
      parkingTime.value = data.booking_timestamp;
      releaseTime.value = data.release_timestamp;
      vehicleNumber.value = data.vehicle_number;
      totalcost.value = data.estimated_parking_cost;

    } else {
      const data = await response.json();
      error.value = data.message || 'No available spot found.';
    }
  } catch (e) {
    error.value = 'Error fetching spot.';
  }
}

async function handleRelease() {
  error.value = '';
  success.value = '';
  try {
    const response = await fetch(`http://localhost:5000/release-spot/${spotId.value}`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'Authentication-Token': authStore.getAuthToken()
      }
    });
    if (response.ok) {
      const data = await response.json();
      success.value = 'Spot released successfully!';
      spotId.value = data.spot_id;
      router.push('/user-dashboard');
    } else {
      const data = await response.json();
      error.value = data.message || 'Release failed.';
    }
  } catch (e) {
    error.value = 'Network error.';
  }
}

function handleCancel() {
  router.push('/user-dashboard');
}
</script>