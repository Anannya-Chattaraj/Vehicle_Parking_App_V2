<template>
  <div>
    <h1 style="text-align: center;">User Summary</h1>
    <div style="height:400px; width:1000px; margin:auto;">
      <Line :data="chartData" :options="chartOptions" />
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue';
import { useAuthStore } from '@/stores/auth';
import { Line } from 'vue-chartjs';
import { Chart as ChartJS, Title, Tooltip, Legend, LineElement, PointElement, CategoryScale, LinearScale } from 'chart.js';
ChartJS.register(Title, Tooltip, Legend, LineElement, PointElement, CategoryScale, LinearScale);

const authStore = useAuthStore();
const chartData = ref({
  labels: [],
  datasets: [
    { label: 'Total Hours Parked', data: [], borderColor: '#36A2EB', backgroundColor: 'rgba(54,162,235,0.2)', fill: false },
    { label: 'Total Amount Paid', data: [], borderColor: '#FF6384', backgroundColor: 'rgba(255,99,132,0.2)', fill: false }
  ]
});

async function fetchUserBookings(){
  const response = await fetch('http://localhost:5000/user-bookings', {
    method: 'GET',
    headers: {
      'Content-Type': 'application/json',
      'Authentication-Token': authStore.getAuthToken()
    }
  });
  if (!response.ok) {
    return;
  }
  const data = await response.json();
  // Chart data calculation
  const lotMap = {};
  for (const booking of data) {
    const lotName = booking.prime_location_name || booking.lot_name || 'Unknown';
    if (!lotMap[lotName]) {
      lotMap[lotName] = { hours: 0, amount: 0 };
    }
    // Calculate hours parked
    if (booking.booking_timestamp && booking.release_timestamp) {
      const start = new Date(booking.booking_timestamp);
      const end = new Date(booking.release_timestamp);
      const hours = (end - start) / (1000 * 60 * 60);
      lotMap[lotName].hours += hours > 0 ? hours : 0;
    }
    // Add amount paid
    if (booking.parking_cost) {
      lotMap[lotName].amount += booking.parking_cost;
    }
  }
  chartData.value = {
    labels: Object.keys(lotMap),
    datasets: [
      { label: 'Total Hours Parked', data: Object.values(lotMap).map(l => l.hours), borderColor: '#36A2EB', backgroundColor: 'rgba(54,162,235,0.2)', fill: false },
      { label: 'Total Amount Paid', data: Object.values(lotMap).map(l => l.amount), borderColor: '#FF6384', backgroundColor: 'rgba(255,99,132,0.2)', fill: false }
    ]
  };
}

const chartOptions = {
  responsive: true,
  maintainAspectRatio: false,
  plugins: {
    title: {
      display: true,
      text: 'Hours Parked vs Amount Paid per Lot',
      font: { size: 18 }
    },
    legend: {
      display: true,
      position: 'top'
    }
  },
  scales: {
    x: {
      title: {
        display: true,
        text: 'Parking Lot'
      }
    },
    y: {
      title: {
        display: true,
        text: 'Value'
      },
      beginAtZero: true
    }
  }
};

onMounted(() => {
  fetchUserBookings();
});
</script>

<style scoped>
</style>