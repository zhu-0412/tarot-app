import { createRouter, createWebHistory } from 'vue-router'

const router = createRouter({
  history: createWebHistory(),
  routes: [
    {
      path: '/',
      name: 'Home',
      component: () => import('../pages/Home.vue'),
    },
    {
      path: '/reading',
      name: 'Reading',
      component: () => import('../pages/Reading.vue'),
    },
    {
      path: '/result/:id',
      name: 'Result',
      component: () => import('../pages/Result.vue'),
    },
    {
      path: '/history',
      name: 'History',
      component: () => import('../pages/History.vue'),
    },
  ],
})

export default router
