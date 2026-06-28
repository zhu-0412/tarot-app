<template>
  <div class="result-page">
    <div class="container">
      <div v-if="store.loading && !store.currentReading" class="loading">
        加载中...
      </div>

      <div v-else-if="store.currentReading" class="content">
        <h1 class="title">占卜结果</h1>

        <div class="question-box">
          <div class="label">你的问题</div>
          <div class="question">{{ store.currentReading.question }}</div>
        </div>

        <div class="spread-info">
          牌阵：{{ store.currentReading.spread.name }}
        </div>

        <div class="cards-grid">
          <TarotCard
            v-for="(card, index) in store.currentReading.cards"
            :key="card.card_id"
            :card="card"
            :is-flipped="flippedCards[index]"
          />
        </div>

        <div v-if="store.currentReading.status === 'processing'" class="ai-loading">
          <div class="loading-spinner"></div>
          <div class="loading-text">AI 正在解读中...</div>
        </div>

        <div v-if="store.currentReading.interpretation" class="interpretation">
          <h2 class="section-title">整体总结</h2>
          <p class="summary">{{ store.currentReading.interpretation.summary }}</p>

          <h2 class="section-title">逐牌分析</h2>
          <div
            v-for="analysis in store.currentReading.interpretation.card_analysis"
            :key="analysis.position"
            class="card-analysis"
          >
            <div class="analysis-header">
              <span class="analysis-position">{{ analysis.position }}</span>
              <span class="analysis-card">{{ analysis.card }}</span>
              <span class="analysis-orientation">{{ analysis.orientation }}</span>
            </div>
            <p class="analysis-text">{{ analysis.analysis }}</p>
          </div>

          <h2 class="section-title">综合分析</h2>
          <p class="situation">{{ store.currentReading.interpretation.situation_analysis }}</p>

          <h2 class="section-title">建议</h2>
          <p class="advice">{{ store.currentReading.interpretation.advice }}</p>

          <div class="reminder">
            {{ store.currentReading.interpretation.reminder }}
          </div>
        </div>

        <div class="actions">
          <router-link to="/" class="btn btn-secondary">返回首页</router-link>
          <button class="btn btn-primary" @click="handleRetry">再来一次</button>
          <router-link to="/history" class="btn btn-secondary">查看历史</router-link>
        </div>

        <div class="disclaimer">
          本产品内容仅用于娱乐和自我反思，不构成医疗、心理、法律、投资或其他专业建议。
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted, onUnmounted } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { useReadingStore } from '../stores/reading'
import TarotCard from '../components/TarotCard.vue'

const route = useRoute()
const router = useRouter()
const store = useReadingStore()

const flippedCards = ref<boolean[]>([])
let pollInterval: number | null = null

onMounted(async () => {
  const readingId = route.params.id as string
  await store.fetchReadingDetail(readingId)

  // Flip cards with delay
  if (store.currentReading) {
    flippedCards.value = store.currentReading.cards.map(() => false)
    store.currentReading.cards.forEach((_, index) => {
      setTimeout(() => {
        flippedCards.value[index] = true
      }, 300 * (index + 1))
    })

    // Start polling if still processing
    if (store.currentReading.status === 'processing') {
      startPolling(readingId)
    }
  }
})

onUnmounted(() => {
  stopPolling()
})

function startPolling(readingId: string) {
  pollInterval = window.setInterval(async () => {
    const result = await store.fetchReadingDetail(readingId)
    if (result && result.status !== 'processing') {
      stopPolling()
    }
  }, 3000)
}

function stopPolling() {
  if (pollInterval) {
    clearInterval(pollInterval)
    pollInterval = null
  }
}

function handleRetry() {
  router.push('/reading')
}
</script>

<style scoped>
.result-page {
  min-height: 100vh;
  padding: 40px 20px;
}

.container {
  max-width: 900px;
  margin: 0 auto;
}

.loading {
  text-align: center;
  font-size: 18px;
  color: #b0b0d0;
  padding: 100px 0;
}

.title {
  font-size: 36px;
  text-align: center;
  margin-bottom: 30px;
  color: #ffd700;
}

.question-box {
  background: rgba(255, 255, 255, 0.1);
  border-radius: 12px;
  padding: 20px;
  margin-bottom: 20px;
}

.label {
  font-size: 14px;
  color: #b0b0d0;
  margin-bottom: 8px;
}

.question {
  font-size: 18px;
  color: #fff;
  line-height: 1.5;
}

.spread-info {
  text-align: center;
  font-size: 16px;
  color: #9370db;
  margin-bottom: 30px;
}

.cards-grid {
  display: flex;
  justify-content: center;
  gap: 20px;
  flex-wrap: wrap;
  margin-bottom: 40px;
}

.ai-loading {
  text-align: center;
  padding: 40px 0;
}

.loading-spinner {
  width: 40px;
  height: 40px;
  border: 3px solid rgba(255, 215, 0, 0.3);
  border-top-color: #ffd700;
  border-radius: 50%;
  animation: spin 1s linear infinite;
  margin: 0 auto 16px;
}

.loading-text {
  font-size: 16px;
  color: #b0b0d0;
}

@keyframes spin {
  to {
    transform: rotate(360deg);
  }
}

.interpretation {
  background: rgba(255, 255, 255, 0.05);
  border-radius: 12px;
  padding: 30px;
  margin-bottom: 30px;
}

.section-title {
  font-size: 20px;
  color: #ffd700;
  margin-bottom: 16px;
  margin-top: 24px;
}

.section-title:first-child {
  margin-top: 0;
}

.summary,
.situation,
.advice {
  font-size: 16px;
  color: #e0e0e0;
  line-height: 1.8;
  margin-bottom: 16px;
}

.card-analysis {
  background: rgba(255, 255, 255, 0.05);
  border-radius: 8px;
  padding: 16px;
  margin-bottom: 12px;
}

.analysis-header {
  display: flex;
  gap: 12px;
  align-items: center;
  margin-bottom: 8px;
}

.analysis-position {
  font-size: 14px;
  color: #b0b0d0;
}

.analysis-card {
  font-size: 16px;
  font-weight: bold;
  color: #ffd700;
}

.analysis-orientation {
  font-size: 14px;
  color: #9370db;
}

.analysis-text {
  font-size: 14px;
  color: #e0e0e0;
  line-height: 1.6;
}

.reminder {
  font-size: 14px;
  color: #808080;
  text-align: center;
  margin-top: 30px;
  padding-top: 20px;
  border-top: 1px solid rgba(255, 255, 255, 0.1);
}

.actions {
  display: flex;
  justify-content: center;
  gap: 16px;
  flex-wrap: wrap;
  margin-bottom: 40px;
}

.btn {
  padding: 12px 32px;
  font-size: 16px;
  border-radius: 8px;
  cursor: pointer;
  text-decoration: none;
  transition: all 0.3s;
}

.btn-primary {
  background: linear-gradient(135deg, #ffd700, #ffaa00);
  color: #1a1a2e;
  border: none;
  font-weight: bold;
}

.btn-primary:hover {
  transform: translateY(-2px);
  box-shadow: 0 4px 15px rgba(255, 215, 0, 0.3);
}

.btn-secondary {
  background: transparent;
  color: #ffd700;
  border: 1px solid #ffd700;
}

.btn-secondary:hover {
  background: rgba(255, 215, 0, 0.1);
}

.disclaimer {
  text-align: center;
  font-size: 12px;
  color: #808080;
  line-height: 1.5;
}

@media (max-width: 768px) {
  .title {
    font-size: 28px;
  }

  .cards-grid {
    gap: 12px;
  }

  .actions {
    flex-direction: column;
    align-items: center;
  }

  .btn {
    width: 100%;
    max-width: 300px;
    text-align: center;
  }
}
</style>
