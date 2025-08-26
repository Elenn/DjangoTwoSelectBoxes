import { createRouter, createWebHistory } from 'vue-router' 
import LoginView from "@/pages/LoginView";
import UserGoogiesView from "@/pages/UserGoogies";
import HomeView from "@/pages/HomeView";
import UserView from "@/pages/UserView";

const routes = [ 
    { path: '/', component: HomeView },
    { path: '/login', component: LoginView },
    { path: '/user-googies', component: UserGoogiesView },
    { path: '/user', component: UserView },
]

const router = createRouter({
  history: createWebHistory(process.env.BASE_URL),
  routes
})

export default router
