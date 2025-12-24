<template>
  <div class="min-h-screen w-full">
    <!-- 主要内容区域 -->
    <div class="flex-1 py-8 px-4 sm:px-6 lg:px-8">
      <div class="max-w-4xl mx-auto">
        <!-- 页面标题 -->
        <div class="text-center mb-8">
          <h1 class="text-3xl font-bold text-gray-900 mb-4">预约洗车服务</h1>
          <p class="text-lg text-gray-600">填写预约信息，享受专业洗车服务</p>
        </div>

        <!-- 预约表单 -->
        <div class="bg-white rounded-2xl shadow-lg p-8">
          <el-form
            ref="appointmentFormRef"
            :model="form"
            :rules="rules"
            label-width="120px"
            class="space-y-6"
          >
            <!-- 第一步：选择套餐 -->
            <div class="border-b pb-6 mb-6">
              <h2 class="text-xl font-semibold text-gray-900 mb-4 flex items-center">
                <el-icon class="mr-2"><Service /></el-icon>
                选择洗车套餐
              </h2>

              <div v-if="selectedPackage" class="bg-blue-50 p-4 rounded-lg mb-4">
                <div class="flex items-center justify-between">
                  <div>
                    <h3 class="font-semibold text-gray-900">{{ selectedPackage.name }}</h3>
                    <p class="text-sm text-gray-600">{{ selectedPackage.duration }}分钟 · ¥{{ selectedPackage.price }}</p>
                  </div>
                  <el-button type="primary" @click="changePackage" size="small">
                    更换套餐
                  </el-button>
                </div>
              </div>

              <!-- 套餐选择 -->
              <div v-else class="grid grid-cols-1 md:grid-cols-3 gap-4">
                <div
                  v-for="packageItem in packages"
                  :key="packageItem.id"
                  @click="selectAppointmentPackage(packageItem)"
                  class="border-2 border-gray-200 rounded-lg p-4 cursor-pointer hover:border-blue-500 hover:bg-blue-50 transition-all"
                  :class="{ 'border-blue-500 bg-blue-50': form.package_name === packageItem.name }"
                >
                  <h4 class="font-semibold text-gray-900 mb-1">{{ packageItem.name }}</h4>
                  <p class="text-sm text-gray-600 mb-2">{{ packageItem.duration }}分钟</p>
                  <p class="text-lg font-bold text-blue-600">¥{{ packageItem.price }}</p>
                </div>
              </div>
            </div>

            <!-- 第二步：选择时间 -->
            <div class="border-b pb-6 mb-6">
              <h2 class="text-xl font-semibold text-gray-900 mb-4 flex items-center">
                <el-icon class="mr-2"><Clock /></el-icon>
                选择服务时间
              </h2>

              <el-form-item label="预约时间" prop="appoint_time">
                <el-date-picker
                  v-model="form.appoint_time"
                  type="datetime"
                  placeholder="请选择预约时间"
                  format="YYYY-MM-DD HH:mm"
                  value-format="YYYY-MM-DD HH:mm"
                  :disabled-date="disabledDate"
                  :picker-options="pickerOptions"
                  class="w-full"
                  size="large"
                />
                <div class="text-sm text-gray-500 mt-1">
                  服务时间：每天 8:00-18:00，可预约未来7天内的时段
                </div>
              </el-form-item>
            </div>

            <!-- 第三步：选择地点 -->
            <div class="border-b pb-6 mb-6">
              <h2 class="text-xl font-semibold text-gray-900 mb-4 flex items-center">
                <el-icon class="mr-2"><Location /></el-icon>
                选择服务地点
              </h2>

              <el-form-item label="服务地址" prop="location">
                <el-cascader
                  v-model="form.location"
                  :options="guangzhouLocationData"
                  placeholder="请选择服务地点"
                  class="w-full"
                  size="large"
                  filterable
                  :props="{ checkStrictly: true }"
                />
                <div class="text-sm text-gray-500 mt-1">
                  目前仅支持广州市区服务，其他地区请致电咨询
                </div>
              </el-form-item>
            </div>

            <!-- 预约信息确认 -->
            <div class="bg-gray-50 p-6 rounded-lg">
              <h3 class="text-lg font-semibold text-gray-900 mb-4">预约信息确认</h3>
              <div class="grid grid-cols-1 md:grid-cols-2 gap-4 text-sm">
                <div>
                  <span class="text-gray-600">套餐：</span>
                  <span class="font-medium">{{ form.package_name || '未选择' }}</span>
                </div>
                <div>
                  <span class="text-gray-600">价格：</span>
                  <span class="font-medium text-blue-600">
                    {{ selectedPackage ? `¥${selectedPackage.price}` : '未选择' }}
                  </span>
                </div>
                <div>
                  <span class="text-gray-600">预约时间：</span>
                  <span class="font-medium">{{ form.appoint_time || '未选择' }}</span>
                </div>
                <div>
                  <span class="text-gray-600">服务地点：</span>
                  <span class="font-medium">{{ formatLocationDisplay(form.location) }}</span>
                </div>
              </div>
            </div>

            <!-- 操作按钮 -->
            <div class="flex justify-end space-x-4 pt-6">
              <el-button @click="goBack" size="large">
                返回
              </el-button>
              <el-button
                type="primary"
                @click="submitAppointment"
                size="large"
                :loading="submitting"
                :disabled="!canSubmit"
              >
                确认预约
              </el-button>
            </div>
          </el-form>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, reactive, computed, onMounted } from 'vue'
import { useRouter, useRoute } from 'vue-router'
import { ElMessage, ElMessageBox } from 'element-plus'
import { Service, Clock, Location } from '@element-plus/icons-vue'
import { packageAPI, orderAPI } from '@/api'
import { guangzhouLocationData, formatLocationString } from '@/utils/locationData'

const router = useRouter()
const route = useRoute()

// 响应式数据
const appointmentFormRef = ref()
const packages = ref([])
const selectedPackage = ref(null)
const submitting = ref(false)

// 表单数据
const form = reactive({
  package_name: '',
  price: 0,
  appoint_time: '',
  location: []
})

// 表单验证规则
const rules = {
  package_name: [
    { required: true, message: '请选择洗车套餐', trigger: 'change' }
  ],
  appoint_time: [
    { required: true, message: '请选择预约时间', trigger: 'change' }
  ],
  location: [
    { required: true, type: 'array', min: 3, message: '请选择完整的服务地点', trigger: 'change' }
  ]
}

// 日期选择器选项
const pickerOptions = {
  disabledDate(time) {
    // 不能选择过去的日期
    const now = new Date()
    now.setHours(0, 0, 0, 0)
    return time.getTime() < now.getTime()
  },
  selectableRange: '08:00:00 - 18:00:00'
}

// 计算属性
const canSubmit = computed(() => {
  return form.package_name &&
         form.appoint_time &&
         form.location.length === 3 &&
         selectedPackage.value
})

// 禁用过去的日期
const disabledDate = (time) => {
  const now = new Date()
  now.setHours(0, 0, 0, 0)
  return time.getTime() < now.getTime()
}

// 格式化地点显示
const formatLocationDisplay = (locationArray) => {
  if (!Array.isArray(locationArray) || locationArray.length < 3) {
    return '未选择'
  }
  return formatLocationString(locationArray)
}

// 从URL参数中获取预选套餐
const loadPreselectedPackage = () => {
  const packageParam = route.query.package
  if (packageParam) {
    try {
      const packageData = JSON.parse(packageParam)
      selectAppointmentPackage(packageData)
    } catch (error) {
      console.error('解析预选套餐失败:', error)
    }
  }
}

// 选择套餐
const selectAppointmentPackage = (packageItem) => {
  selectedPackage.value = packageItem
  form.package_name = packageItem.name
  form.price = packageItem.price
}

// 更换套餐
const changePackage = () => {
  selectedPackage.value = null
  form.package_name = ''
  form.price = 0
}

// 提交预约
const submitAppointment = async () => {
  if (!appointmentFormRef.value) return

  await appointmentFormRef.value.validate(async (valid) => {
    if (!valid) {
      ElMessage.error('请检查表单填写是否正确')
      return
    }

    try {
      submitting.value = true

      // 准备提交数据
      const submitData = {
        package_name: form.package_name,
        price: form.price,
        appoint_time: form.appoint_time + ':00', // 添加秒数
        location: formatLocationString(form.location)
      }

      const response = await orderAPI.createOrder(submitData)

      if (response.data.success) {
        ElMessageBox.alert(
          '预约成功！我们会在预约时间前联系您确认服务详情。',
          '预约成功',
          {
            confirmButtonText: '查看订单',
            callback: () => {
              router.push('/profile')
            }
          }
        )
      } else {
        ElMessage.error(response.data.message || '预约失败')
      }
    } catch (error) {
      console.error('预约失败:', error)
      const message = error.response?.data?.message || '预约失败，请稍后重试'
      ElMessage.error(message)
    } finally {
      submitting.value = false
    }
  })
}

// 返回上一页
const goBack = () => {
  if (window.history.length > 1) {
    router.go(-1)
  } else {
    router.push('/packages')
  }
}

// 加载套餐数据
const loadPackages = async () => {
  try {
    const response = await packageAPI.getPackages()
    if (response.data.success) {
      packages.value = response.data.data
    }
  } catch (error) {
    console.error('加载套餐数据失败:', error)
    ElMessage.error('加载套餐数据失败')
  }
}

// 组件挂载
onMounted(() => {
  loadPackages()
  loadPreselectedPackage()
})
</script>

<style scoped>
.el-form-item {
  margin-bottom: 0;
}

.el-form-item__label {
  font-weight: 600;
}
</style>
