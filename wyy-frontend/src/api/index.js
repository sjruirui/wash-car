import axios from 'axios'

// 创建 axios 实例
const api = axios.create({
  baseURL: 'http://127.0.0.1:5000/api', // 后端 API 基础 URL (本地后端)
  timeout: 10000, // 请求超时时间
  headers: {
    'Content-Type': 'application/json'
  }
})

// 请求拦截器 - 添加认证令牌
api.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem('token')
    if (token) {
      config.headers.Authorization = `Bearer ${token}`
    }
    return config
  },
  (error) => {
    return Promise.reject(error)
  }
)

// 响应拦截器 - 处理认证错误
api.interceptors.response.use(
  (response) => {
    return response
  },
  (error) => {
    if (error.response && error.response.status === 401) {
      // 认证失败，清除本地存储的令牌
      localStorage.removeItem('token')
      localStorage.removeItem('user')
      // 可以在这里触发全局的登录过期事件
      window.dispatchEvent(new CustomEvent('auth-expired'))
    }
    return Promise.reject(error)
  }
)

// 用户相关 API
export const userAPI = {
  // 用户注册
  register: (userData) => {
    return api.post('/register', userData)
  },

  // 用户登录
  login: (credentials) => {
    return api.post('/login', credentials)
  },

  // 获取用户信息
  getProfile: () => {
    return api.get('/user/profile')
  },

  // 更新用户信息
  updateProfile: (userData) => {
    return api.put('/user/profile', userData)
  },

  // 修改密码
  changePassword: (passwordData) => {
    return api.put('/user/change-password', passwordData)
  }
}

// 套餐相关 API
export const packageAPI = {
  // 获取所有套餐
  getPackages: () => {
    return api.get('/packages')
  }
}

// 订单相关 API
export const orderAPI = {
  // 获取用户订单
  getOrders: () => {
    return api.get('/orders')
  },

  // 创建订单
  createOrder: (orderData) => {
    return api.post('/orders', orderData)
  },

  // 更新订单状态
  updateOrderStatus: (orderId, status) => {
    return api.put(`/orders/${orderId}/status`, { status })
  },

  // 删除订单
  deleteOrder: (orderId) => {
    return api.delete(`/orders/${orderId}`)
  }
}

export default api
