<template>
  <div class="stats-analysis">
    <div class="stats-header">
      <h2>통계</h2>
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
        <div class="card-icon">👥</div>
        <div class="card-content">
          <div class="card-label">사용자 수</div>
          <div class="card-value">{{ totalUsers.toLocaleString() }}</div>
          <div class="card-change positive">+{{ userGrowthRate }}% 증가</div>
        </div>
      </div>
      <div class="overview-card">
        <div class="card-icon">📊</div>
        <div class="card-content">
          <div class="card-label">총 대화 수</div>
          <div class="card-value">{{ totalConversations.toLocaleString() }}</div>
          <div class="card-change positive">+{{ growthRate }}% 증가</div>
        </div>
      </div>
      <div class="overview-card">
        <div class="card-icon">😊</div>
        <div class="card-content">
          <div class="card-label">평균 만족도</div>
          <div class="card-value">{{ averageSatisfaction }}%</div>
          <div class="card-change positive">+2.5% 증가</div>
        </div>
      </div>
      <div class="overview-card">
        <div class="card-icon">⚡</div>
        <div class="card-content">
          <div class="card-label">평균 응답 시간</div>
          <div class="card-value">{{ averageResponseTime }}초</div>
          <div class="card-change negative">+0.3초 증가</div>
        </div>
      </div>
    </div>

    <!-- Charts Section -->
    <div class="charts-grid">
      <!-- Conversation Trend Chart -->
      <div class="chart-card full-width">
        <div class="chart-header">
          <h3>대화 추이</h3>
          <div class="chart-legend">
            <span class="legend-item"><span class="legend-dot total"></span>전체</span>
            <span class="legend-item"><span class="legend-dot positive"></span>긍정</span>
            <span class="legend-item"><span class="legend-dot negative"></span>부정</span>
            <span class="legend-item"><span class="legend-dot pending"></span>미평가</span>
          </div>
        </div>
        <div class="chart-container">
          <LineChart :data="conversationTrendData" />
        </div>
      </div>

      <!-- Rating Distribution -->
      <div class="chart-card">
        <div class="chart-header">
          <h3>평가 분포</h3>
        </div>
        <div class="chart-container">
          <DoughnutChart :data="ratingDistributionData" />
        </div>
      </div>

      <!-- Response Time Distribution -->
      <div class="chart-card">
        <div class="chart-header">
          <h3>응답 시간 분포</h3>
        </div>
        <div class="chart-container">
          <BarChart :data="responseTimeData" />
        </div>
      </div>

      <!-- Peak Hours Analysis -->
      <div class="chart-card">
        <div class="chart-header">
          <h3>시간대별 대화량</h3>
        </div>
        <div class="chart-container">
          <BarChart :data="peakHoursData" :horizontal="false" />
        </div>
      </div>

      <!-- Top Keywords -->
      <div class="chart-card">
        <div class="chart-header">
          <h3>주요 키워드</h3>
        </div>
        <div class="keywords-container">
          <div
            v-for="keyword in topKeywords"
            :key="keyword.word"
            class="keyword-tag"
            :style="{ fontSize: keyword.size + 'px' }"
          >
            {{ keyword.word }}
          </div>
        </div>
      </div>

      <!-- Category Analysis -->
      <div class="chart-card full-width">
        <div class="chart-header">
          <h3>카테고리별 분석</h3>
        </div>
        <div class="category-table">
          <table>
            <thead>
              <tr>
                <th>카테고리</th>
                <th>대화 수</th>
                <th>긍정</th>
                <th>부정</th>
                <th>평균 응답시간</th>
                <th>만족도</th>
              </tr>
            </thead>
            <tbody>
              <tr v-for="category in categoryData" :key="category.name">
                <td class="category-name">{{ category.name }}</td>
                <td>{{ category.total }}</td>
                <td class="positive-count">{{ category.positive }}</td>
                <td class="negative-count">{{ category.negative }}</td>
                <td>{{ category.avgResponseTime }}초</td>
                <td>
                  <div class="satisfaction-bar">
                    <div
                      class="satisfaction-fill"
                      :style="{ width: category.satisfaction + '%' }"
                    ></div>
                    <span class="satisfaction-text">{{ category.satisfaction }}%</span>
                  </div>
                </td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import { ref, computed } from 'vue'
import LineChart from './charts/LineChart.vue'
import DoughnutChart from './charts/DoughnutChart.vue'
import BarChart from './charts/BarChart.vue'

export default {
  name: 'StatsAnalysis',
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
    const totalConversations = ref(1247)
    const averageSatisfaction = ref(85.2)
    const averageResponseTime = ref(2.3)
    const totalUsers = ref(342)
    const growthRate = ref(12.3)
    const userGrowthRate = ref(8.7)

    // Conversation trend data
    const conversationTrendData = ref({
      labels: ['10/11', '10/12', '10/13', '10/14', '10/15', '10/16', '10/17'],
      datasets: [
        {
          label: '전체',
          data: [145, 168, 152, 189, 176, 195, 222],
          color: '#4169E1'
        },
        {
          label: '긍정',
          data: [98, 112, 103, 127, 119, 132, 158],
          color: '#4CAF50'
        },
        {
          label: '부정',
          data: [18, 22, 19, 25, 23, 26, 28],
          color: '#F44336'
        },
        {
          label: '미평가',
          data: [29, 34, 30, 37, 34, 37, 36],
          color: '#9E9E9E'
        }
      ]
    })

    // Rating distribution data
    const ratingDistributionData = ref({
      labels: ['긍정', '부정', '미평가'],
      values: [892, 156, 199],
      colors: ['#4CAF50', '#F44336', '#9E9E9E']
    })

    // Response time data
    const responseTimeData = ref({
      labels: ['0-1초', '1-3초', '3-5초', '5-10초', '10초+'],
      values: [420, 532, 185, 87, 23],
      color: '#4169E1'
    })

    // Category data
    const categoryData = ref([
      { name: '제품 문의', total: 423, positive: 312, negative: 45, avgResponseTime: 2.1, satisfaction: 88 },
      { name: '배송 문의', total: 298, positive: 215, negative: 38, avgResponseTime: 2.5, satisfaction: 82 },
      { name: '환불/교환', total: 187, positive: 98, negative: 52, avgResponseTime: 3.2, satisfaction: 68 },
      { name: '회원 정보', total: 156, positive: 134, negative: 8, avgResponseTime: 1.8, satisfaction: 92 },
      { name: '기술 지원', total: 183, positive: 133, negative: 13, avgResponseTime: 4.5, satisfaction: 85 }
    ])

    // Peak hours data
    const peakHoursData = ref({
      labels: ['00-03', '03-06', '06-09', '09-12', '12-15', '15-18', '18-21', '21-24'],
      values: [23, 12, 45, 178, 234, 289, 312, 154],
      color: '#FF9800'
    })

    // Top keywords
    const topKeywords = ref([
      { word: '배송', size: 24 },
      { word: '환불', size: 20 },
      { word: '제품', size: 22 },
      { word: '교환', size: 18 },
      { word: '문의', size: 26 },
      { word: '주문', size: 19 },
      { word: '결제', size: 17 },
      { word: '취소', size: 16 },
      { word: '확인', size: 21 },
      { word: '변경', size: 15 }
    ])

    const updatePeriod = () => {
      // Update data based on selected period
      console.log('Period updated:', selectedPeriod.value)
    }

    return {
      selectedPeriod,
      customStartDate,
      customEndDate,
      totalConversations,
      averageSatisfaction,
      averageResponseTime,
      totalUsers,
      growthRate,
      userGrowthRate,
      conversationTrendData,
      ratingDistributionData,
      responseTimeData,
      categoryData,
      peakHoursData,
      topKeywords,
      updatePeriod
    }
  }
}
</script>

<style scoped>
.stats-analysis {
  padding: 20px;
}

.stats-header {
  display: flex;
  justify-content: flex-start;
  align-items: center;
  gap: 24px;
  margin-bottom: 24px;
}

.stats-header h2 {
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
  grid-template-columns: repeat(4, 1fr);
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

.legend-dot.total {
  background-color: #4169E1;
}

.legend-dot.positive {
  background-color: #4CAF50;
}

.legend-dot.negative {
  background-color: #F44336;
}

.legend-dot.pending {
  background-color: #9E9E9E;
}

.chart-container {
  height: 300px;
}

.category-table {
  overflow-x: auto;
}

.category-table table {
  width: 100%;
  border-collapse: collapse;
}

.category-table th {
  text-align: left;
  padding: 12px;
  background-color: #f5f5f5;
  font-weight: 600;
  font-size: 13px;
  color: #666;
  border-bottom: 2px solid #e0e0e0;
}

.category-table td {
  padding: 12px;
  border-bottom: 1px solid #f0f0f0;
  font-size: 14px;
}

.category-name {
  font-weight: 500;
  color: #333;
}

.positive-count {
  color: #4CAF50;
  font-weight: 500;
}

.negative-count {
  color: #F44336;
  font-weight: 500;
}

.satisfaction-bar {
  position: relative;
  width: 100%;
  height: 24px;
  background-color: #f0f0f0;
  border-radius: 4px;
  overflow: hidden;
}

.satisfaction-fill {
  position: absolute;
  left: 0;
  top: 0;
  height: 100%;
  background: linear-gradient(90deg, #4CAF50, #8BC34A);
  transition: width 0.3s;
}

.satisfaction-text {
  position: absolute;
  left: 50%;
  top: 50%;
  transform: translate(-50%, -50%);
  font-size: 12px;
  font-weight: 600;
  color: #333;
  z-index: 1;
}

.keywords-container {
  display: flex;
  flex-wrap: wrap;
  gap: 12px;
  padding: 20px;
  justify-content: center;
  align-items: center;
  min-height: 200px;
}

.keyword-tag {
  padding: 8px 16px;
  background-color: #E8F0FE;
  color: #4169E1;
  border-radius: 20px;
  font-weight: 500;
  transition: transform 0.2s;
  cursor: pointer;
}

.keyword-tag:hover {
  transform: scale(1.1);
  background-color: #4169E1;
  color: white;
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

  .stats-header {
    flex-direction: column;
    align-items: flex-start;
    gap: 16px;
  }
}
</style>
