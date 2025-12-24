<template>
  <div class="min-h-screen w-full flex flex-col">
    <!-- 未登录用户提示 -->
    <div v-if="!authStore.isLoggedIn" class="flex-1 flex items-center justify-center px-4 sm:px-6 lg:px-8">
      <div class="text-center max-w-md mx-auto">
        <div class="mb-8">
          <el-icon size="80" class="text-gray-300 mb-4"><User /></el-icon>
          <h2 class="text-2xl font-bold text-gray-900 mb-4">欢迎使用洗车预约系统</h2>
          <p class="text-gray-600 mb-6">请先登录或注册以访问完整功能</p>
        </div>
        <el-button
          type="primary"
          size="large"
          @click="$emit('show-login')"
          class="px-8"
        >
          立即登录
        </el-button>
      </div>
    </div>

    <!-- 已登录用户的主内容区域 - 使用flexbox垂直居中 -->
    <div v-else class="flex-1 flex items-center justify-center px-4 sm:px-6 lg:px-8">
      <div class="w-full max-w-6xl">
        <!-- 欢迎区域 -->
        <div class="text-center mb-16">
          <h1 class="text-5xl md:text-6xl font-bold text-gray-900 mb-6">
            洗车预约系统
          </h1>
          <p class="text-xl md:text-2xl text-gray-600 mb-8">
            专业、高效的汽车清洁服务
          </p>
          <p class="text-lg text-gray-500">
            让您的爱车焕然一新，体验便捷的在线预约服务
          </p>
        </div>

        <!-- 快速操作卡片 - 左右分布布局 -->
        <div class="grid grid-cols-1 lg:grid-cols-3 gap-8 mb-20">
          <router-link
            to="/packages"
            class="group bg-white rounded-2xl shadow-lg p-8 hover:shadow-2xl transition-all duration-300 transform hover:-translate-y-2"
          >
            <div class="text-center">
              <div class="inline-flex items-center justify-center w-20 h-20 bg-blue-100 rounded-full mb-6 group-hover:bg-blue-200 transition-colors">
                <el-icon size="32" class="text-blue-600"><Service /></el-icon>
              </div>
              <h3 class="text-2xl font-bold text-gray-900 mb-4">套餐服务</h3>
              <p class="text-gray-600 leading-relaxed">查看各种洗车套餐，选择最适合您的服务</p>
            </div>
          </router-link>

          <router-link
            to="/appointment"
            class="group bg-white rounded-2xl shadow-lg p-8 hover:shadow-2xl transition-all duration-300 transform hover:-translate-y-2"
          >
            <div class="text-center">
              <div class="inline-flex items-center justify-center w-20 h-20 bg-green-100 rounded-full mb-6 group-hover:bg-green-200 transition-colors">
                <el-icon size="32" class="text-green-600"><Calendar /></el-icon>
              </div>
              <h3 class="text-2xl font-bold text-gray-900 mb-4">预约服务</h3>
              <p class="text-gray-600 leading-relaxed">在线预约洗车服务，方便快捷</p>
            </div>
          </router-link>

          <router-link
            to="/profile"
            class="group bg-white rounded-2xl shadow-lg p-8 hover:shadow-2xl transition-all duration-300 transform hover:-translate-y-2"
          >
            <div class="text-center">
              <div class="inline-flex items-center justify-center w-20 h-20 bg-purple-100 rounded-full mb-6 group-hover:bg-purple-200 transition-colors">
                <el-icon size="32" class="text-purple-600"><User /></el-icon>
              </div>
              <h3 class="text-2xl font-bold text-gray-900 mb-4">个人中心</h3>
              <p class="text-gray-600 leading-relaxed">查看订单记录，管理个人信息</p>
            </div>
          </router-link>
        </div>

        <!-- 服务特点 - 网格布局 -->
        <div class="bg-gradient-to-r from-blue-50 to-purple-50 rounded-3xl p-12">
          <h2 class="text-3xl font-bold text-gray-900 mb-12 text-center">
            为什么选择我们？
          </h2>
          <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-8">
            <div class="text-center">
              <div class="inline-flex items-center justify-center w-16 h-16 bg-blue-100 rounded-full mb-4">
                <el-icon size="24" class="text-blue-600"><Check /></el-icon>
              </div>
              <h4 class="text-lg font-bold text-gray-900 mb-3">专业服务</h4>
              <p class="text-gray-600">经验丰富的专业技师，为您的爱车提供优质服务</p>
            </div>
            <div class="text-center">
              <div class="inline-flex items-center justify-center w-16 h-16 bg-green-100 rounded-full mb-4">
                <el-icon size="24" class="text-green-600"><Clock /></el-icon>
              </div>
              <h4 class="text-lg font-bold text-gray-900 mb-3">便捷预约</h4>
              <p class="text-gray-600">24小时在线预约，随时随地安排服务时间</p>
            </div>
            <div class="text-center">
              <div class="inline-flex items-center justify-center w-16 h-16 bg-purple-100 rounded-full mb-4">
                <el-icon size="24" class="text-purple-600"><PriceTag /></el-icon>
              </div>
              <h4 class="text-lg font-bold text-gray-900 mb-3">价格透明</h4>
              <p class="text-gray-600">明码标价，无隐形消费，让您明明白白消费</p>
            </div>
            <div class="text-center">
              <div class="inline-flex items-center justify-center w-16 h-16 bg-red-100 rounded-full mb-4">
                <el-icon size="24" class="text-red-600"><Star /></el-icon>
              </div>
              <h4 class="text-lg font-bold text-gray-900 mb-3">品质保证</h4>
              <p class="text-gray-600">严格的质量把控，确保服务质量和客户满意</p>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useAuthStore } from '@/stores/auth'
import { Service, Calendar, User, Check, Clock, PriceTag, Star } from '@element-plus/icons-vue'

const authStore = useAuthStore()
const showLoginPrompt = ref(false)

// 检查用户登录状态
onMounted(() => {
  if (!authStore.isLoggedIn) {
    showLoginPrompt.value = true
  }
})
</script>

<style scoped>
.router-link-active {
  @apply text-blue-600 bg-blue-50;
}
</style>
