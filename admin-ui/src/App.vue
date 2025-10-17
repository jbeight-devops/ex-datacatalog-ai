<template>
  <div class="app">
    <Header @navigate="handleNavigate" :currentPage="currentPageName" />
    <div class="dashboard-container">
      <!-- 대화 모니터링 페이지 -->
      <div v-if="currentPageName === 'monitoring'" class="main-content">
        <StatsCards :stats="stats" />
        <SearchFilter
          @search="handleSearch"
          @filter="handleFilter"
        />
        <InquiryList
          :inquiries="filteredInquiries"
          :currentPage="currentPage"
          :totalPages="totalPages"
          @selectInquiry="handleSelectInquiry"
          @changePage="handlePageChange"
        />
      </div>

      <!-- 통계 분석 페이지 -->
      <div v-if="currentPageName === 'stats'" class="main-content full-width">
        <StatsAnalysis />
      </div>

      <!-- 설정 관리 페이지 -->
      <div v-if="currentPageName === 'settings'" class="main-content full-width">
        <div class="placeholder-page">
          <h2>설정 관리</h2>
          <p>설정 관리 페이지 준비 중입니다.</p>
        </div>
      </div>

      <!-- 사용자 관리 페이지 -->
      <div v-if="currentPageName === 'users'" class="main-content full-width">
        <div class="placeholder-page">
          <h2>사용자 관리</h2>
          <p>사용자 관리 페이지 준비 중입니다.</p>
        </div>
      </div>

      <!-- 비용 관리 페이지 -->
      <div v-if="currentPageName === 'cost'" class="main-content full-width">
        <CostManagement />
      </div>

      <ChatDetail
        v-if="selectedInquiry && currentPageName === 'monitoring'"
        :inquiry="selectedInquiry"
      />
    </div>
  </div>
</template>

<script>
import { ref, computed } from 'vue'
import Header from './components/Header.vue'
import StatsCards from './components/StatsCards.vue'
import SearchFilter from './components/SearchFilter.vue'
import InquiryList from './components/InquiryList.vue'
import ChatDetail from './components/ChatDetail.vue'
import StatsAnalysis from './components/StatsAnalysis.vue'
import CostManagement from './components/CostManagement.vue'

export default {
  name: 'App',
  components: {
    Header,
    StatsCards,
    SearchFilter,
    InquiryList,
    ChatDetail,
    StatsAnalysis,
    CostManagement
  },
  setup() {
    const currentPageName = ref('monitoring')
    const stats = ref({
      total: 1247,
      positive: 892,
      negative: 156,
      pending: 199
    })

    const inquiries = ref([
      {
        id: 1,
        username: 'user_kim_2024',
        timestamp: '2024-10-17 14:32',
        status: '긍정',
        message: '안녕하세요, 제품 배송 관련해서 문의드리고 싶은데요, 언제쯤 도착할 수 있을까요?',
        messageTime: '메시지 8개',
        progress: '응답률 100%',
        chatHistory: [
          { sender: 'user', text: '안녕하세요, 제품 배송 관련해서 문의드리고 싶은데요?', time: '14:32' },
          { sender: 'bot', text: '안녕하세요! 배송 문의에 대해 도움을 드리겠습니다. 주문번호를 알려주시면 정확한 배송 상태를 확인해서 알려드릴 수 있어요.', time: '14:32' },
          { sender: 'user', text: '주문번호는 ORD-2024-1017-001 입니다.', time: '14:33' },
          { sender: 'bot', text: '주문번호 ORD-2024-1017-001을 확인했습니다. 현재 상품이 배송 중이며, 내일 오후에 도착 예정입니다. 배송 추적은 다음 링크에서 확인하실 수 있어요.', time: '14:33' },
          { sender: 'user', text: '감사합니다! 추가 배송 시간을 변경할 수 있나요?', time: '14:34' }
        ]
      },
      {
        id: 2,
        username: 'user_park_567',
        timestamp: '2024-10-17 13:45',
        status: '부정',
        message: '코끼리를 냉장고에 넣으려면, 냉장고 문을 열고, 코끼리를 넣고, 냉장고 문을 닫으세요.',
        messageTime: '메시지 12개',
        progress: '응답률 83%',
        chatHistory: [
        { sender: 'user', text: '코끼리를 냉장고에 넣고 싶습니다.', time: '13:43' },
          { sender: 'bot', text: '코끼리를 냉장고에 넣으려면, 냉장고 문을 열고, 코끼리를 넣고, 냉장고 문을 닫으세요.', time: '13:44' },
          { sender: 'user', text: '더 참신한 방법은 없나요?', time: '13:45' }
        ]
      },
      {
        id: 3,
        username: 'user_lee_890',
        timestamp: '2024-10-17 12:18',
        status: '미평가',
        message: '회원가입 절차에 대해 알고 싶습니다. 어떤 정보가 필요한가요?',
        messageTime: '메시지 5개',
        progress: '응답률 100%',
        chatHistory: []
      },
      {
        id: 4,
        username: 'user_choi_123',
        timestamp: '2024-10-17 11:52',
        status: '긍정',
        message: '제품 사용법에 대해 자세히 설명해주시니 감사합니다. 매우 도움이 되었어요!',
        messageTime: '메시지 15개',
        progress: '응답률 93%',
        chatHistory: []
      },
      {
        id: 5,
        username: 'user_jung_456',
        timestamp: '2024-10-17 10:30',
        status: '미평가',
        message: '기존 주문내과 연결주실 수 있나요? 시스템 오류가 발생했습니다.',
        messageTime: '메시지 7개',
        progress: '응답률 71%',
        chatHistory: []
      }
    ])

    const selectedInquiry = ref(null)
    const currentPage = ref(1)
    const itemsPerPage = 5
    const searchQuery = ref('')
    const filterStatus = ref('all')

    const filteredInquiries = computed(() => {
      let result = inquiries.value

      if (searchQuery.value) {
        result = result.filter(inquiry =>
          inquiry.username.toLowerCase().includes(searchQuery.value.toLowerCase()) ||
          inquiry.message.toLowerCase().includes(searchQuery.value.toLowerCase())
        )
      }

      if (filterStatus.value !== 'all') {
        result = result.filter(inquiry => inquiry.status === filterStatus.value)
      }

      return result
    })

    const totalPages = computed(() => {
      return Math.ceil(filteredInquiries.value.length / itemsPerPage)
    })

    const handleSearch = (query) => {
      searchQuery.value = query
      currentPage.value = 1
    }

    const handleFilter = (filters) => {
      filterStatus.value = filters.status
      currentPage.value = 1
    }

    const handleSelectInquiry = (inquiry) => {
      selectedInquiry.value = inquiry
    }

    const handlePageChange = (page) => {
      currentPage.value = page
    }

    const handleNavigate = (pageName) => {
      currentPageName.value = pageName
      selectedInquiry.value = null
    }

    return {
      currentPageName,
      stats,
      inquiries,
      filteredInquiries,
      selectedInquiry,
      currentPage,
      totalPages,
      handleSearch,
      handleFilter,
      handleSelectInquiry,
      handlePageChange,
      handleNavigate
    }
  }
}
</script>

<style scoped>
.app {
  min-height: 100vh;
  background-color: #f5f5f5;
}

.dashboard-container {
  display: flex;
  min-height: calc(100vh - 60px);
}

.main-content {
  flex: 1;
  padding: 20px;
  overflow-y: auto;
}

.main-content.full-width {
  width: 100%;
}

.placeholder-page {
  background: white;
  padding: 60px 40px;
  border-radius: 12px;
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.1);
  text-align: center;
}

.placeholder-page h2 {
  font-size: 24px;
  font-weight: 600;
  color: #333;
  margin-bottom: 12px;
}

.placeholder-page p {
  color: #666;
  font-size: 16px;
}
</style>
