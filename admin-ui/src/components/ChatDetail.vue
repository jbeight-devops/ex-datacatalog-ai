<template>
  <div class="chat-detail">
    <div class="chat-header">
      <div class="chat-title">
        <h3>대화 상세</h3>
        <button class="close-btn" @click="closeChat">✕</button>
      </div>
      <div class="chat-user-info">
        <div class="user-avatar">👤</div>
        <div class="user-details">
          <div class="user-name">{{ inquiry.username }}</div>
          <div class="user-timestamp">{{ inquiry.timestamp }}</div>
        </div>
        <div
          class="status-badge"
          :class="{
            'status-positive': inquiry.status === '긍정',
            'status-negative': inquiry.status === '부정',
            'status-pending': inquiry.status === '미평가'
          }"
        >
          {{ inquiry.status }}
        </div>
      </div>
    </div>

    <div class="chat-messages">
      <div
        v-for="(message, index) in inquiry.chatHistory"
        :key="index"
        class="message-wrapper"
        :class="{ 'message-user': message.sender === 'user', 'message-bot': message.sender === 'bot' }"
      >
        <div class="message-bubble">
          <p class="message-text">{{ message.text }}</p>
          <span class="message-time">{{ message.time }}</span>
        </div>
        <div v-if="message.sender === 'bot'" class="message-actions">
          <button class="action-btn" title="좋아요">👍</button>
          <button class="action-btn" title="복사">📋</button>
        </div>
      </div>

      <div v-if="inquiry.chatHistory.length === 0" class="empty-chat">
        <p>채팅 내역이 없습니다.</p>
      </div>
    </div>

    <div class="chat-input-container">
      <div class="input-wrapper">
        <input
          v-model="messageInput"
          @keyup.enter="sendMessage"
          type="text"
          placeholder="메시지를 입력하세요..."
          class="chat-input"
        />
        <button @click="sendMessage" class="send-btn">전송</button>
      </div>
    </div>
  </div>
</template>

<script>
import { ref } from 'vue'

export default {
  name: 'ChatDetail',
  props: {
    inquiry: {
      type: Object,
      required: true
    }
  },
  emits: ['close'],
  setup(props, { emit }) {
    const messageInput = ref('')

    const closeChat = () => {
      emit('close')
    }

    const sendMessage = () => {
      if (messageInput.value.trim()) {
        // Handle send message logic here
        console.log('Sending message:', messageInput.value)
        messageInput.value = ''
      }
    }

    return {
      messageInput,
      closeChat,
      sendMessage
    }
  }
}
</script>

<style scoped>
.chat-detail {
  width: 400px;
  background-color: white;
  border-left: 1px solid #e0e0e0;
  display: flex;
  flex-direction: column;
  height: calc(100vh - 60px);
}

.chat-header {
  padding: 20px;
  border-bottom: 1px solid #f0f0f0;
}

.chat-title {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 16px;
}

.chat-title h3 {
  font-size: 18px;
  font-weight: 600;
  color: #333;
}

.close-btn {
  background: none;
  border: none;
  font-size: 20px;
  cursor: pointer;
  color: #999;
  padding: 4px 8px;
  transition: color 0.2s;
}

.close-btn:hover {
  color: #333;
}

.chat-user-info {
  display: flex;
  align-items: center;
  gap: 12px;
}

.user-avatar {
  width: 48px;
  height: 48px;
  border-radius: 50%;
  background-color: #E8F0FE;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 24px;
}

.user-details {
  flex: 1;
}

.user-name {
  font-weight: 600;
  color: #333;
  font-size: 14px;
  margin-bottom: 4px;
}

.user-timestamp {
  font-size: 12px;
  color: #999;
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

.chat-messages {
  flex: 1;
  overflow-y: auto;
  padding: 20px;
  display: flex;
  flex-direction: column;
  gap: 16px;
}

.message-wrapper {
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.message-wrapper.message-user {
  align-items: flex-end;
}

.message-wrapper.message-bot {
  align-items: flex-start;
}

.message-bubble {
  max-width: 80%;
  padding: 12px 16px;
  border-radius: 12px;
  word-wrap: break-word;
}

.message-user .message-bubble {
  background-color: #4169E1;
  color: white;
  border-bottom-right-radius: 4px;
}

.message-bot .message-bubble {
  background-color: #f0f0f0;
  color: #333;
  border-bottom-left-radius: 4px;
}

.message-text {
  font-size: 14px;
  line-height: 1.5;
  margin-bottom: 6px;
}

.message-time {
  font-size: 11px;
  opacity: 0.7;
}

.message-actions {
  display: flex;
  gap: 8px;
  margin-left: 8px;
}

.action-btn {
  background: none;
  border: none;
  cursor: pointer;
  font-size: 14px;
  opacity: 0.6;
  transition: opacity 0.2s;
  padding: 4px;
}

.action-btn:hover {
  opacity: 1;
}

.empty-chat {
  flex: 1;
  display: flex;
  align-items: center;
  justify-content: center;
  color: #999;
  font-size: 14px;
}

.chat-input-container {
  padding: 20px;
  border-top: 1px solid #f0f0f0;
  background-color: white;
}

.input-wrapper {
  display: flex;
  gap: 8px;
}

.chat-input {
  flex: 1;
  padding: 12px 16px;
  border: 1px solid #e0e0e0;
  border-radius: 8px;
  font-size: 14px;
  outline: none;
}

.chat-input:focus {
  border-color: #4169E1;
}

.send-btn {
  padding: 12px 24px;
  background-color: #4169E1;
  color: white;
  border: none;
  border-radius: 8px;
  font-size: 14px;
  font-weight: 500;
  cursor: pointer;
  transition: background-color 0.2s;
}

.send-btn:hover {
  background-color: #3155c4;
}

.send-btn:active {
  background-color: #2845a8;
}

.chat-messages::-webkit-scrollbar {
  width: 6px;
}

.chat-messages::-webkit-scrollbar-track {
  background: #f1f1f1;
}

.chat-messages::-webkit-scrollbar-thumb {
  background: #ccc;
  border-radius: 3px;
}

.chat-messages::-webkit-scrollbar-thumb:hover {
  background: #999;
}

@media (max-width: 768px) {
  .chat-detail {
    position: fixed;
    top: 60px;
    right: 0;
    bottom: 0;
    z-index: 1000;
    box-shadow: -2px 0 8px rgba(0, 0, 0, 0.1);
  }
}
</style>
