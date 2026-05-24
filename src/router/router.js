import { createRouter, createWebHistory } from 'vue-router'
import UnifiedLogin from '../view/UnifiedLogin.vue'
import Index from '../view/index.vue'
import EmployeeDashboard from '../view/employee-dashboard.vue'
import Equipment from '../view/equipment.vue'
import Deployment from '../view/deployment.vue'
import Report from '../view/report.vue'
import Support from '../view/support.vue'

const routes = [
    // ── Public (Login) ────────────────────
    {
        path: '/',
        name: 'Login',
        component: UnifiedLogin,
        meta: { public: true }
    },

    // ── Admin Protected Routes ────────────
    {
        path: '/dashboard',
        name: 'Index',
        component: Index,
        meta: { requiresAuth: true, role: 'admin' }
    },
    {
        path: '/settings',
        name: 'Settings',
        component: () => import('../view/Settings.vue'),
        meta: { requiresAuth: true } // accessible by both admin and user
    },
    {
        path: '/equipment',
        name: 'Equipment',
        component: Equipment,
        meta: { requiresAuth: true, role: 'admin' }
    },
    {
        path: '/deployment',
        name: 'Deployment',
        component: Deployment,
        meta: { requiresAuth: true, role: 'admin' }
    },
    {
        path: '/reports',
        name: 'Reports',
        component: Report,
        meta: { requiresAuth: true, role: 'admin' }
    },
    {
        path: '/support',
        name: 'Support',
        component: Support,
        meta: { requiresAuth: true }
    },

    // ── User Protected Routes ─────────────
    {
        path: '/employee/dashboard',
        name: 'EmployeeDashboard',
        component: EmployeeDashboard,
        meta: { requiresAuth: true, role: 'user' }
    }
]

const router = createRouter({
    history: createWebHistory(),
    routes
})

// Navigation guard – protect routes and handle role redirection
router.beforeEach((to, _from, next) => {
    const isPublic = to.meta?.public === true
    const requiresAuth = to.meta?.requiresAuth === true
    const token = localStorage.getItem('ckt_token')
    const userRole = localStorage.getItem('ckt_role')

    // If route requires authentication and there is no token
    if (requiresAuth && !token) {
        return next('/')
    }

    // If logged in user tries to visit the login page, redirect them based on their role
    if (isPublic && token) {
        if (userRole === 'admin') {
            return next('/dashboard')
        } else if (userRole === 'user') {
            return next('/employee/dashboard')
        }
    }

    // Role-based protection for authenticated routes
    if (requiresAuth && token) {
        // If route requires admin role but user is not admin
        if (to.meta.role === 'admin' && userRole !== 'admin') {
            return next('/employee/dashboard')
        }
        
        // If route requires user role but user is admin (optional: admins can view user dashboard too?)
        // Assuming admins shouldn't go to employee dashboard, or they can. Let's redirect admins to admin dashboard.
        if (to.meta.role === 'user' && userRole === 'admin') {
            return next('/dashboard')
        }
    }

    next()
})

export default router