<template>
  <div class="stats-cards">
    <div class="stat-card">
      <div class="stat-header">
        <span class="stat-label">전체 대화</span>
        <div class="stat-icon blue">💬</div>
      </div>
      <div class="stat-value">{{ stats.total.toLocaleString() }}</div>
    </div>

    <div class="stat-card">
      <div class="stat-header">
        <span class="stat-label">긍정 평가</span>
        <div class="stat-icon green">👍</div>
      </div>
      <div class="stat-value">{{ stats.positive.toLocaleString() }}</div>
    </div>

    <div class="stat-card">
      <div class="stat-header">
        <span class="stat-label">부정 평가</span>
        <div class="stat-icon red">👎</div>
      </div>
      <div class="stat-value">{{ stats.negative.toLocaleString() }}</div>
    </div>

    <div class="stat-card">
      <div class="stat-header">
        <span class="stat-label">미평가</span>
        <div class="stat-icon gray">❓</div>
      </div>
      <div class="stat-value">{{ stats.pending.toLocaleString() }}</div>
    </div>
  </div>
</template>

<script>
export default {
  name: 'StatsCards',
  props: {
    stats: {
      type: Object,
      required: true
    }
  }
}
</script>

<style scoped>
.stats-cards {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 16px;
  margin-bottom: 24px;
}

.stat-card {
  background-color: white;
  padding: 20px;
  border-radius: 12px;
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.1);
  transition: transform 0.2s, box-shadow 0.2s;
}

.stat-card:hover {
  transform: translateY(-2px);
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
}

.stat-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 12px;
}

.stat-label {
  font-size: 14px;
  color: #666;
  font-weight: 500;
}

.stat-icon {
  width: 36px;
  height: 36px;
  border-radius: 8px;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 18px;
}

.stat-icon.blue {
  background-color: #E3F2FD;
}

.stat-icon.green {
  background-color: #E8F5E9;
}

.stat-icon.red {
  background-color: #FFEBEE;
}

.stat-icon.gray {
  background-color: #F5F5F5;
}

.stat-value {
  font-size: 32px;
  font-weight: 700;
  color: #333;
}

@media (max-width: 1200px) {
  .stats-cards {
    grid-template-columns: repeat(2, 1fr);
  }
}

@media (max-width: 600px) {
  .stats-cards {
    grid-template-columns: 1fr;
  }
}
</style>
