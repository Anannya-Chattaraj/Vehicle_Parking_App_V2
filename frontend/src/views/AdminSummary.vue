<script setup>
import { Bar } from 'vue-chartjs'
import { Chart as ChartJS, Title, Tooltip, Legend, BarElement, CategoryScale, LinearScale } from 'chart.js'
import { ref, onMounted } from 'vue'
import { useAuthStore } from '@/stores/auth'

const chartData = ref({
  labels: [],
  datasets: [{ label: 'Revenue per Lot', data: [] }]
})
const occupiedChartData = ref({
  labels: [],
  datasets: [{ label: 'Occupied Spots', data: [] }]
})
const authStore = useAuthStore()

ChartJS.register(Title, Tooltip, Legend, BarElement, CategoryScale, LinearScale)

onMounted(() => {
  GetRevenueData()
  GetOccupiedSpotsData()
})

async function GetRevenueData(){
  const response = await fetch('http://localhost:5000/admin/parking-lot/revenue', {
    method: 'GET',
    headers: { 'Authentication-Token': authStore.getAuthToken() }
  })
  if (response.ok) {
    const data = await response.json()
    const labels = []
    const revenues = []
    console.log(data)
    for (let i = 0; i < data.length; i++) {
      const lot = data[i]
      labels.push(lot.prime_location_name)
      revenues.push(lot.total_revenue)
    }
    chartData.value = {
      labels: labels,
      datasets: [{
        label: 'Revenue per Lot',
        data: revenues,
        backgroundColor: [
          '#FF6384',
          '#36A2EB',
          '#FFCE56',
          '#4BC0C0',
          '#9966FF',
          '#FF9F40'
        ].slice(0, labels.length)
      }]
    }
    console.log(chartData.value)
  }
}

async function GetOccupiedSpotsData(){
  const response = await fetch('http://localhost:5000/admin/parking-lot', {
    method: 'GET',
    headers: { 'Authentication-Token': authStore.getAuthToken() }
  })
  if (response.ok) {
    const data = await response.json()
    const labels = []
    const occupied = []
    for (let i = 0; i < data.length; i++) {
      const lot = data[i]
      const occupancyRate = (lot.number_of_occupied_spots / lot.number_of_slots * 100) || 0
      labels.push(lot.prime_location_name)
      occupied.push(occupancyRate)
    }
    occupiedChartData.value = {
      labels: labels,
      datasets: [{
        label: 'Occupied Spots %',
        data: occupied,
        backgroundColor: [
          '#FF6384',
          '#36A2EB',
          '#FFCE56',
          '#4BC0C0',
          '#9966FF',
          '#FF9F40'
        ].slice(0, labels.length)
      }]
    }
  }
}

const revenuechartOptions = {
  responsive: true,
  maintainAspectRatio: false,
  plugins: {
    title: {
      display: true,
      text: 'Revenue per Parking Lot',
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
        text: 'Revenue'
      },
      beginAtZero: true
    }
  }
}

const occupancyChartOptions = {
  responsive: true,
  maintainAspectRatio: false,
  plugins: {
    title: {
      display: true,
      text: 'Occupied Spots per Parking Lot',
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
        text: '% of Occupied Spots'
      },
      beginAtZero: true
    }
  }
}
</script>

<template>
  <div style="height:400px; width:1000px; margin:auto;">
    <Bar :data="chartData" :options="revenuechartOptions" />
  </div>
  <div style="height:400px; width:1000px; margin:auto; margin-top:32px;">
    <Bar :data="occupiedChartData" :options="occupancyChartOptions" />
  </div>
</template>