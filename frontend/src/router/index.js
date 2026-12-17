import { createRouter, createWebHistory } from 'vue-router'

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
    routes: [
      {
      path: '/login',
      name: 'login',
      component: () => import('../views/Login.vue'),
    },{
      path: '/',
      name: 'home',
      component:() => import('../views/Home.vue'),
    },{
      path: '/register',
      name: 'register',
      component: () => import('../views/Register.vue'),
    },
    {
      path: '/summary',
      name: 'summary',
      component: () => import('../views/UserSummary.vue'),
    },
    {
      path: '/user-dashboard',
      name: 'user-dashboard',
      component:() => import('../views/UserDashboard.vue'),
    },
    {
      path: '/book-spot/:lot_id',
      name: 'book-spot',
      component:() => import('../views/BookSpot.vue'),
    },
    {
      path: '/release-spot/:spot_id',
      name: 'release-spot',
      component: () => import('../views/ReleaseSpot.vue'),
    },
    {
      path: '/admin-dashboard',
      name: 'admin-dashboard',
      component: () => import('../views/AdminDashboard.vue'),
    },
    {
      path: '/admin/users',
      name: 'users',
      component: () => import('../views/ViewUsers.vue'),
    },
    {
      path: '/admin/search',
      name: 'search',
      component: () => import('../views/Search.vue'),
    },
    {
      path: '/admin/summary',
      name: 'admin-summary',
      component: () => import('../views/AdminSummary.vue'),
    },
    {
      path: '/admin/add-parking-lot',
      name: 'add-parking-lot',
      component: () => import('../views/AddParkingLot.vue'),
    },
    {
      path: '/admin/edit-or-delete-parking-lot/:id',
      name: 'edit-or-delete-parking-lot',
      component: () => import('../views/EditParkingLot.vue'),
    },
    {
      path: '/admin/parking-spot/:spot_id',
      name: 'admin-parking-spot',
      component: () => import('../views/ViewParkingSpot.vue'),
    }
  ]
})

export default router
