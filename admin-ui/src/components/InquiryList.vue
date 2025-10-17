<template>
  <div class="inquiry-list">
    <div
      v-for="inquiry in paginatedInquiries"
      :key="inquiry.id"
      @click="selectInquiry(inquiry)"
      class="inquiry-item"
      :class="{ selected: selectedId === inquiry.id }"
    >
      <div class="inquiry-header">
        <div class="inquiry-user">
          <span class="username">{{ inquiry.username }}</span>
          <span class="timestamp">{{ inquiry.timestamp }}</span>
        </div>
        <span
          class="status-badge"
          :class="{
            'status-positive': inquiry.status === '긍정',
            'status-negative': inquiry.status === '부정',
            'status-pending': inquiry.status === '미평가'
          }"
        >
          {{ getStatusIcon(inquiry.status) }} {{ inquiry.status }}
        </span>
      </div>
      <p class="inquiry-message">{{ inquiry.message }}</p>
      <div class="inquiry-footer">
        <span class="message-count">{{ inquiry.messageTime }}</span>
      </div>
    </div>

    <div class="pagination">
      <span class="pagination-info">총 {{ totalInquiries }}개 중 {{ startItem }}-{{ endItem }}개 표시</span>
      <div class="pagination-controls">
        <button
          @click="goToPage('prev')"
          :disabled="currentPage === 1"
          class="page-btn"
        >
          이전
        </button>
        <button
          v-for="page in visiblePages"
          :key="page"
          @click="goToPage(page)"
          :class="{ active: currentPage === page }"
          class="page-number"
        >
          {{ page }}
        </button>
        <span v-if="totalPages > 5" class="page-dots">...</span>
        <button
          v-if="totalPages > 5"
          @click="goToPage(totalPages)"
          :class="{ active: currentPage === totalPages }"
          class="page-number"
        >
          {{ totalPages }}
        </button>
        <button
          @click="goToPage('next')"
          :disabled="currentPage === totalPages"
          class="page-btn"
        >
          다음
        </button>
      </div>
    </div>
  </div>
</template>

<script>
import { ref, computed } from 'vue'

export default {
  name: 'InquiryList',
  props: {
    inquiries: {
      type: Array,
      required: true
    },
    currentPage: {
      type: Number,
      default: 1
    },
    totalPages: {
      type: Number,
      default: 1
    }
  },
  emits: ['selectInquiry', 'changePage'],
  setup(props, { emit }) {
    const selectedId = ref(null)
    const itemsPerPage = 5

    const paginatedInquiries = computed(() => {
      const start = (props.currentPage - 1) * itemsPerPage
      const end = start + itemsPerPage
      return props.inquiries.slice(start, end)
    })

    const totalInquiries = computed(() => props.inquiries.length)

    const startItem = computed(() => {
      return (props.currentPage - 1) * itemsPerPage + 1
    })

    const endItem = computed(() => {
      const end = props.currentPage * itemsPerPage
      return end > totalInquiries.value ? totalInquiries.value : end
    })

    const visiblePages = computed(() => {
      const pages = []
      const maxVisible = 3
      let start = Math.max(1, props.currentPage - 1)
      let end = Math.min(props.totalPages, start + maxVisible - 1)

      if (end - start < maxVisible - 1) {
        start = Math.max(1, end - maxVisible + 1)
      }

      for (let i = start; i <= end && i <= 5; i++) {
        pages.push(i)
      }
      return pages
    })

    const selectInquiry = (inquiry) => {
      selectedId.value = inquiry.id
      emit('selectInquiry', inquiry)
    }

    const goToPage = (page) => {
      if (page === 'prev' && props.currentPage > 1) {
        emit('changePage', props.currentPage - 1)
      } else if (page === 'next' && props.currentPage < props.totalPages) {
        emit('changePage', props.currentPage + 1)
      } else if (typeof page === 'number') {
        emit('changePage', page)
      }
    }

    const getStatusIcon = (status) => {
      switch (status) {
        case '긍정':
          return '✓'
        case '부정':
          return '✗'
        case '미평가':
          return '○'
        default:
          return ''
      }
    }

    return {
      selectedId,
      paginatedInquiries,
      totalInquiries,
      startItem,
      endItem,
      visiblePages,
      selectInquiry,
      goToPage,
      getStatusIcon
    }
  }
}
</script>

<style scoped>
.inquiry-list {
  background-color: white;
  border-radius: 12px;
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.1);
  overflow: hidden;
}

.inquiry-item {
  padding: 20px;
  border-bottom: 1px solid #f0f0f0;
  cursor: pointer;
  transition: background-color 0.2s;
}

.inquiry-item:hover {
  background-color: #f8f9fa;
}

.inquiry-item.selected {
  background-color: #E8F0FE;
  border-left: 4px solid #4169E1;
}

.inquiry-item:last-child {
  border-bottom: none;
}

.inquiry-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 12px;
}

.inquiry-user {
  display: flex;
  align-items: center;
  gap: 12px;
}

.username {
  font-weight: 600;
  color: #333;
  font-size: 14px;
}

.timestamp {
  color: #999;
  font-size: 13px;
}

.status-badge {
  padding: 4px 12px;
  border-radius: 12px;
  font-size: 12px;
  font-weight: 500;
}

.status-positive {
  background-color: #E8F5E9;
  color: #2E7D32;
}

.status-negative {
  background-color: #FFEBEE;
  color: #C62828;
}

.status-pending {
  background-color: #F5F5F5;
  color: #666;
}

.inquiry-message {
  color: #555;
  font-size: 14px;
  line-height: 1.5;
  margin-bottom: 12px;
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
}

.inquiry-footer {
  display: flex;
  align-items: center;
  font-size: 13px;
  color: #999;
}

.message-count {
  font-size: 12px;
}

.pagination {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 20px;
  border-top: 1px solid #f0f0f0;
}

.pagination-info {
  font-size: 13px;
  color: #666;
}

.pagination-controls {
  display: flex;
  gap: 8px;
  align-items: center;
}

.page-btn,
.page-number {
  padding: 6px 12px;
  border: 1px solid #e0e0e0;
  background-color: white;
  border-radius: 6px;
  font-size: 13px;
  cursor: pointer;
  transition: all 0.2s;
}

.page-btn:hover:not(:disabled),
.page-number:hover {
  background-color: #f5f5f5;
  border-color: #4169E1;
}

.page-btn:disabled {
  opacity: 0.5;
  cursor: not-allowed;
}

.page-number.active {
  background-color: #4169E1;
  color: white;
  border-color: #4169E1;
}

.page-dots {
  padding: 0 4px;
  color: #999;
}
</style>
