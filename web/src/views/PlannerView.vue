<template>
  <el-container class="planner">
    <el-aside width="420px" class="chat-panel">
      <div class="chat-header">
        <h3>AI 旅游规划师</h3>
        <el-button size="small" @click="store.newConversation">新建对话</el-button>
      </div>
      <div class="messages">
        <ChatMessage
          v-for="(msg, index) in store.messages"
          :key="index"
          :message="msg"
        />
      </div>
      <ChatInput :loading="store.loading" @send="store.sendMessage" />
    </el-aside>
    <el-main class="itinerary-panel">
      <ItineraryCard :itinerary="store.currentItinerary" />
    </el-main>
  </el-container>
</template>

<script setup lang="ts">
import { useChatStore } from '../stores/chat'
import ChatInput from '../components/ChatInput.vue'
import ChatMessage from '../components/ChatMessage.vue'
import ItineraryCard from '../components/ItineraryCard.vue'

const store = useChatStore()
</script>

<style scoped>
.planner {
  height: 100vh;
}
.chat-panel {
  display: flex;
  flex-direction: column;
  border-right: 1px solid #e4e7ed;
}
.chat-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 12px 16px;
  border-bottom: 1px solid #e4e7ed;
}
.messages {
  flex: 1;
  overflow-y: auto;
  padding: 16px;
}
.itinerary-panel {
  padding: 16px;
  background: #f5f7fa;
}
</style>
