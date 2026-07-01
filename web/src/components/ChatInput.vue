<template>
  <div class="chat-input">
    <el-input
      v-model="text"
      type="textarea"
      :rows="2"
      placeholder="请输入您的旅行需求，例如：我想去杭州玩3天，预算3000..."
      @keydown.enter="handleKeydown"
    />
    <el-button type="primary" :loading="loading" @click="submit">发送</el-button>
  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue'

const props = defineProps<{ loading: boolean }>()
const emit = defineEmits<{ (e: 'send', text: string): void }>()

const text = ref('')

function handleKeydown(event: KeyboardEvent) {
  if (!event.shiftKey) {
    event.preventDefault()
    submit()
  }
}

function submit() {
  const trimmed = text.value.trim()
  if (!trimmed || props.loading) return
  emit('send', trimmed)
  text.value = ''
}
</script>

<style scoped>
.chat-input {
  display: flex;
  gap: 8px;
  padding: 12px;
  border-top: 1px solid #e4e7ed;
}
</style>
