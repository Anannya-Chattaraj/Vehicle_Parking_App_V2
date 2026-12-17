<template>
  <div class="container-fluid p-3 bg-white shadow-sm rounded mb-4">
    <div class="row text-center align-items-center mb-3" style="justify-content: center;">
      <div class="d-flex justify-content-center align-items-center" style="gap: 16px;">
        <h3 class="mb-0">Recent Parking History</h3>
        <button class="btn btn-success" style="height: 40px;" @click="generateCSV">Export as CSV</button>
      </div>
    </div>
    <div class="row fw-bold text-center py-2 border-bottom">
      <div class="col-3 col-md-2">ID</div>
      <div class="col-3 col-md-2">Vehicle Number</div>
      <div class="col-3 col-md-2">Lot Name</div>
      <div class="col-3 col-md-2">Booking Timestamp</div>
      <div class="col-3 col-md-2">Release Timestamp</div>
      <div class="col-3 col-md-2">Actions</div>
    </div>
    <UserBookings v-for="booking in bookings" :key="booking.id" :reservation="booking"></UserBookings>
  </div>
  <div class="container d-flex flex-column align-items-center justify-content-end" style="min-height: 5vh; padding-bottom: 5vh;">
    <form class="w-100 mb-4" style="max-width: 800px;">
      <div class="row mb-3 align-items-center justify-content-center text-center text-md-start">
        <div class="col-12 col-md-5 fw-bold">
          <label for="location" class="form-label">Search Parking Lot by Location:</label>
        </div>
        <div class="col-12 col-md-7">
          <input type="text" class="form-control" id="location" v-model="location" placeholder="New Delhi" />
        </div>
      </div>
      <div class="d-flex justify-content-center">
        <button class="btn btn-primary w-75 w-md-50 mt-2" @click.prevent="searchParkingLot">Search</button>
      </div>
    </form>
    <div class="w-100 mt-3" style="max-width: 900px;" v-if="data">
      <UserParkingLots v-for="dataitem in data" :key="dataitem.lot_id" :lot="dataitem" class="mb-3" />
    </div>
  </div>
</template>



<script setup>
import { onMounted, ref } from 'vue';
import { useAuthStore } from '@/stores/auth';
import UserParkingLots from '@/components/UserParkingLots.vue';
import UserBookings from '@/components/UserBookings.vue';
const authStore = useAuthStore();
const location = ref('');
const data = ref(null);
const bookings = ref([]);
const userId = ref('');

async function searchParkingLot() {
  const response = await fetch('http://localhost:5000/search-parking-lots', {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
      'Authentication-Token': authStore.getAuthToken()
    },
    body: JSON.stringify({ location: location.value }),
  });
  if (!response.ok) {
    const errorData = await response.json();
    alert(`Error searching for parking lots: ${errorData.message}`);
    return;
  }
  else {
    data.value = await response.json();
  }
}

async function generateCSV() {
  const response = await fetch('http://localhost:5000/generate_csv', {
    method: 'GET',
    headers: {
      'Content-Type': 'application/json',
      'Authentication-Token': authStore.getAuthToken()
    }
  });
  if (!response.ok) {
    const errorData = await response.json();
    alert(`Error generating CSV: ${errorData.message}`);
  }
  else {
    const blob = await response.blob();
    const url = window.URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = `user_${userId.value}_reservations.csv`;
    document.body.appendChild(a);
    a.click();
    a.remove();
    window.URL.revokeObjectURL(url);
    alert('CSV generated successfully!');
  }
}

async function fetchUserBookings(){
  const response = await fetch('http://localhost:5000/user-bookings', {
    method: 'GET',
    headers: {
      'Content-Type': 'application/json',
      'Authentication-Token': authStore.getAuthToken()
    }
  });
  if (!response.ok) {
    const errorData = await response.json();
    alert(`Error fetching bookings: ${errorData.message}`);
    bookings.value = [];
  }
  else {
    const data = await response.json();
    bookings.value = Array.isArray(data) ? data : [];
  }
}

onMounted(() => {
  const user = JSON.parse(localStorage.getItem('user'));
  userId.value = user && user.id ? user.id : '';
  fetchUserBookings();
});

</script>