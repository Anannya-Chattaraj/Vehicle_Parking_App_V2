<template>
  <div class="container d-flex flex-column align-items-center justify-content-end" style="min-height: 5vh; padding-bottom: 5vh;">
    <form class="w-100 mb-4" style="max-width: 800px;">
      <div class="row mb-3 align-items-center justify-content-center text-center text-md-start">
        <div class="col-12 col-md-5 fw-bold">
          <select class="form-select" v-model="searchType">
                <option value="" disabled selected>Search Parking Lot by</option>
                <option value="location">Location</option>
                <option value="pincode">Pincode</option>
          </select>
        </div>
        <div class="col-12 col-md-7">
          <input type="text" class="form-control" v-model="searchValue" />
        </div>
      </div>
      <div class="d-flex justify-content-center">
        <button class="btn btn-primary w-75 w-md-50 mt-2" @click.prevent="searchParkingLot">Search</button>
      </div>
    </form>
    <div class="w-100 mt-3" style="max-width: 900px;" v-if="lots">
        <div class="row">
    <div v-for="lot in lots" :key="lot.id" class="col-12 col-md-6 col-lg-4 mb-4">
        <div class="card shadow-sm h-100">
            <div class="card-body">
                <h5 class="card-title text-primary">{{ lot.prime_location_name }}</h5>
                <h6 class="card-subtitle mb-2 text-muted">Lot ID: {{ lot.id }}</h6>
                <RouterLink :to="`/admin/edit-or-delete-parking-lot/${lot.id}`" class="card-link">Edit | Delete</RouterLink>
                <p class="card-text mb-1"><strong>Occupied:</strong> {{ lot.number_of_occupied_spots }} / {{ lot.number_of_slots }}</p>
                <div class="d-flex flex-wrap gap-2 mt-2">
                <RouterLink v-for="spot in lot.spots" :key="spot.spot_id" :to="`/admin/parking-spot/${spot.spot_id}`" class="btn" :class="spot.status === 'O' ? 'btn-danger' : 'btn-success'">
                {{ spot.status }}
                </RouterLink>
            </div>
            </div>
        </div>
    </div>
    </div>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue';
import { useAuthStore } from '@/stores/auth';

const authStore = useAuthStore();
const location = ref('');
const pincode = ref('');
const lots = ref([]);
const searchType = ref('');
const searchValue = ref('');

async function searchParkingLot() {
  let query = [];
  if (searchType.value === 'location') {
    query.push(`location_name=${encodeURIComponent(searchValue.value)}`);
  } else if (searchType.value === 'pincode') {
    query.push(`pincode=${encodeURIComponent(searchValue.value)}`);
  }
  const url = `http://localhost:5000/admin/parking-lot/search${query.length ? '?' + query.join('&') : ''}`;
  const response = await fetch(url, {
    method: 'GET',
    headers: {
      'Content-Type': 'application/json',
      'Authentication-Token': authStore.getAuthToken()
    },
  });
  if (!response.ok) {
    const errorData = await response.json();
    alert(`Error searching for parking lots: ${errorData.message}`);
    lots.value = [];
    return;
  } else {
    lots.value = await response.json();
  }
}
</script>