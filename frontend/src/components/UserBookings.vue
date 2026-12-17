<template>
    <div class="row align-items-center text-center py-3 bg-light rounded mt-2 g-2">
      <div class="col-3 col-md-2">{{ prop.reservation.reservation_id }}</div>
      <div class="col-3 col-md-2">{{ prop.reservation.vehicle_number }}</div>
      <div class="col-3 col-md-2">{{ prop.reservation.lot_name }}</div>

      <div class="col-3 col-md-2">
        <span class="badge bg-success fs-6 px-3 py-2">
          {{ formatTimestamp(prop.reservation.booking_timestamp) }}
        </span>
      </div>

       <div class="col-3 col-md-2">
        <span class="badge bg-success fs-6 px-3 py-2">
          {{ formatTimestamp(prop.reservation.release_timestamp) }}
        </span>
      </div>

      <div class="col-3 col-md-2">
        <button class="btn btn-primary px-4" v-if="prop.reservation.release_timestamp === null" v-on:click="releaseSpot">Release</button>
        <button class="btn btn-success" v-if="prop.reservation.release_timestamp !== null" disabled>Parked Out</button>
      </div>
    </div>
</template>

<script setup>
import { useRouter } from 'vue-router';
const router = useRouter();
const prop = defineProps(['reservation'])

function formatTimestamp(ts) {
  if (!ts) return '';
  const date = new Date(ts);
  return isNaN(date.getTime()) ? ts : date.toLocaleString();
}
function releaseSpot() {
  router.push({ name: 'release-spot', params: { spot_id: prop.reservation.spot_id } });
}
</script>
