<template>
  <div class="reading-page">
    <div class="container">
      <h1 class="title">开始占卜</h1>

      <div class="form-group">
        <label class="label">请输入你的问题</label>
        <textarea
          v-model="store.question"
          class="textarea"
          placeholder="在这里输入你想问的问题..."
          maxlength="500"
          rows="4"
        ></textarea>
        <div class="char-count">{{ store.question.length }} / 500</div>
      </div>

      <div class="form-group">
        <label class="label">选择牌阵</label>
        <SpreadSelector
          :spreads="store.spreads"
          :selected="store.selectedSpread"
          @select="store.selectedSpread = $event"
        />
      </div>

      <div v-if="store.error" class="error-message">
        {{ store.error }}
      </div>

      <div class="actions">
        <button
          class="submit-btn"
          :disabled="!canSubmit || store.loading"
          @click="handleSubmit"
        >
          {{ store.loading ? '提交中...' : '开始抽牌' }}
        </button>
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
import SpreadSelector from '../components/SpreadSelector.vue'

const router = useRouter()
const store = useReadingStore()

const canSubmit = computed(() => {
  return store.question.trim().length > 0 && store.selectedSpread !== null
})

onMounted(async () => {
  store.clearError()
  if (store.spreads.length === 0) {
    await store.fetchSpreads()
  }
})

async function handleSubmit() {
  const result = await store.createReading()
  if (result) {
    router.push(`/result/${result.reading_id}`)
  }
}
</script>

<style scoped>
.reading-page {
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

.form-group {
  margin-bottom: 30px;
}

.label {
  display: block;
  font-size: 18px;
  margin-bottom: 12px;
  color: #e0e0e0;
}

.textarea {
  width: 100%;
  padding: 16px;
  font-size: 16px;
  background: rgba(255, 255, 255, 0.1);
  border: 1px solid rgba(255, 255, 255, 0.2);
  border-radius: 12px;
  color: #fff;
  resize: vertical;
  transition: border-color 0.3s;
}

.textarea:focus {
  outline: none;
  border-color: #ffd700;
}

.textarea::placeholder {
  color: #808080;
}

.char-count {
  text-align: right;
  font-size: 14px;
  color: #808080;
  margin-top: 8px;
}

.error-message {
  background: rgba(255, 0, 0, 0.2);
  border: 1px solid rgba(255, 0, 0, 0.3);
  border-radius: 8px;
  padding: 12px 16px;
  color: #ff6b6b;
  margin-bottom: 20px;
}

.actions {
  text-align: center;
  margin-top: 40px;
}

.submit-btn {
  padding: 16px 48px;
  font-size: 18px;
  font-weight: bold;
  color: #1a1a2e;
  background: linear-gradient(135deg, #ffd700, #ffaa00);
  border: none;
  border-radius: 50px;
  cursor: pointer;
  transition: transform 0.3s, box-shadow 0.3s, opacity 0.3s;
  box-shadow: 0 4px 15px rgba(255, 215, 0, 0.3);
}

.submit-btn:hover:not(:disabled) {
  transform: translateY(-2px);
  box-shadow: 0 6px 20px rgba(255, 215, 0, 0.5);
}

.submit-btn:disabled {
  opacity: 0.5;
  cursor: not-allowed;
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

  .submit-btn {
    width: 100%;
    padding: 14px 24px;
  }
}
</style>
