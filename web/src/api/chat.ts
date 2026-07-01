import axios from 'axios'

const api = axios.create({
  baseURL: '/api/v1',
  headers: {
    'Content-Type': 'application/json',
  },
})

export interface Activity {
  time: string
  name: string
  type: string
  description?: string
  cost?: number
}

export interface Meal {
  type: string
  recommendation?: string
  cuisine?: string
  cost?: number
}

export interface DayPlan {
  day: number
  theme?: string
  activities: Activity[]
  meals?: Meal[]
  transport?: string
  accommodation?: string
}

export interface ChatRequest {
  conversation_id?: string
  message: string
}

export interface Itinerary {
  id: string
  title: string
  destination: string
  duration_days?: number
  days: DayPlan[]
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
