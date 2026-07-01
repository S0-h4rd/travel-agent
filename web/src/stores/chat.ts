import { defineStore } from 'pinia'
import { ref } from 'vue'
import axios from 'axios'
import { sendChat } from '../api/chat'
import type { Itinerary, ChatResponse } from '../api/chat'

export interface ChatMessage {
  role: 'user' | 'assistant'
  content: string
  type?: 'text' | 'itinerary' | 'clarification'
  missingFields?: string[]
}

export const useChatStore = defineStore('chat', () => {
  const conversationId = ref<string | undefined>()
  const messages = ref<ChatMessage[]>([])
  const currentItinerary = ref<Itinerary | null>(null)
  const loading = ref(false)

  async function sendMessage(text: string) {
    loading.value = true
    messages.value.push({ role: 'user', content: text, type: 'text' })
    try {
      const response: ChatResponse = await sendChat({
        conversation_id: conversationId.value,
        message: text,
      })
      conversationId.value = response.conversation_id

      if (response.type === 'clarification') {
        messages.value.push({
          role: 'assistant',
          content: response.clarification || '',
          type: 'clarification',
          missingFields: response.missing_fields,
        })
      } else if (response.type === 'itinerary' && response.itinerary) {
        currentItinerary.value = response.itinerary
        messages.value.push({
          role: 'assistant',
          content: `已为您生成「${response.itinerary.title}」，请在右侧查看。`,
          type: 'itinerary',
        })
      }
    } catch (err) {
      let message = '请求失败，请稍后重试'
      if (axios.isAxiosError(err)) {
        const detail = err.response?.data?.detail
        message = typeof detail === 'string' ? detail : (err.message || message)
      } else if (err instanceof Error) {
        message = err.message
      }
      messages.value.push({
        role: 'assistant',
        content: message,
        type: 'text',
      })
    } finally {
      loading.value = false
    }
  }

  function newConversation() {
    conversationId.value = undefined
    messages.value = []
    currentItinerary.value = null
  }

  return {
    conversationId,
    messages,
    currentItinerary,
    loading,
    sendMessage,
    newConversation,
  }
})
