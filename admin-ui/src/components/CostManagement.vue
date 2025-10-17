<template>
  <div class="cost-management">
    <div class="cost-header">
      <h2>비용 관리</h2>
      <div class="date-range-selector">
        <select v-model="selectedPeriod" @change="updatePeriod" class="period-select">
          <option value="7days">최근 7일</option>
          <option value="lastweek">지난주</option>
          <option value="lastmonth">전월</option>
          <option value="twomonthsago">전전월</option>
          <option value="custom">사용자 지정</option>
        </select>
        <div v-if="selectedPeriod === 'custom'" class="custom-date-range">
          <input type="date" v-model="customStartDate" class="date-input" />
          <span>~</span>
          <input type="date" v-model="customEndDate" class="date-input" />
        </div>
      </div>
    </div>

    <!-- Overview Cards -->
    <div class="overview-cards">
      <div class="overview-card">
        <div class="card-icon">💰</div>
        <div class="card-content">
          <div class="card-label">총 비용</div>
          <div class="card-value">${{ totalCost.toLocaleString() }}</div>
          <div class="card-change negative">+{{ costGrowthRate }}% 증가</div>
        </div>
      </div>
      <div class="overview-card">
        <div class="card-icon">🔤</div>
        <div class="card-content">
          <div class="card-label">총 토큰 사용량</div>
          <div class="card-value">{{ totalTokens.toLocaleString() }}</div>
          <div class="card-change positive">+{{ tokenGrowthRate }}% 증가</div>
        </div>
      </div>
      <div class="overview-card">
        <div class="card-icon">☁️</div>
        <div class="card-content">
          <div class="card-label">클라우드 비용</div>
          <div class="card-value">${{ cloudCost.toLocaleString() }}</div>
          <div class="card-change negative">+{{ cloudCostGrowthRate }}% 증가</div>
        </div>
      </div>
    </div>

    <!-- Charts Section -->
    <div class="charts-grid">
      <!-- Token Usage Trend -->
      <div class="chart-card full-width">
        <div class="chart-header">
          <h3>토큰 사용량 추이</h3>
          <div class="chart-legend">
            <span class="legend-item"><span class="legend-dot input"></span>Input 토큰</span>
            <span class="legend-item"><span class="legend-dot output"></span>Output 토큰</span>
            <span class="legend-item"><span class="legend-dot total"></span>전체 토큰</span>
          </div>
        </div>
        <div class="chart-container">
          <LineChart :data="tokenUsageTrendData" />
        </div>
      </div>

      <!-- Cost Breakdown by Service -->
      <div class="chart-card">
        <div class="chart-header">
          <h3>서비스별 비용 분포</h3>
        </div>
        <div class="chart-container">
          <DoughnutChart :data="costBreakdownData" />
        </div>
      </div>

      <!-- Cloud Resource Cost -->
      <div class="chart-card">
        <div class="chart-header">
          <h3>클라우드 리소스 비용</h3>
        </div>
        <div class="chart-container">
          <BarChart :data="cloudResourceCostData" />
        </div>
      </div>

      <!-- Daily Cost Trend -->
      <div class="chart-card full-width">
        <div class="chart-header">
          <h3>일별 비용 추이</h3>
        </div>
        <div class="chart-container">
          <BarChart :data="dailyCostTrendData" />
        </div>
      </div>

      <!-- Cost Details Table -->
      <div class="chart-card full-width">
        <div class="chart-header">
          <h3>상세 비용 내역</h3>
        </div>
        <div class="cost-table">
          <table>
            <thead>
              <tr>
                <th>날짜</th>
                <th>AI 모델</th>
                <th>토큰 수</th>
                <th>토큰 비용</th>
                <th>클라우드 비용</th>
                <th>총 비용</th>
              </tr>
            </thead>
            <tbody>
              <tr v-for="detail in costDetails" :key="detail.date">
                <td class="date-cell">{{ detail.date }}</td>
                <td>{{ detail.model }}</td>
                <td>{{ detail.tokens.toLocaleString() }}</td>
                <td class="cost-cell">${{ detail.tokenCost }}</td>
                <td class="cost-cell">${{ detail.cloudCost }}</td>
                <td class="total-cost-cell">${{ detail.totalCost }}</td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>

      <!-- Token Usage by Model -->
      <div class="chart-card">
        <div class="chart-header">
          <h3>모델별 토큰 사용량</h3>
        </div>
        <div class="model-usage">
          <div v-for="model in modelUsage" :key="model.name" class="model-item">
            <div class="model-header">
              <span class="model-name">{{ model.name }}</span>
              <span class="model-tokens">{{ model.tokens.toLocaleString() }}</span>
            </div>
            <div class="usage-bar">
              <div
                class="usage-fill"
                :style="{ width: model.percentage + '%' }"
              ></div>
            </div>
            <div class="model-footer">
              <span class="model-cost">${{ model.cost }}</span>
              <span class="model-percentage">{{ model.percentage }}%</span>
            </div>
          </div>
        </div>
      </div>

      <!-- Cost Optimization Tips -->
      <div class="chart-card">
        <div class="chart-header">
          <h3>비용 최적화 제안</h3>
        </div>
        <div class="optimization-tips">
          <div v-for="tip in optimizationTips" :key="tip.id" class="tip-item">
            <div class="tip-icon" :class="tip.priority">{{ tip.icon }}</div>
            <div class="tip-content">
              <div class="tip-title">{{ tip.title }}</div>
              <div class="tip-description">{{ tip.description }}</div>
              <div class="tip-savings">예상 절감: ${{ tip.savings }}/월</div>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import { ref } from 'vue'
import LineChart from './charts/LineChart.vue'
import DoughnutChart from './charts/DoughnutChart.vue'
import BarChart from './charts/BarChart.vue'

export default {
  name: 'CostManagement',
  components: {
    LineChart,
    DoughnutChart,
    BarChart
  },
  setup() {
    const selectedPeriod = ref('7days')
    const customStartDate = ref('')
    const customEndDate = ref('')

    // Overview stats
    const totalCost = ref(1247.50)
    const totalTokens = ref(2580000)
    const cloudCost = ref(324.80)
    const costGrowthRate = ref(8.3)
    const tokenGrowthRate = ref(12.5)
    const cloudCostGrowthRate = ref(5.2)

    // Token usage trend data
    const tokenUsageTrendData = ref({
      labels: ['10/11', '10/12', '10/13', '10/14', '10/15', '10/16', '10/17'],
      datasets: [
        {
          label: 'Input 토큰',
          data: [145000, 168000, 152000, 189000, 176000, 195000, 222000],
          color: '#4169E1'
        },
        {
          label: 'Output 토큰',
          data: [98000, 112000, 103000, 127000, 119000, 132000, 158000],
          color: '#FF9800'
        },
        {
          label: '전체 토큰',
          data: [243000, 280000, 255000, 316000, 295000, 327000, 380000],
          color: '#4CAF50'
        }
      ]
    })

    // Cost breakdown data
    const costBreakdownData = ref({
      labels: ['AI 모델', '클라우드 인프라', '데이터 저장소', '네트워크'],
      values: [845.50, 245.30, 98.70, 58.00],
      colors: ['#4169E1', '#FF9800', '#4CAF50', '#9E9E9E']
    })

    // Cloud resource cost data
    const cloudResourceCostData = ref({
      labels: ['Compute', 'Storage', 'Database', 'Network', 'Misc'],
      values: [125.40, 68.20, 85.30, 32.10, 13.80],
      color: '#FF9800'
    })

    // Daily cost trend data
    const dailyCostTrendData = ref({
      labels: ['10/11', '10/12', '10/13', '10/14', '10/15', '10/16', '10/17'],
      values: [165.30, 182.45, 158.90, 195.80, 178.20, 189.60, 205.25],
      color: '#4169E1'
    })

    // Cost details
    const costDetails = ref([
      { date: '2024-10-17', model: 'GPT-4', tokens: 380000, tokenCost: 152.00, cloudCost: 53.25, totalCost: 205.25 },
      { date: '2024-10-16', model: 'GPT-4', tokens: 327000, tokenCost: 130.80, cloudCost: 58.80, totalCost: 189.60 },
      { date: '2024-10-15', model: 'GPT-3.5', tokens: 295000, tokenCost: 88.50, cloudCost: 89.70, totalCost: 178.20 },
      { date: '2024-10-14', model: 'GPT-4', tokens: 316000, tokenCost: 126.40, cloudCost: 69.40, totalCost: 195.80 },
      { date: '2024-10-13', model: 'GPT-3.5', tokens: 255000, tokenCost: 76.50, cloudCost: 82.40, totalCost: 158.90 }
    ])

    // Model usage
    const modelUsage = ref([
      { name: 'GPT-4', tokens: 1523000, cost: 609.20, percentage: 59 },
      { name: 'GPT-3.5 Turbo', tokens: 856000, cost: 256.80, percentage: 33 },
      { name: 'Claude', tokens: 201000, cost: 80.40, percentage: 8 }
    ])

    // Optimization tips
    const optimizationTips = ref([
      {
        id: 1,
        icon: '⚡',
        priority: 'high',
        title: '응답 길이 최적화',
        description: 'AI 응답의 평균 길이를 15% 줄이면 토큰 비용을 절감할 수 있습니다.',
        savings: 127.35
      },
      {
        id: 2,
        icon: '🔄',
        priority: 'medium',
        title: '캐싱 전략 개선',
        description: '자주 사용되는 응답을 캐싱하여 중복 API 호출을 줄일 수 있습니다.',
        savings: 85.20
      },
      {
        id: 3,
        icon: '📦',
        priority: 'medium',
        title: '저장소 정리',
        description: '30일 이상 된 로그 데이터를 아카이브하여 저장 비용을 절감하세요.',
        savings: 45.60
      },
      {
        id: 4,
        icon: '🎯',
        priority: 'low',
        title: '모델 선택 최적화',
        description: '간단한 질문에는 GPT-3.5를 사용하여 비용을 절감할 수 있습니다.',
        savings: 32.80
      }
    ])

    const updatePeriod = () => {
      console.log('Period updated:', selectedPeriod.value)
    }

    return {
      selectedPeriod,
      customStartDate,
      customEndDate,
      totalCost,
      totalTokens,
      cloudCost,
      costGrowthRate,
      tokenGrowthRate,
      cloudCostGrowthRate,
      tokenUsageTrendData,
      costBreakdownData,
      cloudResourceCostData,
      dailyCostTrendData,
      costDetails,
      modelUsage,
      optimizationTips,
      updatePeriod
    }
  }
}
</script>

<style scoped>
.cost-management {
  padding: 20px;
}

.cost-header {
  display: flex;
  justify-content: flex-start;
  align-items: center;
  gap: 24px;
  margin-bottom: 24px;
}

.cost-header h2 {
  font-size: 24px;
  font-weight: 600;
  color: #333;
}

.date-range-selector {
  display: flex;
  gap: 12px;
  align-items: center;
}

.period-select {
  padding: 10px 14px;
  border: 1px solid #e0e0e0;
  border-radius: 6px;
  font-size: 14px;
  outline: none;
  cursor: pointer;
  background-color: white;
}

.custom-date-range {
  display: flex;
  gap: 8px;
  align-items: center;
}

.date-input {
  padding: 10px 14px;
  border: 1px solid #e0e0e0;
  border-radius: 6px;
  font-size: 14px;
  outline: none;
}

.overview-cards {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 16px;
  margin-bottom: 24px;
}

.overview-card {
  background: white;
  padding: 20px;
  border-radius: 12px;
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.1);
  display: flex;
  gap: 16px;
  align-items: center;
}

.card-icon {
  font-size: 36px;
  width: 56px;
  height: 56px;
  display: flex;
  align-items: center;
  justify-content: center;
  background-color: #f5f5f5;
  border-radius: 12px;
}

.card-content {
  flex: 1;
}

.card-label {
  font-size: 13px;
  color: #666;
  margin-bottom: 4px;
}

.card-value {
  font-size: 28px;
  font-weight: 700;
  color: #333;
  margin-bottom: 4px;
}

.card-change {
  font-size: 12px;
  font-weight: 500;
}

.card-change.positive {
  color: #4CAF50;
}

.card-change.negative {
  color: #F44336;
}

.charts-grid {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 16px;
}

.chart-card {
  background: white;
  padding: 20px;
  border-radius: 12px;
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.1);
}

.chart-card.full-width {
  grid-column: 1 / -1;
}

.chart-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 20px;
}

.chart-header h3 {
  font-size: 18px;
  font-weight: 600;
  color: #333;
}

.chart-legend {
  display: flex;
  gap: 16px;
}

.legend-item {
  display: flex;
  align-items: center;
  gap: 6px;
  font-size: 13px;
  color: #666;
}

.legend-dot {
  width: 12px;
  height: 12px;
  border-radius: 50%;
}

.legend-dot.input {
  background-color: #4169E1;
}

.legend-dot.output {
  background-color: #FF9800;
}

.legend-dot.total {
  background-color: #4CAF50;
}

.chart-container {
  height: 300px;
}

.cost-table {
  overflow-x: auto;
}

.cost-table table {
  width: 100%;
  border-collapse: collapse;
}

.cost-table th {
  text-align: left;
  padding: 12px;
  background-color: #f5f5f5;
  font-weight: 600;
  font-size: 13px;
  color: #666;
  border-bottom: 2px solid #e0e0e0;
}

.cost-table td {
  padding: 12px;
  border-bottom: 1px solid #f0f0f0;
  font-size: 14px;
}

.date-cell {
  font-weight: 500;
  color: #333;
}

.cost-cell {
  color: #FF9800;
  font-weight: 500;
}

.total-cost-cell {
  color: #4169E1;
  font-weight: 700;
}

.model-usage {
  display: flex;
  flex-direction: column;
  gap: 20px;
}

.model-item {
  padding: 12px;
  background-color: #f9f9f9;
  border-radius: 8px;
}

.model-header {
  display: flex;
  justify-content: space-between;
  margin-bottom: 8px;
}

.model-name {
  font-weight: 600;
  color: #333;
  font-size: 14px;
}

.model-tokens {
  color: #666;
  font-size: 14px;
}

.usage-bar {
  position: relative;
  width: 100%;
  height: 8px;
  background-color: #e0e0e0;
  border-radius: 4px;
  overflow: hidden;
  margin-bottom: 8px;
}

.usage-fill {
  position: absolute;
  left: 0;
  top: 0;
  height: 100%;
  background: linear-gradient(90deg, #4169E1, #64B5F6);
  transition: width 0.3s;
}

.model-footer {
  display: flex;
  justify-content: space-between;
  font-size: 12px;
}

.model-cost {
  color: #FF9800;
  font-weight: 600;
}

.model-percentage {
  color: #999;
}

.optimization-tips {
  display: flex;
  flex-direction: column;
  gap: 16px;
}

.tip-item {
  display: flex;
  gap: 12px;
  padding: 16px;
  background-color: #f9f9f9;
  border-radius: 8px;
  border-left: 4px solid #e0e0e0;
}

.tip-item:hover {
  background-color: #f5f5f5;
}

.tip-icon {
  width: 40px;
  height: 40px;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 24px;
  border-radius: 8px;
}

.tip-icon.high {
  background-color: #FFEBEE;
}

.tip-icon.medium {
  background-color: #FFF3E0;
}

.tip-icon.low {
  background-color: #E8F5E9;
}

.tip-content {
  flex: 1;
}

.tip-title {
  font-weight: 600;
  color: #333;
  font-size: 14px;
  margin-bottom: 4px;
}

.tip-description {
  color: #666;
  font-size: 13px;
  margin-bottom: 6px;
  line-height: 1.4;
}

.tip-savings {
  color: #4CAF50;
  font-weight: 600;
  font-size: 13px;
}

@media (max-width: 1200px) {
  .overview-cards {
    grid-template-columns: repeat(2, 1fr);
  }
}

@media (max-width: 768px) {
  .overview-cards,
  .charts-grid {
    grid-template-columns: 1fr;
  }

  .cost-header {
    flex-direction: column;
    align-items: flex-start;
    gap: 16px;
  }
}
</style>
