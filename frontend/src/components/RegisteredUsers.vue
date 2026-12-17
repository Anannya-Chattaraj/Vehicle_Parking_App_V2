<template>
    <div class="row align-items-center text-center py-3 bg-light rounded mt-2 g-2">
    <div class="col-3 col-md-4">{{ prop.users.id }}</div>
    <div class="col-4 col-md-4">{{ prop.users.username }}</div>
    <div class="col-3 col-md-4">{{ prop.users.email }}</div>
    </div>
</template>

<script setup>
  const prop = defineProps(['users'])
</script>

