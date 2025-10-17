<template>
  <Line :data="chartData" :options="chartOptions" />
</template>

<script setup>
import { computed } from 'vue';
import { Line } from 'vue-chartjs';
import {
  Chart as ChartJS,
  CategoryScale,
  LinearScale,
  PointElement,
  LineElement,
  Title,
  Tooltip,
  Legend,
  Filler
} from 'chart.js';

// Chart.js 컴포넌트 등록
ChartJS.register(
  CategoryScale,
  LinearScale,
  PointElement,
  LineElement,
  Title,
  Tooltip,
  Legend,
  Filler
);

const props = defineProps({
  machineId: {
    type: String,
    required: true
  },
  currentVoltage: {
    type: Number,
    required: true
  }
});

// 샘플 데이터 생성 (실제로는 API에서 가져와야 함)
const generateVoltageData = () => {
  const today = new Date();
  const data = [];
  const labels = [];

  // 현재 전압에서 시작하여 7일 전까지 역순으로 데이터 생성
  let voltage = props.currentVoltage;

  for (let i = 6; i >= 0; i--) {
    const date = new Date(today);
    date.setDate(date.getDate() - i);
    labels.push(`${date.getMonth() + 1}/${date.getDate()}`);

    if (i === 0) {
      data.push(props.currentVoltage);
    } else {
      // 전압이 점진적으로 감소하도록 시뮬레이션
      voltage += (Math.random() * 0.3 - 0.1);
      data.push(Number(voltage.toFixed(2)));
    }
  }

  return { labels, data };
};

const { labels, data } = generateVoltageData();

const chartData = computed(() => ({
  labels: labels,
  datasets: [
    {
      label: '배터리 전압 (V)',
      data: data,
      borderColor: 'rgb(59, 130, 246)',
      backgroundColor: 'rgba(59, 130, 246, 0.1)',
      tension: 0.4,
      fill: true,
      pointRadius: 6,
      pointHoverRadius: 8,
      pointBackgroundColor: 'rgb(59, 130, 246)',
      pointBorderColor: '#fff',
      pointBorderWidth: 2
    },
    {
      label: '위험 기준선',
      data: Array(labels.length).fill(11.0),
      borderColor: 'rgb(239, 68, 68)',
      backgroundColor: 'rgba(239, 68, 68, 0.05)',
      borderDash: [5, 5],
      borderWidth: 2,
      pointRadius: 0,
      fill: false
    },
    {
      label: '주의 기준선',
      data: Array(labels.length).fill(11.5),
      borderColor: 'rgb(234, 179, 8)',
      backgroundColor: 'rgba(234, 179, 8, 0.05)',
      borderDash: [5, 5],
      borderWidth: 2,
      pointRadius: 0,
      fill: false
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
          return ` ${context.dataset.label}: ${context.parsed.y}V`;
        }
      }
    }
  },
  scales: {
    y: {
      beginAtZero: false,
      min: 10,
      max: 13,
      ticks: {
        font: {
          size: 12,
          weight: 'bold'
        },
        callback: (value) => value + 'V'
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
