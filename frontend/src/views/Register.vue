<template>
     <div class="register-container" style="padding: 20px; margin: 40px auto; max-width: 400px; box-shadow: 0 0 10px rgba(0,0,0,0.1); border-radius: 8px; width: 90vw;">
        <h2>Register</h2>
        <form v-on:submit.prevent="handleRegister">
             <div class="mb-3">
                <label for="username" class="form-label">Username</label>
                <input type="text" class="form-control" id="username" v-model="username" required>
            </div>
            <div class="mb-3">
                <label for="email" class="form-label">Email</label>
                <input type="email" class="form-control" id="email" v-model="email" required>
            </div>
            <div class="mb-3">
                <label for="password" class="form-label">Password</label>
                <input type="password" class="form-control" id="password" v-model="password" @focus="showHelp = true" @blur="showHelp = false" required>
                <div id="passwordHelpBlock1" v-bind:class="lengthClass">
                 Password must be at least 8 characters long.
                </div>
                 <div id="passwordHelpBlock2" v-bind:class="digitClass">
                 Password must contain at least one digit.
                </div>
                 <div id="passwordHelpBlock3" v-bind:class="letterClass">
                Password must contain at least one letter.
                </div>
            </div>
            <button type="submit" class="btn btn-primary">Register</button>
        </form>
    </div>
</template>

<script setup>
import { ref, computed } from 'vue';
import { useRouter } from 'vue-router';
const router = useRouter();
const showHelp = ref(false);

const username = ref('');
const password = ref('');
const email = ref('');

const lengthClass = computed(() =>
    showHelp.value
        ? (password.value.length > 7 ? 'form-text text-success' : 'form-text text-danger')
        : 'form-text'
);
const letterClass = computed(() =>
    showHelp.value
        ? (/[A-Za-z]/.test(password.value) ? 'form-text text-success' : 'form-text text-danger')
        : 'form-text'
);
const digitClass = computed(() =>
    showHelp.value
        ? (/[0-9]/.test(password.value) ? 'form-text text-success' : 'form-text text-danger')
        : 'form-text'

);

const handleRegister = async () => {
    const response = await fetch('http://localhost:5000/Register', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({
            username: username.value,
            password: password.value,
            email: email.value
        })
    });

    if (response.ok) {
        alert(`Registration successful! ${username.value}`);
        router.push('/login');
    } else {
         const errorData = await response.json();
        // Show error message to the user
        alert(`Registration failed: ${errorData.message}`);
    }
};
</script>