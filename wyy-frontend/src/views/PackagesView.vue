<template>
  <div class="min-h-screen w-full">
    <!-- 主要内容区域 -->
    <div class="flex-1 py-8 px-4 sm:px-6 lg:px-8">
      <div class="max-w-7xl mx-auto">
        <!-- 页面标题 -->
        <div class="text-center mb-12">
          <h1 class="text-4xl font-bold text-gray-900 mb-4">洗车套餐服务</h1>
          <p class="text-xl text-gray-600">选择最适合您的专业洗车服务套餐</p>
        </div>

        <!-- 加载状态 -->
        <div v-if="loading" class="text-center py-12">
          <el-icon size="32" class="is-loading text-blue-600">
            <Loading />
          </el-icon>
          <p class="mt-4 text-gray-600">加载套餐信息中...</p>
        </div>

        <!-- 套餐卡片网格 -->
        <div v-else-if="packages.length > 0" class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8 mb-12">
          <div
            v-for="packageItem in packages"
            :key="packageItem.id"
            class="bg-white rounded-2xl shadow-lg overflow-hidden hover:shadow-2xl transition-all duration-300 transform hover:-translate-y-1"
          >
            <!-- 套餐头部 -->
            <div class="bg-gradient-to-r from-blue-500 to-purple-600 p-6 text-white">
              <h3 class="text-2xl font-bold mb-2">{{ packageItem.name }}</h3>
              <div class="flex items-center justify-between">
                <span class="text-3xl font-bold">¥{{ packageItem.price }}</span>
                <span class="text-sm opacity-90">{{ packageItem.duration }}分钟</span>
              </div>
            </div>

            <!-- 套餐内容 -->
            <div class="p-6">
              <!-- 服务特色 -->
              <div class="space-y-3 mb-6">
                <div v-for="feature in getPackageFeatures(packageItem.name)" :key="feature" class="flex items-center">
                  <el-icon size="16" class="text-green-600 mr-2">
                    <Check />
                  </el-icon>
                  <span class="text-gray-700">{{ feature }}</span>
                </div>
              </div>

              <!-- 操作按钮 -->
              <el-button
                type="primary"
                class="w-full"
                size="large"
                @click="selectPackage(packageItem)"
              >
                选择此套餐
              </el-button>
            </div>
          </div>
        </div>

        <!-- 空状态 -->
        <div v-else class="text-center py-12">
          <el-icon size="64" class="text-gray-400 mb-4">
            <InfoFilled />
          </el-icon>
          <h3 class="text-xl font-semibold text-gray-900 mb-2">暂无可用的套餐</h3>
          <p class="text-gray-600">请稍后刷新页面或联系管理员</p>
        </div>
      </div>
    </div>

    <!-- 预约确认弹窗 -->
    <el-dialog
      v-model="showAppointmentDialog"
      title="确认预约信息"
      width="500px"
      :close-on-click-modal="false"
    >
      <div v-if="selectedPackage" class="space-y-4">
        <!-- 套餐信息 -->
        <div class="bg-blue-50 p-4 rounded-lg">
          <h4 class="font-semibold text-gray-900 mb-2">套餐信息</h4>
          <p class="text-sm text-gray-600">
            <strong>{{ selectedPackage.name }}</strong> -
            ¥{{ selectedPackage.price }} -
            {{ selectedPackage.duration }}分钟
          </p>
        </div>

        <!-- 确认提示 -->
        <div class="text-center py-4">
          <p class="text-gray-700 mb-4">确认选择此套餐进行预约吗？</p>
          <div class="flex justify-center space-x-4">
            <el-button @click="showAppointmentDialog = false" size="large">
              取消
            </el-button>
            <el-button
              type="primary"
              @click="confirmAppointment"
              size="large"
              :loading="bookingLoading"
            >
              确认预约
            </el-button>
          </div>
        </div>
      </div>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'
import { Check, Loading, InfoFilled, Service } from '@element-plus/icons-vue'
import { packageAPI } from '@/api'

const router = useRouter()

// 响应式数据
const packages = ref([])
const loading = ref(true)
const selectedPackage = ref(null)
const showAppointmentDialog = ref(false)
const bookingLoading = ref(false)

// 获取套餐特色
const getPackageFeatures = (packageName) => {
  const features = {
    '基础套餐': ['车身泡沫清洗', '轮胎清洁', '玻璃清洁'],
    '精致套餐': ['车身泡沫清洗', '轮胎清洁', '玻璃清洁', '内饰除尘', '仪表台护理'],
    '豪华套餐': ['车身泡沫清洗', '轮胎清洁', '玻璃清洁', '内饰深度清洁', '真皮座椅护理', '漆面镀膜'],
    '定制套餐': ['专业洗车服务', '内饰深度清洁', '漆面镀膜', '发动机舱清洁', '底盘冲洗'],
    '全家桶套餐': ['全方位专业清洗', '内饰豪华护理', '漆面高级镀膜', '发动机舱深度清洁', '底盘专业冲洗', '空气净化']
  }
  return features[packageName] || ['专业洗车服务']
}

// 选择套餐
const selectPackage = (packageItem) => {
  selectedPackage.value = packageItem
  showAppointmentDialog.value = true
}

// 确认预约
const confirmAppointment = () => {
  bookingLoading.value = true

  // 跳转到预约页面，传递选中的套餐信息
  router.push({
    name: 'appointment',
    query: {
      package: JSON.stringify(selectedPackage.value)
    }
  })

  showAppointmentDialog.value = false
  bookingLoading.value = false
}

// 加载套餐数据
const loadPackages = async () => {
  try {
    loading.value = true
    const response = await packageAPI.getPackages()

    if (response.data.success) {
      packages.value = response.data.data
    } else {
      ElMessage.error(response.data.message || '获取套餐信息失败')
    }
  } catch (error) {
    console.error('获取套餐信息失败:', error)
    ElMessage.error('获取套餐信息失败，请稍后重试')
  } finally {
    loading.value = false
  }
}

// 组件挂载时加载数据
onMounted(() => {
  loadPackages()
})
</script>

<style scoped>
/* 自定义样式 */
.el-dialog {
  --el-dialog-padding-primary: 24px;
}
</style>
