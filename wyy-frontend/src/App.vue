<template>
  <div id="app" class="w-screen min-h-screen">
    <!-- 导航栏 -->
    <el-header class="bg-white shadow-sm border-b">
      <div class="w-full px-4 sm:px-6 lg:px-8">
        <div class="flex justify-between items-center h-16">
          <!-- 左侧：logo和导航 -->
          <div class="flex items-center space-x-8">
            <router-link to="/" class="text-xl font-bold text-gray-900">
              洗车预约系统
            </router-link>

            <nav v-if="authStore.isLoggedIn" class="hidden md:flex space-x-6">
              <router-link
                to="/"
                class="text-gray-700 hover:text-blue-600 px-3 py-2 rounded-md text-sm font-medium transition-colors"
                :class="{ 'text-blue-600 bg-blue-50': $route.name === 'home' }"
              >
                首页
              </router-link>
              <router-link
                to="/packages"
                class="text-gray-700 hover:text-blue-600 px-3 py-2 rounded-md text-sm font-medium transition-colors"
                :class="{ 'text-blue-600 bg-blue-50': $route.name === 'packages' }"
              >
                套餐服务
              </router-link>
              <router-link
                to="/appointment"
                class="text-gray-700 hover:text-blue-600 px-3 py-2 rounded-md text-sm font-medium transition-colors"
                :class="{ 'text-blue-600 bg-blue-50': $route.name === 'appointment' }"
              >
                预约服务
              </router-link>
            </nav>
          </div>

          <!-- 右侧：用户信息和操作 -->
          <div class="flex items-center space-x-4">
            <template v-if="authStore.isLoggedIn">
              <span class="text-sm text-gray-700">
                欢迎，{{ authStore.displayName }}
              </span>

              <el-dropdown @command="handleUserCommand">
                <el-button link class="flex items-center">
                  <el-icon><User /></el-icon>
                  <el-icon class="ml-1"><ArrowDown /></el-icon>
                </el-button>
                <template #dropdown>
                  <el-dropdown-menu>
                    <el-dropdown-item command="profile">个人中心</el-dropdown-item>
                    <el-dropdown-item command="logout" divided>退出登录</el-dropdown-item>
                  </el-dropdown-menu>
                </template>
              </el-dropdown>
            </template>

            <template v-else>
              <el-button type="primary" @click="showLoginModal = true">
                登录 / 注册
              </el-button>
            </template>
          </div>
        </div>
      </div>
    </el-header>

    <!-- 主要内容区域 -->
    <el-main class="flex-1">
      <router-view @show-login="showLoginModal = true" />
    </el-main>

    <!-- 页脚 -->
    <el-footer v-if="authStore.isLoggedIn" class="bg-gray-50 border-t">
      <div class="w-full px-4 sm:px-6 lg:px-8 py-6">
        <div class="text-center text-sm text-gray-500">
          © 2025 洗车预约系统. All rights reserved.
        </div>
      </div>
    </el-footer>

    <!-- 登录注册弹窗 -->
    <el-dialog
      v-model="showLoginModal"
      title="登录 / 注册"
      width="400px"
      :close-on-click-modal="false"
      :show-close="true"
      center
    >
      <LoginModal @close="showLoginModal = false" @success="handleLoginSuccess" />
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useAuthStore } from '@/stores/auth'
import { User, ArrowDown } from '@element-plus/icons-vue'
import { ElMessageBox } from 'element-plus'
import LoginModal from '@/components/LoginModal.vue'

const authStore = useAuthStore()

// 弹窗状态
const showLoginModal = ref(false)

// 处理用户下拉菜单命令
const handleUserCommand = (command) => {
  switch (command) {
    case 'profile':
      // 跳转到个人中心
      break
    case 'logout':
      ElMessageBox.confirm(
        '确定要退出登录吗？',
        '提示',
        {
          confirmButtonText: '确定',
          cancelButtonText: '取消',
          type: 'warning',
        }
      ).then(() => {
        authStore.logout()
      }).catch(() => {
        // 用户取消操作
      })
      break
  }
}

// 处理登录成功
const handleLoginSuccess = () => {
  showLoginModal.value = false
}

// 应用启动时初始化认证状态
onMounted(() => {
  authStore.initAuth()
})
</script>

<style>
/* 全屏布局样式 */
#app {
  min-height: 100vh;
  width: 100vw;
  display: flex;
  flex-direction: column;
}

/* Element Plus 全局样式覆盖 */
.el-header {
  padding: 0;
  height: auto;
  flex-shrink: 0;
}

.el-main {
  padding: 0;
  flex: 1;
  display: flex;
  flex-direction: column;
}

.el-footer {
  padding: 0;
  flex-shrink: 0;
}

/* 路由链接样式 */
.router-link-active {
  color: #2563eb !important;
  background-color: #eff6ff !important;
}

/* 确保弹窗在全屏环境中正确显示 */
.el-dialog {
  --el-dialog-margin-top: 5vh;
}

/* 响应式调整 */
@media (max-width: 768px) {
  .el-header .hidden.md\\:flex {
    display: none !important;
  }
}
</style>