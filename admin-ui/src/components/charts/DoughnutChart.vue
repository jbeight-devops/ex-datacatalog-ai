<template>
  <div class="doughnut-chart">
    <svg :width="size" :height="size" :viewBox="`0 0 ${size} ${size}`">
      <g :transform="`translate(${size / 2}, ${size / 2})`">
        <!-- Doughnut segments -->
        <path
          v-for="(segment, index) in segments"
          :key="index"
          :d="segment.path"
          :fill="data.colors[index]"
          :class="{ 'segment-hover': true }"
        />
        <!-- Center circle -->
        <circle :r="innerRadius" fill="white" />
        <!-- Center text -->
        <text text-anchor="middle" dy="0" font-size="32" font-weight="700" fill="#333">
          {{ total }}
        </text>
        <text text-anchor="middle" dy="24" font-size="14" fill="#999">
          총 대화
        </text>
      </g>
    </svg>
    <!-- Legend -->
    <div class="chart-legend">
      <div
        v-for="(label, index) in data.labels"
        :key="index"
        class="legend-item"
      >
        <span class="legend-color" :style="{ backgroundColor: data.colors[index] }"></span>
        <span class="legend-label">{{ label }}</span>
        <span class="legend-value">{{ data.values[index] }}</span>
        <span class="legend-percent">({{ getPercentage(data.values[index]) }}%)</span>
      </div>
    </div>
  </div>
</template>

<script>
import { computed } from 'vue'

export default {
  name: 'DoughnutChart',
  props: {
    data: {
      type: Object,
      required: true
    }
  },
  setup(props) {
    const size = 280
    const radius = 100
    const innerRadius = 70

    const total = computed(() => {
      return props.data.values.reduce((sum, val) => sum + val, 0)
    })

    const getPercentage = (value) => {
      return ((value / total.value) * 100).toFixed(1)
    }

    const segments = computed(() => {
      let currentAngle = -90
      return props.data.values.map((value, index) => {
        const percentage = value / total.value
        const angle = percentage * 360
        const startAngle = currentAngle
        const endAngle = currentAngle + angle

        const start = polarToCartesian(0, 0, radius, endAngle)
        const end = polarToCartesian(0, 0, radius, startAngle)
        const largeArcFlag = angle > 180 ? 1 : 0

        const innerStart = polarToCartesian(0, 0, innerRadius, endAngle)
        const innerEnd = polarToCartesian(0, 0, innerRadius, startAngle)

        const path = [
          `M ${start.x} ${start.y}`,
          `A ${radius} ${radius} 0 ${largeArcFlag} 0 ${end.x} ${end.y}`,
          `L ${innerEnd.x} ${innerEnd.y}`,
          `A ${innerRadius} ${innerRadius} 0 ${largeArcFlag} 1 ${innerStart.x} ${innerStart.y}`,
          'Z'
        ].join(' ')

        currentAngle += angle

        return { path, percentage }
      })
    })

    const polarToCartesian = (centerX, centerY, radius, angleInDegrees) => {
      const angleInRadians = (angleInDegrees * Math.PI) / 180
      return {
        x: centerX + radius * Math.cos(angleInRadians),
        y: centerY + radius * Math.sin(angleInRadians)
      }
    }

    return {
      size,
      innerRadius,
      total,
      segments,
      getPercentage
    }
  }
}
</script>

<style scoped>
.doughnut-chart {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 20px;
  height: 100%;
  justify-content: center;
}

svg {
  max-width: 100%;
  height: auto;
}

.segment-hover {
  transition: opacity 0.2s;
  cursor: pointer;
}

.segment-hover:hover {
  opacity: 0.8;
}

.chart-legend {
  display: flex;
  flex-direction: column;
  gap: 12px;
  width: 100%;
  max-width: 280px;
}

.legend-item {
  display: flex;
  align-items: center;
  gap: 8px;
  font-size: 14px;
}

.legend-color {
  width: 16px;
  height: 16px;
  border-radius: 4px;
}

.legend-label {
  flex: 1;
  color: #333;
}

.legend-value {
  font-weight: 600;
  color: #333;
}

.legend-percent {
  color: #999;
  font-size: 12px;
}
</style>
