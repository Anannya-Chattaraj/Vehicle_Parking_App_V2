import {ref, computed} from 'vue';
import { defineStore } from 'pinia';

export const useAuthStore = defineStore('auth', () => {
    const auth_token = ref(localStorage.getItem('auth_token')|| null);
    const user = ref(JSON.parse(localStorage.getItem('user'))|| null);
    const isAuthenticated = computed(() => auth_token.value != null);

    function setUserCreds(token, userData) {
        localStorage.setItem('user', JSON.stringify(userData));
        localStorage.setItem('auth_token', token);
        auth_token.value = token;
        user.value = userData;
    }
    function clearUserCreds() {
        localStorage.removeItem('auth_token');
        auth_token.value = null;
        localStorage.removeItem('user');
        user.value = null;
    }

    function getAuthToken() {
        return auth_token.value;
    }

    function getUserRoles(){
        return user.value ? user.value.role : [];
    }
    return { isAuthenticated, setUserCreds, clearUserCreds, getAuthToken, getUserRoles };
});