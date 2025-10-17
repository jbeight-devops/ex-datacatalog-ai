<template>
  <div class="min-h-screen bg-gray-100 p-6">
    <div class="max-w-7xl mx-auto">
      <!-- 상세 정보 모달 -->
      <MachineDetailModal
        v-if="selectedMachine"
        :machine="selectedMachine"
        :is-open="isModalOpen"
        @close="closeModal"
        @update="updateMachineStatus"
      />
      <!-- 헤더 -->
      <div class="bg-white rounded-xl shadow-lg p-6 mb-6">
        <div class="flex items-center justify-between">
          <div class="flex items-center gap-4">
            <div class="w-12 h-12 text-4xl">🚜</div>
            <div>
              <h1 class="text-3xl font-bold text-gray-800">고장 예측 모니터링 Dashboard</h1>
              <p class="text-lg text-gray-500 mt-1">실시간 모니터링 및 관리</p>
            </div>
          </div>
          <div class="text-right">
            <p class="text-sm text-gray-500">관리 대상 장비 수 </p>
            <p class="text-4xl font-bold text-gray-800">{{ dashboardData.totalVehicles }}대</p>
          </div>
        </div>
      </div>

      <!-- 통계 카드 -->
      <div class="grid grid-cols-3 gap-6 mb-6">
        <!-- 위험 -->
        <div class="bg-gradient-to-br from-red-50 to-red-100 rounded-xl shadow-lg p-6 border-4 border-red-300">
          <div class="flex items-center justify-between mb-2">
            <AlertTriangle class="w-10 h-10 text-red-600" />
            <span class="text-5xl font-bold text-red-600">{{ dashboardData.criticalCount }}</span>
          </div>
          <h3 class="text-xl font-bold text-gray-800">긴급 조치 필요</h3>
          <p class="text-sm text-gray-600 mt-1">즉시 충전 또는 교체</p>
        </div>

        <!-- 주의 -->
        <div class="bg-gradient-to-br from-yellow-50 to-yellow-100 rounded-xl shadow-lg p-6 border-4 border-yellow-300">
          <div class="flex items-center justify-between mb-2">
            <TrendingDown class="w-10 h-10 text-yellow-600" />
            <span class="text-5xl font-bold text-yellow-600">{{ dashboardData.warningCount }}</span>
          </div>
          <h3 class="text-xl font-bold text-gray-800">주의 관찰 필요</h3>
          <p class="text-sm text-gray-600 mt-1">조만간 충전 필요</p>
        </div>

        <!-- 정상 -->
        <div class="bg-gradient-to-br from-green-50 to-green-100 rounded-xl shadow-lg p-6 border-4 border-green-300">
          <div class="flex items-center justify-between mb-2">
            <Battery class="w-10 h-10 text-green-600" />
            <span class="text-5xl font-bold text-green-600">{{ dashboardData.normalCount }}</span>
          </div>
          <h3 class="text-xl font-bold text-gray-800">정상 상태</h3>
          <p class="text-sm text-gray-600 mt-1">양호한 배터리 상태</p>
        </div>
      </div>

      <!-- 필터 버튼 -->
      <div class="bg-white rounded-xl shadow-lg p-4 mb-6">
        <div class="flex items-center gap-4">
          <Filter class="w-6 h-6 text-gray-600" />
          <div class="flex gap-3">
            <button
              @click="selectedFilter = 'all'"
              :class="[
                'px-6 py-2 rounded-lg font-bold text-lg transition-all',
                selectedFilter === 'all'
                  ? 'bg-blue-600 text-white'
                  : 'bg-gray-200 text-gray-700 hover:bg-gray-300'
              ]"
            >
              전체 ({{ dashboardData.totalVehicles }})
            </button>
            <button
              @click="selectedFilter = 'critical'"
              :class="[
                'px-6 py-2 rounded-lg font-bold text-lg transition-all',
                selectedFilter === 'critical'
                  ? 'bg-red-600 text-white'
                  : 'bg-gray-200 text-gray-700 hover:bg-gray-300'
              ]"
            >
              위험 ({{ dashboardData.criticalCount }})
            </button>
            <button
              @click="selectedFilter = 'warning'"
              :class="[
                'px-6 py-2 rounded-lg font-bold text-lg transition-all',
                selectedFilter === 'warning'
                  ? 'bg-yellow-600 text-white'
                  : 'bg-gray-200 text-gray-700 hover:bg-gray-300'
              ]"
            >
              주의 ({{ dashboardData.warningCount }})
            </button>
            <button
              @click="selectedFilter = 'normal'"
              :class="[
                'px-6 py-2 rounded-lg font-bold text-lg transition-all',
                selectedFilter === 'normal'
                  ? 'bg-green-600 text-white'
                  : 'bg-gray-200 text-gray-700 hover:bg-gray-300'
              ]"
            >
              정상 ({{ dashboardData.normalCount }})
            </button>
          </div>
        </div>
      </div>

      <!-- 경운기 리스트 -->
      <div class="bg-white rounded-xl shadow-lg overflow-hidden">
        <div class="bg-gray-800 text-white p-4">
          <h2 class="text-2xl font-bold">예측 리스트</h2>
        </div>

        <div class="overflow-x-auto">
          <table class="w-full">
            <thead class="bg-gray-100">
              <tr>
                <th class="px-6 py-4 text-left text-base font-bold text-gray-700">기대번호</th>
                <th class="px-6 py-4 text-left text-base font-bold text-gray-700">모델</th>
                <th class="px-6 py-4 text-left text-base font-bold text-gray-700">지역</th>
                <th class="px-6 py-4 text-center text-base font-bold text-gray-700">현재전압</th>
                <th class="px-6 py-4 text-center text-base font-bold text-gray-700">방전예상</th>
                <th class="px-6 py-4 text-center text-base font-bold text-gray-700">상태</th>
                <th class="px-6 py-4 text-center text-base font-bold text-gray-700">최종확인</th>
                <th class="px-6 py-4 text-center text-base font-bold text-gray-700">고객알림</th>
              </tr>
            </thead>
            <tbody>
              <tr
                v-for="machine in filteredMachines"
                :key="machine.id"
                @click="openModal(machine)"
                :class="[
                  'border-b border-gray-200 hover:bg-blue-50 transition-colors cursor-pointer',
                  machine.status === 'critical' ? 'bg-red-50' : ''
                ]"
              >
                <td class="px-6 py-4">
                  <span class="font-bold text-lg text-gray-800">{{ machine.id }}</span>
                </td>
                <td class="px-6 py-4">
                  <span class="text-base text-gray-600">{{ machine.model }}</span>
                </td>
                <td class="px-6 py-4">
                  <div class="flex items-center gap-2">
                    <MapPin class="w-5 h-5 text-gray-500" />
                    <span class="text-base text-gray-600">{{ machine.location }}</span>
                  </div>
                </td>
                <td class="px-6 py-4 text-center">
                  <span :class="[
                    'text-2xl font-bold',
                    machine.status === 'critical' ? 'text-red-600' :
                    machine.status === 'warning' ? 'text-yellow-600' :
                    'text-green-600'
                  ]">
                    {{ machine.voltage }}V
                  </span>
                </td>
                <td class="px-6 py-4 text-center">
                  <span :class="[
                    'text-xl font-bold',
                    machine.daysToEmpty === 0 ? 'text-red-600' :
                    machine.daysToEmpty <= 2 ? 'text-orange-600' :
                    'text-gray-600'
                  ]">
                    {{ machine.daysToEmpty === 0 ? '즉시' : `${machine.daysToEmpty}일 내` }}
                  </span>
                </td>
                <td class="px-6 py-4 text-center">
                  <StatusBadge :status="machine.status" />
                </td>
                <td class="px-6 py-4 text-center">
                  <div class="flex items-center justify-center gap-2">
                    <Clock class="w-5 h-5 text-gray-500" />
                    <span class="text-base text-gray-600">{{ machine.lastUpdate }}</span>
                  </div>
                </td>
                <td class="px-6 py-4 text-center">
                  <div v-if="machine.notified" class="inline-flex items-center gap-2 bg-blue-100 border-2 border-blue-400 px-4 py-2 rounded-full">
                    <div class="w-3 h-3 bg-blue-500 rounded-full"></div>
                    <span class="text-base font-bold text-blue-700">연락완료</span>
                  </div>
                  <div v-else class="inline-flex items-center gap-2 bg-gray-100 border-2 border-gray-300 px-4 py-2 rounded-full">
                    <div class="w-3 h-3 bg-gray-400 rounded-full"></div>
                    <span class="text-base font-bold text-gray-600">미조치</span>
                  </div>
                </td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>

      <!-- 하단 안내 -->
      <div class="mt-6 bg-blue-50 rounded-xl shadow-lg p-6 border-2 border-blue-200">
        <h3 class="text-xl font-bold text-gray-800 mb-3">📋 관리 지침</h3>
        <div class="grid grid-cols-3 gap-4 text-base">
          <div>
            <span class="font-bold text-red-600">위험:</span>
            <span class="text-gray-700"> 즉시 고객 연락 및 충전 안내</span>
          </div>
          <div>
            <span class="font-bold text-yellow-600">주의:</span>
            <span class="text-gray-700"> 3일 내 충전 권장 안내</span>
          </div>
          <div>
            <span class="font-bold text-green-600">정상:</span>
            <span class="text-gray-700"> 정기 모니터링 유지</span>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed } from 'vue';
import { Battery, AlertTriangle, TrendingDown, MapPin, Clock, Filter } from 'lucide-vue-next';
import StatusBadge from './StatusBadge.vue';
import MachineDetailModal from './MachineDetailModal.vue';

const selectedFilter = ref('all');
const selectedMachine = ref(null);
const isModalOpen = ref(false);

const openModal = (machine) => {
  selectedMachine.value = machine;
  isModalOpen.value = true;
};

const closeModal = () => {
  isModalOpen.value = false;
  setTimeout(() => {
    selectedMachine.value = null;
  }, 300); // 애니메이션 완료 후 데이터 초기화
};

const updateMachineStatus = (updateData) => {
  // 해당 기계 찾기
  const machine = dashboardData.value.machines.find(m => m.id === updateData.id);
  if (machine) {
    machine.notified = updateData.notified;
    console.log(`${updateData.id}의 고객 연락 상태가 업데이트되었습니다:`, updateData.notified ? '연락완료' : '미조치');
  }
};

const dashboardData = ref({
  totalVehicles: 156,
  criticalCount: 8,
  warningCount: 23,
  normalCount: 125,
  machines: [
    {
      id: 'TK-001',
      owner: '김철수',
      phone: '010-1234-5678',
      location: '경기도 이천시',
      voltage: 10.8,
      status: 'critical',
      daysToEmpty: 0,
      lastUpdate: '10분 전',
      model: 'DY-2500',
      notified: false
    },
    {
      id: 'TK-002',
      owner: '이영희',
      phone: '010-2345-6789',
      location: '충남 천안시',
      voltage: 10.9,
      status: 'critical',
      daysToEmpty: 0,
      lastUpdate: '15분 전',
      model: 'DY-2500',
      notified: true
    },
    {
      id: 'TK-003',
      owner: '박민수',
      phone: '010-3456-7890',
      location: '경북 상주시',
      voltage: 11.0,
      status: 'critical',
      daysToEmpty: 1,
      lastUpdate: '23분 전',
      model: 'DY-3000',
      notified: false
    },
    {
      id: 'TK-004',
      owner: '정순자',
      phone: '010-4567-8901',
      location: '전북 김제시',
      voltage: 11.1,
      status: 'critical',
      daysToEmpty: 1,
      lastUpdate: '1시간 전',
      model: 'DY-2500',
      notified: true
    },
    {
      id: 'TK-005',
      owner: '최동훈',
      phone: '010-5678-9012',
      location: '강원 홍천군',
      voltage: 11.2,
      status: 'warning',
      daysToEmpty: 2,
      lastUpdate: '30분 전',
      model: 'DY-3000',
      notified: false
    },
    {
      id: 'TK-006',
      owner: '한미경',
      phone: '010-6789-0123',
      location: '경남 진주시',
      voltage: 11.3,
      status: 'warning',
      daysToEmpty: 2,
      lastUpdate: '45분 전',
      model: 'DY-2500',
      notified: true
    },
    {
      id: 'TK-007',
      owner: '강대식',
      phone: '010-7890-1234',
      location: '전남 나주시',
      voltage: 11.5,
      status: 'warning',
      daysToEmpty: 3,
      lastUpdate: '2시간 전',
      model: 'DY-3000',
      notified: false
    },
    {
      id: 'TK-008',
      owner: '윤서준',
      phone: '010-8901-2345',
      location: '충북 청주시',
      voltage: 11.6,
      status: 'warning',
      daysToEmpty: 3,
      lastUpdate: '1시간 전',
      model: 'DY-2500',
      notified: true
    },
    {
      id: 'TK-009',
      owner: '임하늘',
      phone: '010-9012-3456',
      location: '경기도 안성시',
      voltage: 12.1,
      status: 'normal',
      daysToEmpty: 7,
      lastUpdate: '3시간 전',
      model: 'DY-3000',
      notified: false
    },
    {
      id: 'TK-010',
      owner: '조은비',
      phone: '010-0123-4567',
      location: '경북 구미시',
      voltage: 12.3,
      status: 'normal',
      daysToEmpty: 10,
      lastUpdate: '4시간 전',
      model: 'DY-2500',
      notified: false
    }
  ]
});

const filteredMachines = computed(() => {
  if (selectedFilter.value === 'all') return dashboardData.value.machines;
  return dashboardData.value.machines.filter(machine => machine.status === selectedFilter.value);
});
</script>

<style scoped>
/* Tailwind CSS를 사용하므로 추가 스타일이 필요 없습니다 */
</style>
