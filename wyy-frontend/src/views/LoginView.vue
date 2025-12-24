<template>
  <div class="min-h-screen flex items-center justify-center bg-gray-50 py-12 px-4 sm:px-6 lg:px-8">
    <div class="max-w-md w-full space-y-8">
      <div>
        <h2 class="mt-6 text-center text-3xl font-extrabold text-gray-900">
          {{ isLogin ? '登录账户' : '注册账户' }}
        </h2>
        <p class="mt-2 text-center text-sm text-gray-600">
          {{ isLogin ? '还没有账户？' : '已有账户？' }}
          <button
            @click="toggleMode"
            class="font-medium text-blue-600 hover:text-blue-500 transition-colors"
          >
            {{ isLogin ? '立即注册' : '立即登录' }}
          </button>
        </p>
      </div>

      <form class="mt-8 space-y-6" @submit.prevent="handleSubmit">
        <div class="space-y-4">
          <!-- 用户名 -->
          <div>
            <label for="username" class="block text-sm font-medium text-gray-700">
              用户名
            </label>
            <el-input
              id="username"
              v-model="form.username"
              placeholder="请输入用户名"
              :prefix-icon="User"
              class="mt-1"
              :status="errors.username ? 'error' : ''"
              @blur="validateField('username')"
            />
            <div v-if="errors.username" class="mt-1 text-sm text-red-600">
              {{ errors.username }}
            </div>
          </div>

          <!-- 注册模式下的额外字段 -->
          <div v-if="!isLogin">
            <!-- 手机号 -->
            <div>
              <label for="phone" class="block text-sm font-medium text-gray-700">
                手机号
              </label>
              <el-input
                id="phone"
                v-model="form.phone"
                placeholder="请输入11位手机号"
                :prefix-icon="Phone"
                class="mt-1"
                :status="errors.phone ? 'error' : ''"
                @blur="validateField('phone')"
              />
              <div v-if="errors.phone" class="mt-1 text-sm text-red-600">
                {{ errors.phone }}
              </div>
            </div>

            <!-- 邮箱 -->
            <div>
              <label for="email" class="block text-sm font-medium text-gray-700">
                邮箱
              </label>
              <el-input
                id="email"
                v-model="form.email"
                type="email"
                placeholder="请输入邮箱地址"
                :prefix-icon="Message"
                class="mt-1"
                :status="errors.email ? 'error' : ''"
                @blur="validateField('email')"
              />
              <div v-if="errors.email" class="mt-1 text-sm text-red-600">
                {{ errors.email }}
              </div>
            </div>

            <!-- 性别 -->
            <div>
              <label class="block text-sm font-medium text-gray-700 mb-2">
                性别
              </label>
              <el-radio-group v-model="form.gender" class="flex gap-6">
                <el-radio label="男">男</el-radio>
                <el-radio label="女">女</el-radio>
                <el-radio label="保密">保密</el-radio>
              </el-radio-group>
            </div>
          </div>

          <!-- 密码 -->
          <div>
            <label for="password" class="block text-sm font-medium text-gray-700">
              密码
            </label>
            <el-input
              id="password"
              v-model="form.password"
              type="password"
              placeholder="请输入密码"
              :prefix-icon="Lock"
              class="mt-1"
              :status="errors.password ? 'error' : ''"
              @blur="validateField('password')"
            />
            <div v-if="errors.password" class="mt-1 text-sm text-red-600">
              {{ errors.password }}
            </div>
          </div>
        </div>

        <!-- 提交按钮 -->
        <div>
          <el-button
            type="primary"
            class="w-full"
            :loading="authStore.loading"
            @click="handleSubmit"
          >
            {{ isLogin ? '登录' : '注册' }}
          </el-button>
        </div>
      </form>
    </div>
  </div>
</template>

<script setup>
import { ref, reactive, computed, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from '@/stores/auth'
import { ElMessage } from 'element-plus'
import { User, Lock, Phone, Message } from '@element-plus/icons-vue'

// 组合式 API
const router = useRouter()
const authStore = useAuthStore()

// 响应式数据
const isLogin = ref(true) // true: 登录模式, false: 注册模式

// 表单数据
const form = reactive({
  username: '',
  password: '',
  phone: '',
  email: '',
  gender: '保密'
})

// 表单验证错误
const errors = reactive({
  username: '',
  password: '',
  phone: '',
  email: ''
})

// 正则表达式验证规则
const validatePhone = (phone) => {
  const phoneRegex = /^1[3-9]\d{9}$/
  if (!phone) return '手机号不能为空'
  if (!phoneRegex.test(phone)) return '手机号格式不正确，必须为11位数字，以1开头'
  return ''
}

const validateEmail = (email) => {
  const emailRegex = /^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$/
  if (!email) return '邮箱不能为空'
  if (!emailRegex.test(email)) return '邮箱格式不正确'
  return ''
}

// 表单验证
const validateField = (field) => {
  switch (field) {
    case 'username':
      errors.username = form.username ? '' : '用户名不能为空'
      break
    case 'password':
      if (!form.password) {
        errors.password = '密码不能为空'
      } else if (form.password.length < 6) {
        errors.password = '密码长度不能少于6位'
      } else {
        errors.password = ''
      }
      break
    case 'phone':
      if (!isLogin.value) {
        errors.phone = validatePhone(form.phone)
      }
      break
    case 'email':
      if (!isLogin.value) {
        errors.email = validateEmail(form.email)
      }
      break
  }
}

// 验证整个表单
const validateForm = () => {
  let isValid = true

  // 清空错误
  Object.keys(errors).forEach(key => {
    errors[key] = ''
  })

  // 验证必填字段
  if (!form.username.trim()) {
    errors.username = '用户名不能为空'
    isValid = false
  }

  if (!form.password) {
    errors.password = '密码不能为空'
    isValid = false
  } else if (form.password.length < 6) {
    errors.password = '密码长度不能少于6位'
    isValid = false
  }

  // 注册模式下的额外验证
  if (!isLogin.value) {
    const phoneError = validatePhone(form.phone)
    if (phoneError) {
      errors.phone = phoneError
      isValid = false
    }

    const emailError = validateEmail(form.email)
    if (emailError) {
      errors.email = emailError
      isValid = false
    }
  }

  return isValid
}

// 切换登录/注册模式
const toggleMode = () => {
  isLogin.value = !isLogin.value
  // 清空表单和错误
  Object.keys(form).forEach(key => {
    form[key] = key === 'gender' ? '保密' : ''
  })
  Object.keys(errors).forEach(key => {
    errors[key] = ''
  })
}

// 提交表单
const handleSubmit = async () => {
  if (!validateForm()) {
    ElMessage.error('请检查表单填写是否正确')
    return
  }

  try {
    let result
    if (isLogin.value) {
      // 登录
      result = await authStore.login({
        username: form.username,
        password: form.password
      })
    } else {
      // 注册
      result = await authStore.register({
        username: form.username,
        password: form.password,
        phone: form.phone,
        email: form.email,
        gender: form.gender
      })
    }

    if (result.success) {
      // 登录成功，跳转到首页
      router.push('/')
    }
  } catch (error) {
    console.error('认证失败:', error)
  }
}

// 组件挂载时检查是否已登录
onMounted(() => {
  if (authStore.isLoggedIn) {
    router.push('/')
  }
})
</script>

<style scoped>
/* 自定义样式 */
.el-input {
  --el-input-border-radius: 6px;
}

.el-button {
  --el-button-border-radius: 6px;
}
</style>
