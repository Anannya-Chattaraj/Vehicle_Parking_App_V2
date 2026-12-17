<template>
    <div class="login-container" style="padding: 20px; margin: 40px auto; max-width: 400px; box-shadow: 0 0 10px rgba(0,0,0,0.1); border-radius: 8px; width: 90vw;">
        <h2>Login</h2>
        <form v-on:submit.prevent="handleLogin">
            <div class="mb-3">
                <label for="username" class="form-label">Username</label>
                <input type="text" class="form-control" id="username" v-model="username" required>
            </div>
            <div class="mb-3">
                <label for="password" class="form-label">Password</label>
                <input type="password" class="form-control" id="password" v-model="password" required>
            </div>
            <button type="submit" class="btn btn-primary">Login</button>
        </form>
    </div>
</template>

<script setup>
import { ref } from 'vue';
import { useRouter } from 'vue-router';
import { useAuthStore } from '@/stores/auth';

const authStore = useAuthStore();
const router = useRouter();

const username = ref('');
const password = ref('');

async function handleLogin() {
    const response = await fetch('http://localhost:5000/Login', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({
            username: username.value,
            password: password.value
        }),
    });
   if (!response.ok) {
       const errorData = await response.json();

       alert(`Login failed: ${errorData.message}`);
   }
   else {
       const data = await response.json();
       alert(`Login successful! Welcome, ${username.value}`);

       const userdetails = {
              username: data.user.username,
              role: data.user.role
       }
       authStore.setUserCreds(data.user.auth_token, userdetails);

        if (userdetails.role && userdetails.role.includes('admin')) {
            router.push('/admin-dashboard');
        } else {
            router.push('/user-dashboard');
        }
   }
}
</script>
