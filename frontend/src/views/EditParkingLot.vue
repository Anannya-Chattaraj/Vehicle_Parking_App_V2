<template>
  <div class="container p-4 bg-white shadow rounded" style="max-width: 500px; margin: 40px auto;">
    <h3 class="mb-4 text-center">Edit / Delete parking lot</h3>
    <form @submit.prevent="handleEditParkingLot">
      <div class="mb-3">
        <label class="form-label">Prime Location Name:</label>
        <input type="text" class="form-control" v-model="location">
      </div>
      <div class="mb-3">
        <label class="form-label">Address:</label>
        <input type="text" class="form-control" v-model="address" >
      </div>
      <div class="mb-3">
        <label class="form-label">Pincode:</label>
        <input type="text" class="form-control" v-model="pincode" >
      </div>
      <div class="mb-3">
        <label class="form-label">Price per hour:</label>
        <input type="text" class="form-control" v-model="price" >
      </div>
            <div class="mb-3">
        <label class="form-label">Maximum spots:</label>
        <input type="text" class="form-control" v-model="maxSpots" >
      </div>
      <div class="d-flex justify-content-between mt-4">
        <button type="submit" class="btn btn-primary px-4">Update</button>
        <button type="button" class="btn btn-danger px-4" @click="handleDeleteParkingLot">Delete</button>
        <button type="button" class="btn btn-secondary px-4" @click="handleCancel">Cancel</button>
      </div>
    </form>
    <div v-if="error" class="alert alert-danger mt-3">{{ error }}</div>
    <div v-if="success" class="alert alert-success mt-3">{{ success }}</div>
  </div>
</template>

<script setup>
import { onMounted, ref } from 'vue';
import { useRoute, useRouter } from 'vue-router';
import { useAuthStore } from '@/stores/auth';

const route = useRoute();
const router = useRouter();
const authStore = useAuthStore();

const location = ref('');
const address = ref('');
const pincode = ref('');
const price = ref('');
const maxSpots = ref('');
const error = ref('');
const success = ref('');
const lotId = ref('');

onMounted(() => {
    lotId.value = route.params.id || '';
    fetchParkingLotDetails();
});

async function handleEditParkingLot() {
  error.value = '';
  success.value = '';
  try {
    const response = await fetch(`http://localhost:5000/admin/parking-lot/${lotId.value}`, {
      method: 'PUT',
      headers: {
        'Content-Type': 'application/json',
        'Authentication-Token': authStore.getAuthToken()
      },
      body: JSON.stringify({ prime_location_name: location.value, address: address.value, pincode: pincode.value, price_per_hour: price.value, number_of_slots: maxSpots.value }),
    });
    const data = await response.json();
    if (response.ok) {
      success.value = data.message || 'Parking lot updated successfully!';
    } else {
      error.value = data.message || 'Updating parking lot failed.';
    }
  } catch (e) {
    error.value = 'Network error.';
  }
}

async function handleDeleteParkingLot() {
  error.value = '';
  success.value = '';
  try {
    const response = await fetch(`http://localhost:5000/admin/parking-lot/${lotId.value}`, {
      method: 'DELETE',
      headers: {
        'Content-Type': 'application/json',
        'Authentication-Token': authStore.getAuthToken()
      },
    });
    const data = await response.json();
    if (response.ok) {
      success.value = data.message || 'Parking lot deleted successfully!';
      router.push('/admin-dashboard');
    } else {
      error.value = data.message || 'Deleting parking lot failed.';
    }
  } catch (e) {
    error.value = 'Network error.';
  }
}

async function fetchParkingLotDetails() {
  try {
    const response = await fetch("http://localhost:5000/admin/parking-lot", {
      method: 'GET',
      headers: {
        'Content-Type': 'application/json',
        'Authentication-Token': authStore.getAuthToken()
      }
    });
    if (response.ok) {
      const data = await response.json();
      for (const lot of data) {
        if (lot.id == lotId.value) {
          location.value = lot.prime_location_name;
          address.value = lot.address;
          pincode.value = lot.pincode;
          price.value = lot.price_per_hour;
          maxSpots.value = lot.number_of_slots;
          break;
        }
      }
    } else {
      const data = await response.json();
      error.value = data.message || 'Error fetching parking lot details.';
    }
  } catch (e) {
    error.value = 'Network error.';
  }
}

function handleCancel() {
  router.push('/admin-dashboard');
}
</script>