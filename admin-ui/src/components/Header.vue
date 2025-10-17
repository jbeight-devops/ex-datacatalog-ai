<template>
  <header class="header">
    <div class="header-left">
      <div class="logo">
        <div class="logo-icon">🎯</div>
        <h1>AI Chat 관리자</h1>
      </div>
      <nav class="nav">
        <a
          href="#"
          @click.prevent="navigate('monitoring')"
          :class="{ 'nav-item': true, 'active': currentPage === 'monitoring' }"
        >
          대화 모니터링
        </a>
        <a
          href="#"
          @click.prevent="navigate('stats')"
          :class="{ 'nav-item': true, 'active': currentPage === 'stats' }"
        >
          통계
        </a>
        <a
          href="#"
          @click.prevent="navigate('settings')"
          :class="{ 'nav-item': true, 'active': currentPage === 'settings' }"
        >
          설정 관리
        </a>
        <a
          href="#"
          @click.prevent="navigate('users')"
          :class="{ 'nav-item': true, 'active': currentPage === 'users' }"
        >
          사용자 관리
        </a>
        <a
          href="#"
          @click.prevent="navigate('cost')"
          :class="{ 'nav-item': true, 'active': currentPage === 'cost' }"
        >
          비용 관리
        </a>
      </nav>
    </div>
    <div class="header-right">
      <button class="notification-btn">🔔</button>
      <button class="user-btn">👤 관리자</button>
    </div>
  </header>
</template>

<script>
export default {
  name: 'Header',
  props: {
    currentPage: {
      type: String,
      default: 'monitoring'
    }
  },
  emits: ['navigate'],
  setup(props, { emit }) {
    const navigate = (page) => {
      emit('navigate', page)
    }

    return {
      navigate
    }
  }
}
</script>

<style scoped>
.header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  background-color: white;
  padding: 0 24px;
  height: 60px;
  border-bottom: 1px solid #e0e0e0;
}

.header-left {
  display: flex;
  align-items: center;
  gap: 40px;
}

.logo {
  display: flex;
  align-items: center;
  gap: 8px;
}

.logo-icon {
  width: 32px;
  height: 32px;
  background-color: #4169E1;
  border-radius: 8px;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 18px;
}

.logo h1 {
  font-size: 18px;
  font-weight: 600;
  color: #333;
}

.nav {
  display: flex;
  gap: 8px;
}

.nav-item {
  padding: 8px 16px;
  text-decoration: none;
  color: #666;
  font-size: 14px;
  border-radius: 6px;
  transition: all 0.2s;
}

.nav-item:hover {
  background-color: #f5f5f5;
  color: #333;
}

.nav-item.active {
  color: #4169E1;
  background-color: #E8F0FE;
}

.header-right {
  display: flex;
  align-items: center;
  gap: 12px;
}

.notification-btn,
.user-btn {
  padding: 8px 16px;
  border: none;
  background-color: transparent;
  cursor: pointer;
  font-size: 14px;
  border-radius: 6px;
  transition: background-color 0.2s;
}

.notification-btn:hover,
.user-btn:hover {
  background-color: #f5f5f5;
}

.user-btn {
  color: #333;
}
</style>
