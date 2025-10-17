<template>
  <Teleport to="body">
    <Transition name="modal">
      <div v-if="isOpen" class="fixed inset-0 z-50 overflow-y-auto" @click.self="closeModal">
        <div class="flex min-h-screen items-center justify-center p-4">
          <!-- Backdrop -->
          <div class="fixed inset-0 bg-black bg-opacity-50 transition-opacity"></div>

          <!-- Modal Content -->
          <div class="relative bg-white rounded-2xl shadow-2xl max-w-6xl w-full max-h-[90vh] overflow-y-auto">
            <!-- Header -->
            <div class="sticky top-0 bg-gradient-to-r from-blue-600 to-blue-700 text-white p-6 rounded-t-2xl z-10">
              <div class="flex items-center justify-between">
                <div class="flex items-center gap-4">
                  <div class="text-5xl">🚜</div>
                  <div>
                    <h2 class="text-3xl font-bold">{{ machine.id }}</h2>
                    <p class="text-blue-100 mt-1">{{ machine.model }} - 상세 정보</p>
                  </div>
                </div>
                <button
                  @click="closeModal"
                  class="text-white hover:bg-white hover:bg-opacity-20 rounded-full p-2 transition-colors"
                >
                  <X class="w-8 h-8" />
                </button>
              </div>
            </div>

            <!-- Content -->
            <div class="p-6">
              <!-- 기본 정보 -->
              <div class="grid grid-cols-2 gap-6 mb-6">
                <!-- 소유자 정보 -->
                <div class="bg-gradient-to-br from-gray-50 to-gray-100 rounded-xl p-6 border-2 border-gray-200">
                  <h3 class="text-xl font-bold text-gray-800 mb-4 flex items-center gap-2">
                    <User class="w-6 h-6" />
                    소유자 정보
                  </h3>
                  <div class="space-y-3">
                    <div>
                      <p class="text-sm text-gray-600">이름</p>
                      <p class="text-lg font-bold text-gray-800">{{ machine.owner }}</p>
                    </div>
                    <div>
                      <p class="text-sm text-gray-600">연락처</p>
                      <p class="text-lg font-bold text-gray-800">{{ machine.phone }}</p>
                    </div>
                    <div>
                      <p class="text-sm text-gray-600">위치</p>
                      <p class="text-lg font-bold text-gray-800 flex items-center gap-2">
                        <MapPin class="w-5 h-5 text-gray-500" />
                        {{ machine.location }}
                      </p>
                    </div>
                  </div>
                </div>

                <!-- 현재 상태 -->
                <div class="bg-gradient-to-br from-blue-50 to-blue-100 rounded-xl p-6 border-2 border-blue-200">
                  <h3 class="text-xl font-bold text-gray-800 mb-4 flex items-center gap-2">
                    <Activity class="w-6 h-6" />
                    현재 상태
                  </h3>
                  <div class="space-y-3">
                    <div>
                      <p class="text-sm text-gray-600">배터리 전압</p>
                      <p :class="[
                        'text-3xl font-bold',
                        machine.status === 'critical' ? 'text-red-600' :
                        machine.status === 'warning' ? 'text-yellow-600' :
                        'text-green-600'
                      ]">
                        {{ machine.voltage }}V
                      </p>
                    </div>
                    <div>
                      <p class="text-sm text-gray-600">방전 예상</p>
                      <p :class="[
                        'text-2xl font-bold',
                        machine.daysToEmpty === 0 ? 'text-red-600' :
                        machine.daysToEmpty <= 2 ? 'text-orange-600' :
                        'text-gray-600'
                      ]">
                        {{ machine.daysToEmpty === 0 ? '즉시' : `${machine.daysToEmpty}일 내` }}
                      </p>
                    </div>
                    <div>
                      <p class="text-sm text-gray-600">상태</p>
                      <div class="mt-1">
                        <StatusBadge :status="machine.status" />
                      </div>
                    </div>
                    <div>
                      <p class="text-sm text-gray-600">최종 확인</p>
                      <p class="text-lg font-bold text-gray-800 flex items-center gap-2">
                        <Clock class="w-5 h-5 text-gray-500" />
                        {{ machine.lastUpdate }}
                      </p>
                    </div>
                  </div>
                </div>
              </div>

              <!-- 차트 섹션 -->
              <div class="grid grid-cols-1 gap-6 mb-6">
                <!-- 전압 추이 그래프 -->
                <div class="bg-white rounded-xl p-6 border-2 border-gray-200 shadow-sm">
                  <h3 class="text-xl font-bold text-gray-800 mb-4 flex items-center gap-2">
                    <TrendingDown class="w-6 h-6" />
                    배터리 전압 추이 (최근 7일)
                  </h3>
                  <div class="h-80">
                    <VoltageChart :machine-id="machine.id" :current-voltage="machine.voltage" />
                  </div>
                </div>

                <!-- 사용 시간 분석 -->
                <div class="bg-white rounded-xl p-6 border-2 border-gray-200 shadow-sm">
                  <h3 class="text-xl font-bold text-gray-800 mb-4 flex items-center gap-2">
                    <BarChart3 class="w-6 h-6" />
                    일별 사용 시간 (최근 7일)
                  </h3>
                  <div class="h-80">
                    <UsageChart :machine-id="machine.id" />
                  </div>
                </div>
              </div>

              <!-- 정비 이력 -->
              <div class="bg-white rounded-xl p-6 border-2 border-gray-200 shadow-sm mb-6">
                <h3 class="text-xl font-bold text-gray-800 mb-4 flex items-center gap-2">
                  <FileText class="w-6 h-6" />
                  정비 이력
                </h3>
                <div class="space-y-3">
                  <div v-for="(record, index) in maintenanceRecords" :key="index"
                       class="flex items-center justify-between p-4 bg-gray-50 rounded-lg border border-gray-200">
                    <div class="flex items-center gap-4">
                      <div class="w-2 h-2 rounded-full bg-blue-500"></div>
                      <div>
                        <p class="font-bold text-gray-800">{{ record.type }}</p>
                        <p class="text-sm text-gray-600">{{ record.description }}</p>
                      </div>
                    </div>
                    <div class="text-right">
                      <p class="text-sm text-gray-600">{{ record.date }}</p>
                      <p class="text-xs text-gray-500">{{ record.technician }}</p>
                    </div>
                  </div>
                </div>
              </div>

              <!-- 조치 사항 -->
              <div class="bg-gradient-to-br from-yellow-50 to-orange-50 rounded-xl p-6 border-2 border-orange-200">
                <h3 class="text-xl font-bold text-gray-800 mb-4 flex items-center gap-2">
                  <AlertTriangle class="w-6 h-6 text-orange-600" />
                  권장 조치 사항
                </h3>
                <div class="space-y-2">
                  <div v-for="(action, index) in recommendedActions" :key="index"
                       class="flex items-start gap-3">
                    <div class="w-6 h-6 bg-orange-500 text-white rounded-full flex items-center justify-center font-bold text-sm flex-shrink-0 mt-0.5">
                      {{ index + 1 }}
                    </div>
                    <p class="text-gray-700">{{ action }}</p>
                  </div>
                </div>
              </div>
            </div>

            <!-- Footer -->
            <div class="sticky bottom-0 bg-gray-100 p-6 rounded-b-2xl border-t-2 border-gray-200">
              <!-- 고객 연락 상태 변경 섹션 -->
              <div class="mb-4 bg-white rounded-xl p-4 border-2 border-gray-300">
                <h3 class="text-lg font-bold text-gray-800 mb-3 flex items-center gap-2">
                  <Phone class="w-5 h-5" />
                  고객 연락 상태 관리
                </h3>
                <div class="flex items-center justify-between">
                  <div class="flex items-center gap-4">
                    <button
                      @click="localNotified = false"
                      :class="[
                        'px-6 py-3 rounded-lg font-bold text-lg transition-all',
                        !localNotified
                          ? 'bg-gray-600 text-white shadow-lg'
                          : 'bg-gray-200 text-gray-700 hover:bg-gray-300'
                      ]"
                    >
                      <div class="flex items-center gap-2">
                        <div :class="[
                          'w-3 h-3 rounded-full',
                          !localNotified ? 'bg-white' : 'bg-gray-500'
                        ]"></div>
                        미조치
                      </div>
                    </button>
                    <button
                      @click="localNotified = true"
                      :class="[
                        'px-6 py-3 rounded-lg font-bold text-lg transition-all',
                        localNotified
                          ? 'bg-blue-600 text-white shadow-lg'
                          : 'bg-gray-200 text-gray-700 hover:bg-gray-300'
                      ]"
                    >
                      <div class="flex items-center gap-2">
                        <div :class="[
                          'w-3 h-3 rounded-full',
                          localNotified ? 'bg-white' : 'bg-blue-500'
                        ]"></div>
                        연락완료
                      </div>
                    </button>
                  </div>

                  <div v-if="hasChanges" class="flex items-center gap-2 text-orange-600">
                    <AlertCircle class="w-5 h-5" />
                    <span class="text-sm font-bold">변경사항이 있습니다</span>
                  </div>
                </div>
              </div>

              <!-- 버튼 그룹 -->
              <div class="flex justify-between items-center">
                <button
                  @click="closeModal"
                  class="bg-gray-500 hover:bg-gray-600 text-white px-8 py-3 rounded-lg font-bold text-lg transition-colors"
                >
                  닫기
                </button>

                <button
                  @click="saveChanges"
                  :disabled="!hasChanges"
                  :class="[
                    'px-8 py-3 rounded-lg font-bold text-lg transition-all',
                    hasChanges
                      ? 'bg-green-600 hover:bg-green-700 text-white shadow-lg'
                      : 'bg-gray-300 text-gray-500 cursor-not-allowed'
                  ]"
                >
                  <div class="flex items-center gap-2">
                    <Save class="w-5 h-5" />
                    저장
                  </div>
                </button>
              </div>
            </div>
          </div>
        </div>
      </div>
    </Transition>
  </Teleport>
</template>

<script setup>
import { ref, computed, watch } from 'vue';
import { X, User, MapPin, Activity, Clock, TrendingDown, BarChart3, FileText, AlertTriangle, Phone, AlertCircle, Save } from 'lucide-vue-next';
import StatusBadge from './StatusBadge.vue';
import VoltageChart from './VoltageChart.vue';
import UsageChart from './UsageChart.vue';

const props = defineProps({
  machine: {
    type: Object,
    required: true
  },
  isOpen: {
    type: Boolean,
    default: false
  }
});

const emit = defineEmits(['close', 'update']);

// 로컬 상태 관리
const localNotified = ref(false);

// props.machine.notified가 변경될 때 localNotified 동기화
watch(() => props.machine.notified, (newValue) => {
  localNotified.value = newValue;
}, { immediate: true });

// 변경사항 확인
const hasChanges = computed(() => {
  return localNotified.value !== props.machine.notified;
});

const closeModal = () => {
  emit('close');
};

const saveChanges = () => {
  if (hasChanges.value) {
    emit('update', {
      id: props.machine.id,
      notified: localNotified.value
    });
    emit('close');
  }
};

// 정비 이력 샘플 데이터
const maintenanceRecords = computed(() => [
  {
    type: '배터리 교체',
    description: '12V 배터리 신규 교체',
    date: '2024-09-15',
    technician: '정비팀 김기사'
  },
  {
    type: '정기 점검',
    description: '엔진 오일 교환 및 필터 청소',
    date: '2024-08-20',
    technician: '정비팀 이기사'
  },
  {
    type: '충전 시스템 점검',
    description: '발전기 벨트 장력 조정',
    date: '2024-07-10',
    technician: '정비팀 박기사'
  }
]);

// 권장 조치 사항
const recommendedActions = computed(() => {
  if (props.machine.status === 'critical') {
    return [
      '즉시 고객에게 연락하여 배터리 상태를 안내해주세요.',
      '배터리 충전 또는 교체를 권장합니다.',
      '충전기를 24시간 연결하거나 전문 정비소 방문을 안내하세요.',
      '배터리 교체 시 12V 80Ah 이상 제품을 권장합니다.'
    ];
  } else if (props.machine.status === 'warning') {
    return [
      '3일 이내에 고객에게 연락하여 배터리 점검을 안내해주세요.',
      '배터리 충전을 권장합니다.',
      '장시간 사용하지 않을 경우 충전기 연결을 권장하세요.',
      '다음 정기 점검 시 배터리 상태를 확인하세요.'
    ];
  } else {
    return [
      '현재 배터리 상태가 양호합니다.',
      '정기적인 모니터링을 계속 유지하세요.',
      '다음 정기 점검 예정일을 확인하세요.'
    ];
  }
});
</script>

<style scoped>
.modal-enter-active,
.modal-leave-active {
  transition: opacity 0.3s ease;
}

.modal-enter-from,
.modal-leave-to {
  opacity: 0;
}

.modal-enter-active .relative,
.modal-leave-active .relative {
  transition: transform 0.3s ease;
}

.modal-enter-from .relative,
.modal-leave-to .relative {
  transform: scale(0.9);
}
</style>
