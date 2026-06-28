<template>
  <div class="history-page">
    <div class="container">
      <h1 class="title">历史记录</h1>

      <div v-if="store.loading && store.history.length === 0" class="loading">
        加载中...
      </div>

      <div v-else-if="store.history.length === 0" class="empty">
        <div class="empty-icon">✦</div>
        <div class="empty-text">还没有占卜记录</div>
        <router-link to="/reading" class="start-btn">开始占卜</router-link>
      </div>

      <div v-else class="history-list">
        <div
          v-for="item in store.history"
          :key="item.reading_id"
          class="history-item"
          @click="goToDetail(item.reading_id)"
        >
          <div class="item-header">
            <div class="item-question">{{ item.question }}</div>
            <div class="item-status" :class="item.status">
              {{ getStatusText(item.status) }}
            </div>
          </div>
          <div class="item-meta">
            <span class="item-spread">{{ item.spread_name }}</span>
            <span class="item-time">{{ formatTime(item.created_at) }}</span>
          </div>
        </div>

        <div v-if="hasMore" class="load-more">
          <button
            class="load-more-btn"
            :disabled="store.loading"
            @click="loadMore"
          >
            {{ store.loading ? '加载中...' : '加载更多' }}
          </button>
        </div>
      </div>

      <div class="actions">
        <router-link to="/" class="btn btn-secondary">返回首页</router-link>
      </div>

      <div class="disclaimer">
        本产品内容仅用于娱乐和自我反思，不构成医疗、心理、法律、投资或其他专业建议。
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { computed, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { useReadingStore } from '../stores/reading'

const router = useRouter()
const store = useReadingStore()

const currentPage = computed(() => Math.ceil(store.history.length / 20))
const hasMore = computed(() => store.history.length < store.historyTotal)

onMounted(async () => {
  await store.fetchHistory(1)
})

function getStatusText(status: string) {
  const statusMap: Record<string, string> = {
    processing: '解读中',
    completed: '已完成',
    failed: '失败',
  }
  return statusMap[status] || status
}

function formatTime(dateStr: string) {
  const date = new Date(dateStr)
  const now = new Date()
  const diff = now.getTime() - date.getTime()

  const minutes = Math.floor(diff / 60000)
  const hours = Math.floor(diff / 3600000)
  const days = Math.floor(diff / 86400000)

  if (minutes < 1) return '刚刚'
  if (minutes < 60) return `${minutes} 分钟前`
  if (hours < 24) return `${hours} 小时前`
  if (days < 30) return `${days} 天前`

  return date.toLocaleDateString('zh-CN')
}

function goToDetail(readingId: string) {
  router.push(`/result/${readingId}`)
}

async function loadMore() {
  await store.fetchHistory(currentPage.value + 1)
}
</script>

<style scoped>
.history-page {
  min-height: 100vh;
  padding: 40px 20px;
}

.container {
  max-width: 800px;
  margin: 0 auto;
}

.title {
  font-size: 36px;
  text-align: center;
  margin-bottom: 40px;
  color: #ffd700;
}

.loading {
  text-align: center;
  font-size: 18px;
  color: #b0b0d0;
  padding: 60px 0;
}

.empty {
  text-align: center;
  padding: 60px 0;
}

.empty-icon {
  font-size: 60px;
  color: #ffd700;
  margin-bottom: 20px;
}

.empty-text {
  font-size: 18px;
  color: #b0b0d0;
  margin-bottom: 30px;
}

.start-btn {
  display: inline-block;
  padding: 12px 32px;
  font-size: 16px;
  color: #1a1a2e;
  background: linear-gradient(135deg, #ffd700, #ffaa00);
  border-radius: 8px;
  text-decoration: none;
  transition: transform 0.3s;
}

.start-btn:hover {
  transform: translateY(-2px);
}

.history-list {
  margin-bottom: 30px;
}

.history-item {
  background: rgba(255, 255, 255, 0.1);
  border-radius: 12px;
  padding: 20px;
  margin-bottom: 12px;
  cursor: pointer;
  transition: all 0.3s;
}

.history-item:hover {
  background: rgba(255, 255, 255, 0.15);
  transform: translateX(4px);
}

.item-header {
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  margin-bottom: 12px;
}

.item-question {
  font-size: 16px;
  color: #fff;
  flex: 1;
  margin-right: 12px;
}

.item-status {
  font-size: 12px;
  padding: 4px 8px;
  border-radius: 4px;
  white-space: nowrap;
}

.item-status.processing {
  background: rgba(255, 165, 0, 0.2);
  color: #ffa500;
}

.item-status.completed {
  background: rgba(0, 255, 0, 0.2);
  color: #00ff00;
}

.item-status.failed {
  background: rgba(255, 0, 0, 0.2);
  color: #ff6b6b;
}

.item-meta {
  display: flex;
  justify-content: space-between;
  font-size: 14px;
  color: #b0b0d0;
}

.load-more {
  text-align: center;
  margin-top: 20px;
}

.load-more-btn {
  padding: 12px 32px;
  font-size: 16px;
  background: transparent;
  color: #ffd700;
  border: 1px solid #ffd700;
  border-radius: 8px;
  cursor: pointer;
  transition: all 0.3s;
}

.load-more-btn:hover:not(:disabled) {
  background: rgba(255, 215, 0, 0.1);
}

.load-more-btn:disabled {
  opacity: 0.5;
  cursor: not-allowed;
}

.actions {
  text-align: center;
  margin-top: 40px;
}

.btn {
  padding: 12px 32px;
  font-size: 16px;
  border-radius: 8px;
  cursor: pointer;
  text-decoration: none;
  transition: all 0.3s;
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
  margin-top: 60px;
  line-height: 1.5;
}

@media (max-width: 768px) {
  .title {
    font-size: 28px;
  }

  .item-header {
    flex-direction: column;
  }

  .item-status {
    margin-top: 8px;
  }
}
</style>
