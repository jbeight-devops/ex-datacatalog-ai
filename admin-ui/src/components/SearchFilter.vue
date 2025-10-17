<template>
  <div class="search-filter">
    <div class="search-box">
      <span class="search-icon">🔍</span>
      <input
        type="text"
        v-model="searchQuery"
        @input="handleSearch"
        placeholder="사용자 ID 또는 대화 내용 검색"
        class="search-input"
      />
    </div>

    <div class="filters">
      <div class="date-filter">
        <input
          type="text"
          v-model="startDate"
          placeholder="yyyy/mm/dd"
          class="date-input"
        />
        <span class="date-separator">~</span>
        <input
          type="text"
          v-model="endDate"
          placeholder="yyyy/mm/dd"
          class="date-input"
        />
      </div>

      <select v-model="statusFilter" @change="handleFilter" class="status-select">
        <option value="all">평가 상태</option>
        <option value="긍정">긍정</option>
        <option value="부정">부정</option>
        <option value="미평가">미평가</option>
      </select>

      <button @click="applyFilter" class="search-btn">검색</button>
    </div>
  </div>
</template>

<script>
import { ref, onMounted } from 'vue'

export default {
  name: 'SearchFilter',
  emits: ['search', 'filter'],
  setup(props, { emit }) {
    // 날짜 포맷 함수 (yyyy/mm/dd)
    const formatDate = (date) => {
      const year = date.getFullYear()
      const month = String(date.getMonth() + 1).padStart(2, '0')
      const day = String(date.getDate()).padStart(2, '0')
      return `${year}/${month}/${day}`
    }

    // 기본값 설정: 7일 전 ~ 오늘
    const today = new Date()
    const sevenDaysAgo = new Date()
    sevenDaysAgo.setDate(today.getDate() - 7)

    const searchQuery = ref('')
    const startDate = ref(formatDate(sevenDaysAgo))
    const endDate = ref(formatDate(today))
    const statusFilter = ref('부정') // 기본값: 부정

    const handleSearch = () => {
      emit('search', searchQuery.value)
    }

    const handleFilter = () => {
      emit('filter', {
        status: statusFilter.value,
        startDate: startDate.value,
        endDate: endDate.value
      })
    }

    const applyFilter = () => {
      handleSearch()
      handleFilter()
    }

    // 컴포넌트 마운트 시 기본 필터 적용
    onMounted(() => {
      handleFilter()
    })

    return {
      searchQuery,
      startDate,
      endDate,
      statusFilter,
      handleSearch,
      handleFilter,
      applyFilter
    }
  }
}
</script>

<style scoped>
.search-filter {
  background-color: white;
  padding: 20px;
  border-radius: 12px;
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.1);
  margin-bottom: 20px;
}

.search-box {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 12px 16px;
  background-color: #f5f5f5;
  border-radius: 8px;
  margin-bottom: 16px;
}

.search-icon {
  font-size: 18px;
}

.search-input {
  flex: 1;
  border: none;
  background: transparent;
  outline: none;
  font-size: 14px;
  color: #333;
}

.search-input::placeholder {
  color: #999;
}

.filters {
  display: flex;
  gap: 12px;
  align-items: center;
}

.date-filter {
  display: flex;
  align-items: center;
  gap: 8px;
}

.date-input {
  padding: 10px 14px;
  border: 1px solid #e0e0e0;
  border-radius: 6px;
  font-size: 14px;
  outline: none;
  width: 140px;
}

.date-input:focus {
  border-color: #4169E1;
}

.date-separator {
  color: #999;
}

.status-select {
  padding: 10px 14px;
  border: 1px solid #e0e0e0;
  border-radius: 6px;
  font-size: 14px;
  outline: none;
  cursor: pointer;
  background-color: white;
  min-width: 120px;
}

.status-select:focus {
  border-color: #4169E1;
}

.search-btn {
  padding: 10px 24px;
  background-color: #4169E1;
  color: white;
  border: none;
  border-radius: 6px;
  font-size: 14px;
  font-weight: 500;
  cursor: pointer;
  transition: background-color 0.2s;
}

.search-btn:hover {
  background-color: #3155c4;
}

.search-btn:active {
  background-color: #2845a8;
}
</style>
