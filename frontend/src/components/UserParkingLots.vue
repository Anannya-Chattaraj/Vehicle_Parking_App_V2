<template>
  <div class="container-fluid p-3 bg-white shadow-sm rounded">
    <div class="row fw-bold text-center py-2 border-bottom">
      <div class="col-3 col-md-2">Lot ID</div>
      <div class="col-4 col-md-4">Address</div>
      <div class="col-3 col-md-2">Available</div>
      <div class="col-12 col-md-4 mt-2 mt-md-0">Actions</div>
    </div>

    <div class="row align-items-center text-center py-3 bg-light rounded mt-2 g-2">
      <div class="col-3 col-md-2">{{ prop.lot.lot_id }}</div>
      <div class="col-4 col-md-4">{{ prop.lot.address }}</div>

      <div class="col-3 col-md-2">
        <span class="badge bg-success fs-6 px-3 py-2">
          {{ prop.lot.availability }}
        </span>
      </div>

      <div class="col-12 col-md-4 d-flex justify-content-center gap-3 mt-3 mt-md-0">
        <button class="btn btn-primary px-4" v-on:click="bookSpot">Book</button>
      </div>
    </div>
  </div>
</template>

<script setup>
import { useRouter } from 'vue-router';

const router = useRouter();

const prop = defineProps(['lot'])

function bookSpot() {
  router.push({ name: 'book-spot', params: { lot_id: prop.lot.lot_id } });
}
</script>
