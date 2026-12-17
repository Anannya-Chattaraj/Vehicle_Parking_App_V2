<template>
  <div class="container p-4 bg-white shadow rounded" style="max-width: 500px; margin: 40px auto;">
    <h3 class="mb-4 text-center">View / Delete parking Spot</h3>
    <form>
      <div class="mb-3">
        <label class="form-label">ID:</label>
        <input type="text" class="form-control" v-model="id" readonly>
      </div>
      <div class="mb-3">
        <label class="form-label">Status:</label>
        <input type="text" class="form-control" :value="status === 'O' ? 'Occupied' : 'Available'" readonly>
      </div>
      <div class="d-flex justify-content-between mt-4">
        <button type="button" class="btn btn-danger px-4" @click="handleDeleteParkingSpot">Delete</button>
        <button type="button" class="btn btn-secondary px-4" @click="handleCancel">Cancel</button>
        <button type="button" class="btn btn-primary" v-if="status === 'O'" data-bs-toggle="modal" data-bs-target="#staticBackdrop">View Registration Details </button>
      </div>
    </form>
    <!-- Modal -->
    <div class="modal fade" id="staticBackdrop" data-bs-backdrop="static" data-bs-keyboard="false" tabindex="-1" aria-labelledby="staticBackdropLabel" aria-hidden="true">
    <div class="modal-dialog">
        <div class="modal-content">
        <div class="modal-header">
            <h1 class="modal-title fs-5" id="staticBackdropLabel">Occupied Parking Spot Details</h1>
            <button type="button" class="btn-close" data-bs-dismiss="modal" aria-label="Close"></button>
        </div>
        <div class="modal-body">
            <div class="mb-3">
                <label class="form-label">User ID:</label>
                <input type="text" class="form-control" v-model="user_id" readonly>
            </div>
            <div class="mb-3">
                <label class="form-label">Username:</label>
                <input type="text" class="form-control" v-model="username" readonly>  
            </div>
            <div class="mb-3">
                <label class="form-label">Vehicle Number:</label>
                <input type="text" class="form-control" v-model="vehicle_number" readonly>
            </div>
            <div class="mb-3">
                <label class="form-label">Booking Timestamp:</label>
                <input type="text" class="form-control" v-model="booking_timestamp" readonly>  
        </div>
        <div class="modal-footer">
            <button type="button" class="btn btn-secondary" data-bs-dismiss="modal">Close</button>
        </div>
        </div>
    </div>
    </div>
    </div>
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
const error = ref('');
const success = ref('');

const id = ref('');
const status = ref('');
const user_id = ref('');
const vehicle_number = ref('');
const booking_timestamp = ref('');
const username = ref('');

onMounted(() => {
    id.value = route.params.spot_id || '';
    fetchParkingSpot();
});

async function handleDeleteParkingSpot() {
  error.value = '';
  success.value = '';
  try {
    const response = await fetch(`http://localhost:5000/admin/parking-spot/${id.value}`, {
      method: 'DELETE',
      headers: {
        'Content-Type': 'application/json',
        'Authentication-Token': authStore.getAuthToken()
      },
    });
    const data = await response.json();
    if (response.ok) {
      success.value = data.message || 'Parking spot deleted successfully!';
      router.push('/admin-dashboard');
    } else {
      error.value = data.message || 'Deleting parking spot failed.';
    }
  } catch (e) {
    error.value = 'Network error.';
  }
}

async function fetchParkingSpot() {
    try{const response = await fetch(`http://localhost:5000/admin/parking-spot/${id.value}`, {
      method: 'GET',
      headers: {
        'Content-Type': 'application/json',
        'Authentication-Token': authStore.getAuthToken()
      }
    });
    if (response.ok) {
      const data = await response.json();
      status.value = data.status;
      if (data.status === 'O') {
        user_id.value = data.user_id || '';
        vehicle_number.value = data.vehicle_number || '';
        booking_timestamp.value = data.booking_timestamp || '';
        username.value = data.username || '';
      }
    } else {
      const data = await response.json();
      error.value = data.message || 'Error fetching parking spot.';
    }}
    catch (e){
      error.value = 'Network error.';
    }
}

function handleCancel() {
  router.push('/admin-dashboard');
}
</script>