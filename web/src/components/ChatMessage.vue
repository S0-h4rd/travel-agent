<template>
  <div :class="['message', message.role]">
    <div class="bubble">
      <p v-if="message.type === 'text'">{{ message.content }}</p>
      <ClarificationCard
        v-else-if="message.type === 'clarification'"
        :content="message.content"
        :missing-fields="message.missingFields"
      />
      <p v-else-if="message.type === 'itinerary'">{{ message.content }}</p>
    </div>
  </div>
</template>

<script setup lang="ts">
import type { ChatMessage } from '../stores/chat'
import ClarificationCard from './ClarificationCard.vue'

defineProps<{ message: ChatMessage }>()
</script>

<style scoped>
.message {
  display: flex;
  margin: 8px 0;
}
.message.user {
  justify-content: flex-end;
}
.message.assistant {
  justify-content: flex-start;
}
.bubble {
  max-width: 70%;
  padding: 10px 14px;
  border-radius: 12px;
  background: #f2f6fc;
}
.message.user .bubble {
  background: #409eff;
  color: white;
}
</style>
