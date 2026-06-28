import axios from 'axios'
import type { Spread, ReadingDetail, ReadingListResponse } from '../types/reading'

const api = axios.create({
  baseURL: '/api',
  timeout: 30000,
})

// 获取牌阵列表
export async function getSpreads(): Promise<Spread[]> {
  const response = await api.get('/spreads')
  return response.data
}

// 创建占卜
export async function createReading(data: {
  question: string
  spread_id: string
}): Promise<ReadingDetail> {
  const response = await api.post('/readings', data)
  return response.data
}

// 获取历史记录（分页）
export async function getReadings(params: {
  page?: number
  page_size?: number
}): Promise<ReadingListResponse> {
  const response = await api.get('/readings', { params })
  return response.data
}

// 获取单次占卜详情
export async function getReadingDetail(readingId: string): Promise<ReadingDetail> {
  const response = await api.get(`/readings/${readingId}`)
  return response.data
}
