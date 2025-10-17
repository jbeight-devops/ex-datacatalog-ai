<template>
  <span :class="[
    config.bg,
    config.text,
    config.border,
    'border-2 px-4 py-1 rounded-full text-base font-bold'
  ]">
    {{ config.label }}
  </span>
</template>

<script setup>
import { computed } from 'vue';

const props = defineProps({
  status: {
    type: String,
    required: true,
    validator: (value) => ['critical', 'warning', 'normal'].includes(value)
  }
});

const configs = {
  critical: {
    bg: 'bg-red-100',
    text: 'text-red-700',
    border: 'border-red-300',
    label: '위험'
  },
  warning: {
    bg: 'bg-yellow-100',
    text: 'text-yellow-700',
    border: 'border-yellow-300',
    label: '주의'
  },
  normal: {
    bg: 'bg-green-100',
    text: 'text-green-700',
    border: 'border-green-300',
    label: '정상'
  }
};

const config = computed(() => configs[props.status]);
</script>

<style scoped>
/* Tailwind CSS를 사용하므로 추가 스타일이 필요 없습니다 */
</style>
