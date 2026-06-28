import { defineStore } from 'pinia'
import { ref } from 'vue'
import type { ReadingDetail, ReadingSummary, Spread } from '../types/reading'
import * as api from '../api/reading'

export const useReadingStore = defineStore('reading', () => {
  const question = ref('')
  const selectedSpread = ref<string | null>(null)
  const currentReading = ref<ReadingDetail | null>(null)
  const spreads = ref<Spread[]>([])
  const history = ref<ReadingSummary[]>([])
  const historyTotal = ref(0)
  const loading = ref(false)
  const error = ref<string | null>(null)

  async function fetchSpreads() {
    try {
      spreads.value = await api.getSpreads()
    } catch (e) {
      error.value = '获取牌阵列表失败'
      console.error(e)
    }
  }

  async function createReading() {
    if (!question.value || !selectedSpread.value) {
      error.value = '请输入问题并选择牌阵'
      return
    }

    loading.value = true
    error.value = null

    try {
      const result = await api.createReading({
        question: question.value,
        spread_id: selectedSpread.value,
      })
      currentReading.value = result
      return result
    } catch (e: any) {
      if (e.response?.data?.error) {
        error.value = e.response.data.error.message
      } else {
        error.value = '创建占卜失败，请稍后再试'
      }
      console.error(e)
      return null
    } finally {
      loading.value = false
    }
  }

  async function fetchReadingDetail(readingId: string) {
    loading.value = true
    error.value = null

    try {
      const result = await api.getReadingDetail(readingId)
      currentReading.value = result
      return result
    } catch (e: any) {
      if (e.response?.data?.error) {
        error.value = e.response.data.error.message
      } else {
        error.value = '获取占卜详情失败'
      }
      console.error(e)
      return null
    } finally {
      loading.value = false
    }
  }

  async function fetchHistory(page = 1, pageSize = 20) {
    loading.value = true
    error.value = null

    try {
      const result = await api.getReadings({ page, page_size: pageSize })
      history.value = result.items
      historyTotal.value = result.total
      return result
    } catch (e: any) {
      error.value = '获取历史记录失败'
      console.error(e)
      return null
    } finally {
      loading.value = false
    }
  }

  function clearError() {
    error.value = null
  }

  function reset() {
    question.value = ''
    selectedSpread.value = null
    currentReading.value = null
    error.value = null
  }

  return {
    question,
    selectedSpread,
    currentReading,
    spreads,
    history,
    historyTotal,
    loading,
    error,
    fetchSpreads,
    createReading,
    fetchReadingDetail,
    fetchHistory,
    clearError,
    reset,
  }
})
