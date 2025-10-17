<template>
  <Bar :data="chartData" :options="chartOptions" />
</template>

<script setup>
import { computed } from 'vue';
import { Bar } from 'vue-chartjs';
import {
  Chart as ChartJS,
  CategoryScale,
  LinearScale,
  BarElement,
  Title,
  Tooltip,
  Legend
} from 'chart.js';

// Chart.js 컴포넌트 등록
ChartJS.register(
  CategoryScale,
  LinearScale,
  BarElement,
  Title,
  Tooltip,
  Legend
);

const props = defineProps({
  machineId: {
    type: String,
    required: true
  }
});

// 샘플 데이터 생성 (실제로는 API에서 가져와야 함)
const generateUsageData = () => {
  const today = new Date();
  const data = [];
  const labels = [];

  for (let i = 6; i >= 0; i--) {
    const date = new Date(today);
    date.setDate(date.getDate() - i);
    labels.push(`${date.getMonth() + 1}/${date.getDate()}`);

    // 랜덤한 사용 시간 생성 (0-8시간)
    const hours = Math.random() * 8;
    data.push(Number(hours.toFixed(1)));
  }

  return { labels, data };
};

const { labels, data } = generateUsageData();

const chartData = computed(() => ({
  labels: labels,
  datasets: [
    {
      label: '사용 시간 (시간)',
      data: data,
      backgroundColor: data.map(value => {
        if (value >= 6) return 'rgba(34, 197, 94, 0.8)'; // 녹색
        if (value >= 3) return 'rgba(59, 130, 246, 0.8)'; // 파란색
        return 'rgba(156, 163, 175, 0.8)'; // 회색
      }),
      borderColor: data.map(value => {
        if (value >= 6) return 'rgb(34, 197, 94)';
        if (value >= 3) return 'rgb(59, 130, 246)';
        return 'rgb(156, 163, 175)';
      }),
      borderWidth: 2,
      borderRadius: 6,
      borderSkipped: false
    }
  ]
}));

const chartOptions = computed(() => ({
  responsive: true,
  maintainAspectRatio: false,
  plugins: {
    legend: {
      display: true,
      position: 'top',
      labels: {
        font: {
          size: 14,
          weight: 'bold'
        },
        padding: 15
      }
    },
    tooltip: {
      backgroundColor: 'rgba(0, 0, 0, 0.8)',
      padding: 12,
      titleFont: {
        size: 14,
        weight: 'bold'
      },
      bodyFont: {
        size: 13
      },
      callbacks: {
        label: (context) => {
          return ` 사용 시간: ${context.parsed.y}시간`;
        }
      }
    }
  },
  scales: {
    y: {
      beginAtZero: true,
      max: 10,
      ticks: {
        font: {
          size: 12,
          weight: 'bold'
        },
        callback: (value) => value + '시간'
      },
      grid: {
        color: 'rgba(0, 0, 0, 0.05)'
      }
    },
    x: {
      ticks: {
        font: {
          size: 12,
          weight: 'bold'
        }
      },
      grid: {
        display: false
      }
    }
  }
}));
</script>
