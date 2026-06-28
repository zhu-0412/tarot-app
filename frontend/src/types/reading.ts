export interface Spread {
  id: string
  name: string
  description: string
  positions: string[]
  card_count: number
}

export interface CardResult {
  position: string
  card_id: number
  name_cn: string
  name_en: string
  orientation: '正位' | '逆位'
  meaning: string
}

export interface CardAnalysis {
  position: string
  card: string
  orientation: string
  analysis: string
}

export interface Interpretation {
  summary: string
  card_analysis: CardAnalysis[]
  situation_analysis: string
  advice: string
  reminder: string
}

export interface ReadingDetail {
  reading_id: string
  status: 'processing' | 'completed' | 'failed'
  question: string
  spread: { id: string; name: string }
  cards: CardResult[]
  interpretation: Interpretation | null
  created_at: string
  completed_at?: string
}

export interface ReadingSummary {
  reading_id: string
  question: string
  spread_name: string
  status: 'processing' | 'completed' | 'failed'
  created_at: string
}

export interface ReadingListResponse {
  total: number
  page: number
  page_size: number
  items: ReadingSummary[]
}
