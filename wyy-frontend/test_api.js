// 测试API连接
const axios = require('axios');

async function testPackagesAPI() {
  try {
    console.log('🔍 测试套餐API连接...');
    console.log('目标地址: http://127.0.0.1:5000/api/packages');
    console.log('-'.repeat(50));

    const response = await axios.get('http://127.0.0.1:5000/api/packages');

    console.log('✅ API响应状态:', response.status);
    console.log('📦 响应数据:');
    console.log(JSON.stringify(response.data, null, 2));

    if (response.data.success && response.data.data.length > 0) {
      console.log(`🎉 成功获取 ${response.data.data.length} 个套餐！`);
      console.log('\n📋 套餐列表:');
      response.data.data.forEach(pkg => {
        console.log(`   ${pkg.id}. ${pkg.name} - ¥${pkg.price} (${pkg.duration}分钟)`);
      });
    } else {
      console.log('⚠️  API返回成功但没有套餐数据');
    }
  } catch (error) {
    console.error('❌ API调用失败:', error.message);
    if (error.code === 'ECONNREFUSED') {
      console.error('💡 提示: 请确保后端服务器正在运行在 http://127.0.0.1:5000');
    }
    if (error.response) {
      console.error('📊 响应状态:', error.response.status);
      console.error('📦 响应数据:', error.response.data);
    }
  }
}

testPackagesAPI();
