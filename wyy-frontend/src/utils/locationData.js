// 广州地区数据
export const guangzhouDistricts = [
  {
    value: '天河区',
    label: '天河区',
    children: [
      { value: '天河路', label: '天河路' },
      { value: '黄埔大道', label: '黄埔大道' },
      { value: '体育中心', label: '体育中心' },
      { value: '珠江新城', label: '珠江新城' },
      { value: '天河公园', label: '天河公园' },
      { value: '华穗路', label: '华穗路' }
    ]
  },
  {
    value: '越秀区',
    label: '越秀区',
    children: [
      { value: '北京路', label: '北京路' },
      { value: '解放路', label: '解放路' },
      { value: '人民公园', label: '人民公园' },
      { value: '越秀公园', label: '越秀公园' },
      { value: '中山纪念堂', label: '中山纪念堂' },
      { value: '惠福路', label: '惠福路' }
    ]
  },
  {
    value: '海珠区',
    label: '海珠区',
    children: [
      { value: '江南大道', label: '江南大道' },
      { value: '赤岗路', label: '赤岗路' },
      { value: '滨江路', label: '滨江路' },
      { value: '海珠广场', label: '海珠广场' },
      { value: '琶洲', label: '琶洲' },
      { value: '新港路', label: '新港路' }
    ]
  },
  {
    value: '荔湾区',
    label: '荔湾区',
    children: [
      { value: '上下九步行街', label: '上下九步行街' },
      { value: '荔枝湾', label: '荔枝湾' },
      { value: '恩宁路', label: '恩宁路' },
      { value: '西堤二马路', label: '西堤二马路' },
      { value: '花地湾', label: '花地湾' },
      { value: '多宝路', label: '多宝路' }
    ]
  },
  {
    value: '白云区',
    label: '白云区',
    children: [
      { value: '白云大道', label: '白云大道' },
      { value: '机场路', label: '机场路' },
      { value: '三元里', label: '三元里' },
      { value: '人和镇', label: '人和镇' },
      { value: '广州大道', label: '广州大道' },
      { value: '云城西路', label: '云城西路' }
    ]
  },
  {
    value: '黄埔区',
    label: '黄埔区',
    children: [
      { value: '黄埔大道', label: '黄埔大道' },
      { value: '科学城', label: '科学城' },
      { value: '开发区', label: '开发区' },
      { value: '长岭居', label: '长岭居' },
      { value: '鱼珠', label: '鱼珠' },
      { value: '庙头', label: '庙头' }
    ]
  },
  {
    value: '番禺区',
    label: '番禺区',
    children: [
      { value: '市桥', label: '市桥' },
      { value: '大学城', label: '大学城' },
      { value: '洛溪', label: '洛溪' },
      { value: '石壁', label: '石壁' },
      { value: '钟村', label: '钟村' },
      { value: '沙湾', label: '沙湾' }
    ]
  },
  {
    value: '花都区',
    label: '花都区',
    children: [
      { value: '花城广场', label: '花城广场' },
      { value: '新华街', label: '新华街' },
      { value: '狮岭镇', label: '狮岭镇' },
      { value: '花山镇', label: '花山镇' },
      { value: '炭步镇', label: '炭步镇' },
      { value: '梯面镇', label: '梯面镇' }
    ]
  },
  {
    value: '南沙区',
    label: '南沙区',
    children: [
      { value: '南沙大道', label: '南沙大道' },
      { value: '万顷沙', label: '万顷沙' },
      { value: '黄阁镇', label: '黄阁镇' },
      { value: '东涌镇', label: '东涌镇' },
      { value: '大岗镇', label: '大岗镇' },
      { value: '横沥镇', label: '横沥镇' }
    ]
  },
  {
    value: '增城区',
    label: '增城区',
    children: [
      { value: '荔城', label: '荔城' },
      { value: '新塘镇', label: '新塘镇' },
      { value: '石滩镇', label: '石滩镇' },
      { value: '中新镇', label: '中新镇' },
      { value: '朱村镇', label: '朱村镇' },
      { value: '派潭镇', label: '派潭镇' }
    ]
  },
  {
    value: '从化区',
    label: '从化区',
    children: [
      { value: '街口', label: '街口' },
      { value: '温泉镇', label: '温泉镇' },
      { value: '吕田镇', label: '吕田镇' },
      { value: '太平镇', label: '太平镇' },
      { value: '江埔街', label: '江埔街' },
      { value: '城郊街', label: '城郊街' }
    ]
  }
]

// 完整的广州地区级联数据（城市->区->街道）
export const guangzhouLocationData = [
  {
    value: '广州',
    label: '广州',
    children: guangzhouDistricts
  }
]

// 地点字符串拼接函数
export const formatLocationString = (locationArray) => {
  if (!Array.isArray(locationArray) || locationArray.length < 3) {
    return ''
  }

  // 格式：广州-**区-****
  return `${locationArray[0]}-${locationArray[1]}-${locationArray[2]}`
}

// 解析地点字符串为数组
export const parseLocationString = (locationString) => {
  if (!locationString || typeof locationString !== 'string') {
    return []
  }

  const parts = locationString.split('-')
  if (parts.length >= 3) {
    return parts
  }

  return []
}

