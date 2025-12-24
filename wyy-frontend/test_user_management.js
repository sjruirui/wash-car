// 测试用户信息管理功能
const axios = require('axios');

// 模拟登录获取token (需要先运行登录测试)
let authToken = null;

async function loginTestUser() {
  try {
    console.log('🔐 正在登录测试用户...');
    const response = await axios.post('http://127.0.0.1:5000/api/login', {
      username: 'testuser',
      password: '123456'
    });

    if (response.data.success) {
      authToken = response.data.data.token;
      console.log('✅ 登录成功，获取到token');
      return true;
    } else {
      console.log('❌ 登录失败:', response.data.message);
      return false;
    }
  } catch (error) {
    console.log('❌ 登录请求失败:', error.message);
    return false;
  }
}

async function testUserProfileAPI() {
  if (!authToken) {
    console.log('❌ 没有有效的token，请先登录');
    return;
  }

  const headers = {
    'Authorization': `Bearer ${authToken}`,
    'Content-Type': 'application/json'
  };

  console.log('\n📋 测试用户信息管理功能...');

  try {
    // 1. 获取用户信息
    console.log('1️⃣ 获取用户信息...');
    const profileResponse = await axios.get('http://127.0.0.1:5000/api/user/profile', { headers });
    console.log('   用户信息:', profileResponse.data.data);

    // 2. 更新用户信息
    console.log('2️⃣ 更新用户信息...');
    const updateData = {
      username: 'testuser_updated',
      gender: '男',
      phone: '13800138000',
      email: 'test@example.com'
    };
    const updateResponse = await axios.put('http://127.0.0.1:5000/api/user/profile', updateData, { headers });
    console.log('   更新结果:', updateResponse.data.message);

    // 3. 验证更新后的信息
    console.log('3️⃣ 验证更新后的信息...');
    const verifyResponse = await axios.get('http://127.0.0.1:5000/api/user/profile', { headers });
    console.log('   更新后的用户信息:', verifyResponse.data.data);

    console.log('✅ 用户信息管理功能测试完成');

  } catch (error) {
    console.error('❌ 用户信息管理测试失败:', error.message);
    if (error.response) {
      console.error('响应状态:', error.response.status);
      console.error('错误详情:', error.response.data);
    }
  }
}

async function testPasswordChangeAPI() {
  if (!authToken) {
    console.log('❌ 没有有效的token，请先登录');
    return;
  }

  const headers = {
    'Authorization': `Bearer ${authToken}`,
    'Content-Type': 'application/json'
  };

  console.log('\n🔑 测试密码修改功能...');

  try {
    // 修改密码
    const passwordData = {
      old_password: '123456',
      new_password: '654321'
    };

    const response = await axios.put('http://127.0.0.1:5000/api/user/change-password', passwordData, { headers });
    console.log('密码修改结果:', response.data.message);

    // 尝试用新密码登录验证
    console.log('验证新密码登录...');
    const loginResponse = await axios.post('http://127.0.0.1:5000/api/login', {
      username: 'testuser_updated',
      password: '654321'
    });

    if (loginResponse.data.success) {
      console.log('✅ 新密码登录成功');
      authToken = loginResponse.data.data.token; // 更新token
    } else {
      console.log('❌ 新密码登录失败');
    }

  } catch (error) {
    console.error('❌ 密码修改测试失败:', error.message);
    if (error.response) {
      console.error('响应状态:', error.response.status);
      console.error('错误详情:', error.response.data);
    }
  }
}

async function testOrderManagementAPI() {
  if (!authToken) {
    console.log('❌ 没有有效的token，请先登录');
    return;
  }

  const headers = {
    'Authorization': `Bearer ${authToken}`,
    'Content-Type': 'application/json'
  };

  console.log('\n📦 测试订单管理功能...');

  try {
    // 1. 获取订单列表
    console.log('1️⃣ 获取订单列表...');
    const ordersResponse = await axios.get('http://127.0.0.1:5000/api/orders', { headers });
    const orders = ordersResponse.data.data;
    console.log(`   共有 ${orders.length} 个订单`);

    if (orders.length > 0) {
      const firstOrder = orders[0];
      console.log('   第一个订单:', {
        id: firstOrder.id,
        package_name: firstOrder.package_name,
        status: firstOrder.status
      });

      // 2. 更新订单状态 (如果状态是已预约)
      if (firstOrder.status === '已预约') {
        console.log('2️⃣ 更新订单状态为已完成...');
        const statusResponse = await axios.put(
          `http://127.0.0.1:5000/api/orders/${firstOrder.id}/status`,
          { status: '已完成' },
          { headers }
        );
        console.log('   状态更新结果:', statusResponse.data.message);

        // 重新获取订单验证
        const verifyResponse = await axios.get('http://127.0.0.1:5000/api/orders', { headers });
        const updatedOrder = verifyResponse.data.data.find(o => o.id === firstOrder.id);
        console.log('   验证更新后的状态:', updatedOrder.status);
      } else {
        console.log('   订单状态已经是已完成，跳过状态更新测试');
      }
    } else {
      console.log('   没有订单数据，跳过订单管理测试');
    }

    console.log('✅ 订单管理功能测试完成');

  } catch (error) {
    console.error('❌ 订单管理测试失败:', error.message);
    if (error.response) {
      console.error('响应状态:', error.response.status);
      console.error('错误详情:', error.response.data);
    }
  }
}

// 主测试流程
async function runAllTests() {
  console.log('🚀 开始用户信息管理功能全面测试');
  console.log('='.repeat(60));

  // 1. 登录获取token
  const loginSuccess = await loginTestUser();
  if (!loginSuccess) {
    console.log('❌ 无法获取token，测试终止');
    return;
  }

  // 2. 测试用户信息管理
  await testUserProfileAPI();

  // 3. 测试密码修改
  await testPasswordChangeAPI();

  // 4. 测试订单管理
  await testOrderManagementAPI();

  console.log('\n🎉 所有测试完成！');
}

// 运行测试
runAllTests().catch(console.error);

