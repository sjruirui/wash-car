<template>
  <div class="min-h-screen w-full">
    <!-- 主要内容区域 -->
    <div class="flex-1 py-8 px-4 sm:px-6 lg:px-8">
      <div class="max-w-6xl mx-auto">
        <!-- 页面标题 -->
        <div class="text-center mb-8">
          <h1 class="text-3xl font-bold text-gray-900 mb-4">个人中心</h1>
          <p class="text-lg text-gray-600">查看订单记录，管理个人信息</p>
        </div>

        <!-- 用户信息卡片 -->
        <div class="bg-white rounded-2xl shadow-lg p-6 mb-8">
          <div class="flex justify-between items-center mb-6">
            <h2 class="text-xl font-semibold text-gray-900 flex items-center">
              <el-icon class="mr-2"><User /></el-icon>
              个人信息
            </h2>
            <div class="space-x-3">
              <el-button
                v-if="!isEditing"
                type="primary"
                @click="startEdit"
                size="small"
              >
                编辑信息
              </el-button>
              <el-button
                v-if="!isEditing"
                type="warning"
                @click="showPasswordDialog = true"
                size="small"
              >
                修改密码
              </el-button>
            </div>
          </div>

          <!-- 查看模式 -->
          <div v-if="!isEditing" class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
            <div>
              <label class="block text-sm font-medium text-gray-700 mb-1">用户名</label>
              <p class="text-gray-900">{{ userInfo.username }}</p>
            </div>
            <div>
              <label class="block text-sm font-medium text-gray-700 mb-1">性别</label>
              <p class="text-gray-900">{{ userInfo.gender || '未设置' }}</p>
            </div>
            <div>
              <label class="block text-sm font-medium text-gray-700 mb-1">手机号</label>
              <p class="text-gray-900">{{ userInfo.phone || '未设置' }}</p>
            </div>
            <div>
              <label class="block text-sm font-medium text-gray-700 mb-1">邮箱</label>
              <p class="text-gray-900">{{ userInfo.email || '未设置' }}</p>
            </div>
          </div>

          <!-- 编辑模式 -->
          <div v-else>
            <el-form
              ref="profileFormRef"
              :model="editForm"
              :rules="profileRules"
              label-width="120px"
              class="space-y-4"
            >
              <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
                <el-form-item label="用户名" prop="username">
                  <el-input
                    v-model="editForm.username"
                    placeholder="请输入用户名"
                    size="large"
                  />
                </el-form-item>

                <el-form-item label="性别">
                  <el-radio-group v-model="editForm.gender" size="large">
                    <el-radio label="男">男</el-radio>
                    <el-radio label="女">女</el-radio>
                    <el-radio label="保密">保密</el-radio>
                  </el-radio-group>
                </el-form-item>

                <el-form-item label="手机号" prop="phone">
                  <el-input
                    v-model="editForm.phone"
                    placeholder="请输入11位手机号"
                    size="large"
                  />
                  <div class="text-xs text-gray-500 mt-1">
                    手机号格式：11位数字，以1开头
                  </div>
                </el-form-item>

                <el-form-item label="邮箱" prop="email">
                  <el-input
                    v-model="editForm.email"
                    type="email"
                    placeholder="请输入邮箱地址"
                    size="large"
                  />
                  <div class="text-xs text-gray-500 mt-1">
                    请填写正确的邮箱格式
                  </div>
                </el-form-item>
              </div>

              <div class="flex justify-end space-x-3 pt-4">
                <el-button @click="cancelEdit" size="large">
                  取消
                </el-button>
                <el-button
                  type="primary"
                  @click="saveProfile"
                  :loading="saving"
                  size="large"
                >
                  保存修改
                </el-button>
              </div>
            </el-form>
          </div>
        </div>

        <!-- 订单列表 -->
        <div class="bg-white rounded-2xl shadow-lg p-6">
          <div class="flex justify-between items-center mb-6">
            <h2 class="text-xl font-semibold text-gray-900 flex items-center">
              <el-icon class="mr-2"><DocumentCopy /></el-icon>
              我的订单
            </h2>
            <el-button type="primary" @click="$router.push('/appointment')" size="small">
              新建预约
            </el-button>
          </div>

          <!-- 加载状态 -->
          <div v-if="loading" class="text-center py-8">
            <el-icon size="32" class="is-loading text-blue-600">
              <Loading />
            </el-icon>
            <p class="mt-4 text-gray-600">加载订单中...</p>
          </div>

          <!-- 订单列表 -->
          <div v-else-if="orders.length > 0" class="space-y-4">
            <div
              v-for="order in orders"
              :key="order.id"
              class="border border-gray-200 rounded-lg p-4 hover:shadow-md transition-shadow"
            >
              <div class="flex justify-between items-start mb-3">
                <div>
                  <h3 class="font-semibold text-gray-900">{{ order.package_name }}</h3>
                  <p class="text-sm text-gray-600">订单号：{{ order.id }}</p>
                </div>
                <el-tag
                  :type="order.status === '已预约' ? 'warning' : 'success'"
                  size="small"
                >
                  {{ order.status }}
                </el-tag>
              </div>

              <div class="grid grid-cols-1 md:grid-cols-3 gap-4 text-sm mb-4">
                <div>
                  <span class="text-gray-600">预约时间：</span>
                  <span class="font-medium">{{ formatDateTime(order.appoint_time) }}</span>
                </div>
                <div>
                  <span class="text-gray-600">服务地点：</span>
                  <span class="font-medium">{{ order.location }}</span>
                </div>
                <div>
                  <span class="text-gray-600">订单金额：</span>
                  <span class="font-medium text-blue-600">¥{{ order.price }}</span>
                </div>
              </div>

              <div class="flex justify-between items-center">
                <div class="text-sm text-gray-500">
                  创建时间：{{ formatDateTime(order.create_time) }}
                </div>
                <div class="space-x-2">
                  <el-button
                    v-if="order.status === '已预约'"
                    type="success"
                    size="small"
                    @click="completeOrder(order)"
                  >
                    确认完成
                  </el-button>
                  <el-button
                    type="danger"
                    size="small"
                    @click="deleteOrderConfirm(order)"
                  >
                    删除订单
                  </el-button>
                </div>
              </div>
            </div>
          </div>

          <!-- 空状态 -->
          <div v-else class="text-center py-12">
            <el-icon size="64" class="text-gray-400 mb-4">
              <DocumentCopy />
            </el-icon>
            <h3 class="text-xl font-semibold text-gray-900 mb-2">暂无订单</h3>
            <p class="text-gray-600 mb-4">您还没有任何订单记录</p>
            <el-button type="primary" @click="$router.push('/packages')">
              立即预约
            </el-button>
          </div>
        </div>
      </div>
    </div>

    <!-- 删除确认对话框 -->
    <el-dialog
      v-model="deleteDialogVisible"
      title="确认删除订单"
      width="450px"
    >
      <div v-if="orderToDelete" class="space-y-3">
        <p class="text-gray-700">确定要删除以下订单吗？</p>
        <div class="bg-red-50 p-3 rounded-lg border border-red-200">
          <div class="text-sm">
            <div><strong>套餐：</strong>{{ orderToDelete.package_name }}</div>
            <div><strong>预约时间：</strong>{{ formatDateTime(orderToDelete.appoint_time) }}</div>
            <div><strong>服务地点：</strong>{{ orderToDelete.location }}</div>
            <div><strong>订单状态：</strong>{{ orderToDelete.status }}</div>
          </div>
        </div>
        <p class="text-red-600 text-sm font-medium">⚠️ 删除后无法恢复，请谨慎操作！</p>
      </div>
      <template #footer>
        <span class="dialog-footer">
          <el-button @click="deleteDialogVisible = false">取消</el-button>
          <el-button type="danger" @click="confirmDeleteOrder" :loading="deleting">
            确认删除
          </el-button>
        </span>
      </template>
    </el-dialog>

    <!-- 密码修改对话框 -->
    <el-dialog
      v-model="showPasswordDialog"
      title="修改密码"
      width="500px"
      :close-on-click-modal="false"
    >
      <div class="space-y-4">
        <div>
          <label class="block text-sm font-medium text-gray-700 mb-1">当前密码</label>
          <el-input
            v-model="passwordForm.oldPassword"
            type="password"
            placeholder="请输入当前密码"
            size="large"
            show-password
          />
        </div>

        <div>
          <label class="block text-sm font-medium text-gray-700 mb-1">新密码</label>
          <el-input
            v-model="passwordForm.newPassword"
            type="password"
            placeholder="请输入新密码（至少6位）"
            size="large"
            show-password
          />
        </div>

        <div>
          <label class="block text-sm font-medium text-gray-700 mb-1">确认新密码</label>
          <el-input
            v-model="passwordForm.confirmPassword"
            type="password"
            placeholder="请再次输入新密码"
            size="large"
            show-password
          />
        </div>
      </div>

      <template #footer>
        <span class="dialog-footer">
          <el-button @click="showPasswordDialog = false" size="large">
            取消
          </el-button>
          <el-button
            type="primary"
            @click="changePassword"
            size="large"
            :loading="saving"
          >
            修改密码
          </el-button>
        </span>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, onMounted, computed, reactive } from 'vue'
import { useAuthStore } from '@/stores/auth'
import { ElMessage, ElMessageBox } from 'element-plus'
import { User, DocumentCopy, Loading, Edit, Lock } from '@element-plus/icons-vue'
import { orderAPI, userAPI } from '@/api'

const authStore = useAuthStore()

// 响应式数据
const orders = ref([])
const loading = ref(true)
const deleteDialogVisible = ref(false)
const deleting = ref(false)
const orderToDelete = ref(null)
const isEditing = ref(false)
const saving = ref(false)
const showPasswordDialog = ref(false)
const profileFormRef = ref()

// 编辑表单数据
const editForm = reactive({
  username: '',
  gender: '保密',
  phone: '',
  email: ''
})

// 密码修改表单
const passwordForm = reactive({
  oldPassword: '',
  newPassword: '',
  confirmPassword: ''
})

// 计算属性
const userInfo = computed(() => authStore.user || {})

// 表单验证规则
const profileRules = {
  username: [
    { required: true, message: '请输入用户名', trigger: 'blur' },
    { min: 2, max: 50, message: '用户名长度应在2-50个字符之间', trigger: 'blur' }
  ],
  phone: [
    { required: true, message: '请输入手机号', trigger: 'blur' },
    {
      pattern: /^1[3-9]\d{9}$/,
      message: '请输入正确的11位手机号',
      trigger: 'blur'
    }
  ],
  email: [
    { required: true, message: '请输入邮箱地址', trigger: 'blur' },
    {
      type: 'email',
      message: '请输入正确的邮箱格式',
      trigger: 'blur'
    }
  ]
}

// 密码表单验证规则
const passwordRules = {
  oldPassword: [
    { required: true, message: '请输入当前密码', trigger: 'blur' }
  ],
  newPassword: [
    { required: true, message: '请输入新密码', trigger: 'blur' },
    { min: 6, message: '密码长度不能少于6位', trigger: 'blur' }
  ],
  confirmPassword: [
    { required: true, message: '请再次输入新密码', trigger: 'blur' },
    {
      validator: (rule, value, callback) => {
        if (value !== passwordForm.newPassword) {
          callback(new Error('两次输入的密码不一致'))
        } else {
          callback()
        }
      },
      trigger: 'blur'
    }
  ]
}

// 格式化日期时间
const formatDateTime = (dateTimeStr) => {
  if (!dateTimeStr) return '未知'
  const date = new Date(dateTimeStr)
  return date.toLocaleString('zh-CN', {
    year: 'numeric',
    month: '2-digit',
    day: '2-digit',
    hour: '2-digit',
    minute: '2-digit'
  })
}

// 确认完成订单
const completeOrder = async (order) => {
  try {
    await ElMessageBox.confirm(
      `确定要将订单 "${order.package_name}" 标记为已完成吗？`,
      '确认完成',
      {
        confirmButtonText: '确定',
        cancelButtonText: '取消',
        type: 'success',
      }
    )

    const response = await orderAPI.updateOrderStatus(order.id, '已完成')
    if (response.data.success) {
      ElMessage.success('订单状态已更新为"已完成"')
      loadOrders() // 重新加载订单列表
    } else {
      ElMessage.error(response.data.message || '更新失败')
    }
  } catch (error) {
    if (error === 'cancel') {
      // 用户取消操作
      return
    }
    console.error('更新订单状态失败:', error)
    ElMessage.error('更新失败，请稍后重试')
  }
}

// 删除订单确认
const deleteOrderConfirm = (order) => {
  orderToDelete.value = order
  deleteDialogVisible.value = true
}

// 确认删除订单
const confirmDeleteOrder = async () => {
  if (!orderToDelete.value) return

  try {
    deleting.value = true
    const response = await orderAPI.deleteOrder(orderToDelete.value.id)

    if (response.data.success) {
      ElMessage.success(`订单 "${orderToDelete.value.package_name}" 已成功删除`)
      deleteDialogVisible.value = false
      loadOrders() // 重新加载订单列表
    } else {
      ElMessage.error(response.data.message || '删除失败')
    }
  } catch (error) {
    console.error('删除订单失败:', error)
    ElMessage.error('删除失败，请稍后重试')
  } finally {
    deleting.value = false
    orderToDelete.value = null
  }
}

// 加载订单数据
const loadOrders = async () => {
  try {
    loading.value = true
    const response = await orderAPI.getOrders()

    if (response.data.success) {
      orders.value = response.data.data
    } else {
      ElMessage.error(response.data.message || '获取订单失败')
    }
  } catch (error) {
    console.error('获取订单失败:', error)
    ElMessage.error('获取订单失败，请稍后重试')
  } finally {
    loading.value = false
  }
}

// 开始编辑
const startEdit = () => {
  isEditing.value = true
  // 复制当前用户信息到编辑表单
  Object.assign(editForm, {
    username: userInfo.value.username || '',
    gender: userInfo.value.gender || '保密',
    phone: userInfo.value.phone || '',
    email: userInfo.value.email || ''
  })
}

// 取消编辑
const cancelEdit = () => {
  isEditing.value = false
  // 重置表单
  Object.assign(editForm, {
    username: '',
    gender: '保密',
    phone: '',
    email: ''
  })
}

// 保存用户信息
const saveProfile = async () => {
  if (!profileFormRef.value) return

  await profileFormRef.value.validate(async (valid) => {
    if (!valid) {
      ElMessage.error('请检查表单填写是否正确')
      return
    }

    try {
      saving.value = true

      const updateData = {
        username: editForm.username,
        gender: editForm.gender,
        phone: editForm.phone,
        email: editForm.email
      }

      const result = await authStore.updateProfile(updateData)

      if (result.success) {
        isEditing.value = false
        ElMessage.success({
          message: '个人信息更新成功！',
          type: 'success',
          duration: 3000
        })
      } else {
        ElMessage.error({
          message: result.message || '更新失败',
          type: 'error',
          duration: 5000
        })
      }
    } catch (error) {
      console.error('更新用户信息失败:', error)
      ElMessage.error('更新失败，请稍后重试')
    } finally {
      saving.value = false
    }
  })
}

// 修改密码
const changePassword = async () => {
  // 验证密码表单
  if (!passwordForm.oldPassword || !passwordForm.newPassword || !passwordForm.confirmPassword) {
    ElMessage.error('请填写完整的密码信息')
    return
  }

  if (passwordForm.newPassword.length < 6) {
    ElMessage.error('新密码长度不能少于6位')
    return
  }

  if (passwordForm.newPassword !== passwordForm.confirmPassword) {
    ElMessage.error('两次输入的密码不一致')
    return
  }

  try {
    const result = await userAPI.changePassword({
      old_password: passwordForm.oldPassword,
      new_password: passwordForm.newPassword
    })

    if (result.data.success) {
      ElMessage.success({
        message: '密码修改成功！请妥善保管新密码。',
        type: 'success',
        duration: 5000
      })
      showPasswordDialog.value = false
      // 清空密码表单
      Object.assign(passwordForm, {
        oldPassword: '',
        newPassword: '',
        confirmPassword: ''
      })
    } else {
      ElMessage.error({
        message: result.data.message || '密码修改失败',
        type: 'error',
        duration: 5000
      })
    }
  } catch (error) {
    console.error('修改密码失败:', error)
    const message = error.response?.data?.message || '密码修改失败，请稍后重试'
    ElMessage.error(message)
  }
}

// 组件挂载时加载数据
onMounted(() => {
  loadOrders()
})
</script>

<style scoped>
.dialog-footer {
  text-align: right;
}
</style>
