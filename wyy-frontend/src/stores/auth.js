import { defineStore } from 'pinia'
import { userAPI } from '@/api'
import { ElMessage } from 'element-plus'

export const useAuthStore = defineStore('auth', {
  state: () => ({
    user: null,
    token: null,
    isAuthenticated: false,
    loading: false
  }),

  getters: {
    // 获取用户信息
    userInfo: (state) => state.user,

    // 检查是否已登录
    isLoggedIn: (state) => state.isAuthenticated && !!state.token,

    // 获取用户显示名称
    displayName: (state) => {
      if (state.user) {
        return state.user.username
      }
      return '未登录'
    }
  },

  actions: {
    // 初始化认证状态（从 localStorage 恢复）
    initAuth() {
      const token = localStorage.getItem('token')
      const user = localStorage.getItem('user')

      if (token && user) {
        try {
          this.token = token
          this.user = JSON.parse(user)
          this.isAuthenticated = true
        } catch (error) {
          console.error('解析用户信息失败:', error)
          this.logout()
        }
      }
    },

    // 用户注册
    async register(userData) {
      this.loading = true
      try {
        const response = await userAPI.register(userData)

        if (response.data.success) {
          const { user, token } = response.data.data

          // 保存到状态
          this.user = user
          this.token = token
          this.isAuthenticated = true

          // 保存到 localStorage
          localStorage.setItem('token', token)
          localStorage.setItem('user', JSON.stringify(user))

          ElMessage.success('注册成功！')
          return { success: true, user, token }
        } else {
          ElMessage.error(response.data.message || '注册失败')
          return { success: false, message: response.data.message }
        }
      } catch (error) {
        const message = error.response?.data?.message || '注册失败，请稍后重试'
        ElMessage.error(message)
        return { success: false, message }
      } finally {
        this.loading = false
      }
    },

    // 用户登录
    async login(credentials) {
      this.loading = true
      try {
        const response = await userAPI.login(credentials)

        if (response.data.success) {
          const { user, token } = response.data.data

          // 保存到状态
          this.user = user
          this.token = token
          this.isAuthenticated = true

          // 保存到 localStorage
          localStorage.setItem('token', token)
          localStorage.setItem('user', JSON.stringify(user))

          ElMessage.success('登录成功！')
          return { success: true, user, token }
        } else {
          ElMessage.error(response.data.message || '登录失败')
          return { success: false, message: response.data.message }
        }
      } catch (error) {
        const message = error.response?.data?.message || '登录失败，请稍后重试'
        ElMessage.error(message)
        return { success: false, message }
      } finally {
        this.loading = false
      }
    },

    // 获取用户信息
    async fetchUserProfile() {
      if (!this.token) return

      try {
        const response = await userAPI.getProfile()

        if (response.data.success) {
          this.user = response.data.data
          // 更新 localStorage 中的用户信息
          localStorage.setItem('user', JSON.stringify(this.user))
        }
      } catch (error) {
        console.error('获取用户信息失败:', error)
        // 如果获取失败，可能 token 已过期
        if (error.response?.status === 401) {
          this.logout()
        }
      }
    },

    // 更新用户信息
    async updateProfile(userData) {
      this.loading = true
      try {
        const response = await userAPI.updateProfile(userData)

        if (response.data.success) {
          this.user = response.data.data
          // 更新 localStorage 中的用户信息
          localStorage.setItem('user', JSON.stringify(this.user))

          ElMessage.success('用户信息更新成功！')
          return { success: true, user: this.user }
        } else {
          ElMessage.error(response.data.message || '更新失败')
          return { success: false, message: response.data.message }
        }
      } catch (error) {
        const message = error.response?.data?.message || '更新失败，请稍后重试'
        ElMessage.error(message)
        return { success: false, message }
      } finally {
        this.loading = false
      }
    },

    // 退出登录
    logout() {
      // 清除状态
      this.user = null
      this.token = null
      this.isAuthenticated = false

      // 清除 localStorage
      localStorage.removeItem('token')
      localStorage.removeItem('user')

      ElMessage.success('已退出登录')
    },

    // 检查认证状态
    checkAuth() {
      const token = localStorage.getItem('token')
      const user = localStorage.getItem('user')

      if (!token || !user) {
        this.logout()
        return false
      }

      try {
        const parsedUser = JSON.parse(user)
        this.user = parsedUser
        this.token = token
        this.isAuthenticated = true
        return true
      } catch (error) {
        this.logout()
        return false
      }
    }
  }
})
