<template>
  <div class="container p-4 bg-white shadow rounded" style="max-width: 500px; margin: 40px auto;">
    <h3 class="mb-4 text-center">New parking lot</h3>
    <form @submit.prevent="handleAddParkingLot">
      <div class="mb-3">
        <label class="form-label">Prime Location Name:</label>
        <input type="text" class="form-control" v-model="location" required>
      </div>
      <div class="mb-3">
        <label class="form-label">Address:</label>
        <input type="text" class="form-control" v-model="address" required>
      </div>
      <div class="mb-3">
        <label class="form-label">Pincode:</label>
        <input type="text" class="form-control" v-model="pincode" required>
      </div>
      <div class="mb-3">
        <label class="form-label">Price per hour:</label>
        <input type="text" class="form-control" v-model="price" required>
      </div>
            <div class="mb-3">
        <label class="form-label">Maximum spots:</label>
        <input type="text" class="form-control" v-model="maxSpots" required>
      </div>
      <div class="d-flex justify-content-between mt-4">
        <button type="submit" class="btn btn-primary px-4">Add</button>
        <button type="button" class="btn btn-secondary px-4" @click="handleCancel">Cancel</button>
      </div>
    </form>
    <div v-if="error" class="alert alert-danger mt-3">{{ error }}</div>
    <div v-if="success" class="alert alert-success mt-3">{{ success }}</div>
  </div>
</template>

<script setup>
import { ref } from 'vue';
import { useRouter } from 'vue-router';
import { useAuthStore } from '@/stores/auth';

const router = useRouter();
const authStore = useAuthStore();

const location = ref('');
const address = ref('');
const pincode = ref('');
const price = ref('');
const maxSpots = ref('');
const error = ref('');
const success = ref('');

async function handleAddParkingLot() {
  error.value = '';
  success.value = '';
  try {
    const response = await fetch(`http://localhost:5000/admin/parking-lot`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'Authentication-Token': authStore.getAuthToken()
      },
      body: JSON.stringify({ prime_location_name: location.value, address: address.value, pincode: pincode.value, price_per_hour: price.value, number_of_slots: maxSpots.value }),
    });
    const data = await response.json();
    if (response.ok) {
      success.value = data.message || 'Parking lot added successfully!';
    } else {
      error.value = data.message || 'Adding parking lot failed.';
    }
  } catch (e) {
    error.value = 'Network error.';
  }
}

function handleCancel() {
  router.push('/admin-dashboard');
}
</script>