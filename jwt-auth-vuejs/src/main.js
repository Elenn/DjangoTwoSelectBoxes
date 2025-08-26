import { createApp } from 'vue'
import App from './App.vue' 
import vSelect from 'vue-select'
import router from './router'
import store from './store'
import 'vue-select/dist/vue-select.css'

createApp(App)
    .use(store)
    .use(router)
    .component('v-select', vSelect)
    .mount('#app')
