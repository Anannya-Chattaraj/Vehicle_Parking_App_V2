<script setup>
import { RouterLink } from 'vue-router';
import { useAuthStore } from '@/stores/auth';
import { ref, onMounted } from 'vue';

const authStore = useAuthStore();
const lots = ref([]);
const error = ref('');

onMounted(async () => {
    try {
        const response = await fetch('http://localhost:5000/admin/parking-lot', {
            method: 'GET',
            headers: {
                'Content-Type': 'application/json',
                'Authentication-Token': authStore.getAuthToken()
            }
        });
        const data = await response.json();
        if (response.ok) {
            lots.value = Array.isArray(data) ? data : [];
        }
    } catch (e) {
        error.value = e.message;
        console.error(error.value);
    }
});

</script>

<template>
    <div>   
        <div class="container-fluid p-3 bg-white shadow-sm rounded mb-4">
            <div class="row text-center">
                <h3 class="text-center mb-3">Parking Lots</h3>
            </div>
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
            <div class="d-flex justify-content-center mb-4">
            <RouterLink class="btn btn-primary w-75 w-md-50 mt-2" to="/admin/add-parking-lot">+ Add Parking Lot</RouterLink>
            </div>
        </div>
</template>
