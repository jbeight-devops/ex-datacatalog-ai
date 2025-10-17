<template>
  <div class="bar-chart" ref="chartRef">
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

      <!-- Bars -->
      <g class="bars">
        <rect
          v-for="(value, i) in data.values"
          :key="i"
          :x="getBarX(i)"
          :y="getBarY(value)"
          :width="barWidth"
          :height="getBarHeight(value)"
          :fill="data.color"
          rx="4"
          class="bar"
        />
      </g>

      <!-- X-axis labels -->
      <g class="x-axis">
        <text
          v-for="(label, i) in data.labels"
          :key="i"
          :x="getBarX(i) + barWidth / 2"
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
  name: 'BarChart',
  props: {
    data: {
      type: Object,
      required: true
    },
    horizontal: {
      type: Boolean,
      default: false
    }
  },
  setup(props) {
    const chartRef = ref(null)
    const width = ref(600)
    const height = ref(300)
    const padding = { top: 20, right: 20, bottom: 40, left: 50 }

    const chartWidth = computed(() => width.value - padding.left - padding.right)
    const chartHeight = computed(() => height.value - padding.top - padding.bottom)

    const maxValue = computed(() => {
      return Math.max(...props.data.values) * 1.1
    })

    const barWidth = computed(() => {
      const gap = 10
      return (chartWidth.value - gap * (props.data.values.length - 1)) / props.data.values.length
    })

    const getBarX = (index) => {
      const gap = 10
      return padding.left + index * (barWidth.value + gap)
    }

    const getBarY = (value) => {
      const ratio = value / maxValue.value
      return padding.top + chartHeight.value * (1 - ratio)
    }

    const getBarHeight = (value) => {
      const ratio = value / maxValue.value
      return chartHeight.value * ratio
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
      barWidth,
      getBarX,
      getBarY,
      getBarHeight
    }
  }
}
</script>

<style scoped>
.bar-chart {
  width: 100%;
  height: 100%;
}

svg {
  width: 100%;
  height: 100%;
}

.bar {
  transition: opacity 0.2s;
  cursor: pointer;
}

.bar:hover {
  opacity: 0.8;
}
</style>
