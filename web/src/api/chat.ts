import axios from 'axios'

const api = axios.create({
  baseURL: '/api/v1',
  headers: {
    'Content-Type': 'application/json',
  },
})

export interface ChatRequest {
  conversation_id?: string
  message: string
}

export interface Itinerary {
  id: string
  title: string
  destination: string
  duration_days?: number
  days: any[]
  total_budget?: number
  tips?: string
}

export interface ChatResponse {
  type: 'clarification' | 'itinerary'
  conversation_id: string
  clarification?: string
  missing_fields?: string[]
  itinerary?: Itinerary
}

export async function sendChat(request: ChatRequest): Promise<ChatResponse> {
  const { data } = await api.post<ChatResponse>('/chat', request)
  return data
}

export async function fetchItineraries(conversationId: string): Promise<Itinerary[]> {
  const { data } = await api.get<Itinerary[]>('/itineraries', {
    params: { conversation_id: conversationId },
  })
  return data
}
