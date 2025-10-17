<template>
  <div class="line-chart" ref="chartRef">
    <svg :width="width" :height="height" :viewBox="`0 0 ${width} ${height}`">
      <!-- Grid lines -->
      <g class="grid">
        <line
          v-for="i in 5"
          :key="'h-' + i"
          :x1="padding.left"
          :y1="padding.top + (chartHeight / 5) * i"
          :x2="width - padding.right"
          :y2="padding.top + (chartHeight / 5) * i"
          stroke="#f0f0f0"
          stroke-width="1"
        />
      </g>

      <!-- Lines -->
      <g v-for="(dataset, index) in data.datasets" :key="index">
        <polyline
          :points="getLinePoints(dataset.data)"
          :stroke="dataset.color"
          stroke-width="2"
          fill="none"
          stroke-linecap="round"
          stroke-linejoin="round"
        />
        <!-- Points -->
        <circle
          v-for="(value, i) in dataset.data"
          :key="i"
          :cx="getX(i)"
          :cy="getY(value)"
          r="4"
          :fill="dataset.color"
        />
      </g>

      <!-- X-axis labels -->
      <g class="x-axis">
        <text
          v-for="(label, i) in data.labels"
          :key="i"
          :x="getX(i)"
          :y="height - padding.bottom + 20"
          text-anchor="middle"
          font-size="12"
          fill="#999"
        >
          {{ label }}
        </text>
      </g>

      <!-- Y-axis labels -->
      <g class="y-axis">
        <text
          v-for="i in 6"
          :key="i"
          :x="padding.left - 10"
          :y="padding.top + (chartHeight / 5) * (i - 1)"
          text-anchor="end"
          font-size="12"
          fill="#999"
        >
          {{ Math.round(maxValue - (maxValue / 5) * (i - 1)) }}
        </text>
      </g>
    </svg>
  </div>
</template>

<script>
import { ref, computed, onMounted } from 'vue'

export default {
  name: 'LineChart',
  props: {
    data: {
      type: Object,
      required: true
    }
  },
  setup(props) {
    const chartRef = ref(null)
    const width = ref(800)
    const height = ref(300)
    const padding = { top: 20, right: 20, bottom: 40, left: 50 }

    const chartWidth = computed(() => width.value - padding.left - padding.right)
    const chartHeight = computed(() => height.value - padding.top - padding.bottom)

    const maxValue = computed(() => {
      const allValues = props.data.datasets.flatMap(d => d.data)
      return Math.max(...allValues) * 1.1
    })

    const getX = (index) => {
      const step = chartWidth.value / (props.data.labels.length - 1)
      return padding.left + step * index
    }

    const getY = (value) => {
      const ratio = value / maxValue.value
      return height.value - padding.bottom - ratio * chartHeight.value
    }

    const getLinePoints = (data) => {
      return data.map((value, i) => `${getX(i)},${getY(value)}`).join(' ')
    }

    onMounted(() => {
      if (chartRef.value) {
        width.value = chartRef.value.offsetWidth
      }
    })

    return {
      chartRef,
      width,
      height,
      padding,
      chartHeight,
      maxValue,
      getX,
      getY,
      getLinePoints
    }
  }
}
</script>

<style scoped>
.line-chart {
  width: 100%;
  height: 100%;
}

svg {
  width: 100%;
  height: 100%;
}
</style>
