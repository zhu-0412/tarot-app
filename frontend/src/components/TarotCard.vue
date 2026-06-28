<template>
  <div class="tarot-card-container">
    <div class="card-wrapper" :class="{ flipped: isFlipped, reversed: card.orientation === '逆位' }">
      <div class="card-front">
        <div class="card-content">
          <div class="card-position">{{ card.position }}</div>
          <div class="card-name">{{ card.name_cn }}</div>
          <div class="card-name-en">{{ card.name_en }}</div>
          <div class="card-orientation" :class="card.orientation === '正位' ? 'upright' : 'reversed'">
            {{ card.orientation }}
          </div>
          <div class="card-meaning">{{ card.meaning }}</div>
        </div>
      </div>
      <div class="card-back">
        <div class="back-pattern">✦</div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import type { CardResult } from '../types/reading'

defineProps<{
  card: CardResult
  isFlipped: boolean
}>()
</script>

<style scoped>
.tarot-card-container {
  perspective: 1000px;
  width: 200px;
  height: 320px;
}

.card-wrapper {
  position: relative;
  width: 100%;
  height: 100%;
  transition: transform 0.6s ease;
  transform-style: preserve-3d;
}

.card-wrapper.flipped {
  transform: rotateY(180deg);
}

.card-wrapper.reversed .card-front .card-content {
  transform: rotate(180deg);
}

.card-front,
.card-back {
  position: absolute;
  width: 100%;
  height: 100%;
  backface-visibility: hidden;
  border-radius: 12px;
  overflow: hidden;
}

.card-front {
  background: linear-gradient(135deg, #2a1a4e, #1a0a3e);
  border: 2px solid #ffd700;
  transform: rotateY(180deg);
}

.card-back {
  background: linear-gradient(135deg, #4a2a8e, #2a1a6e);
  border: 2px solid #9370db;
  display: flex;
  align-items: center;
  justify-content: center;
}

.back-pattern {
  font-size: 60px;
  color: #ffd700;
  opacity: 0.5;
}

.card-content {
  height: 100%;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  padding: 20px;
  transition: transform 0.6s ease;
}

.card-position {
  font-size: 14px;
  color: #b0b0d0;
  margin-bottom: 12px;
}

.card-name {
  font-size: 24px;
  font-weight: bold;
  color: #ffd700;
  margin-bottom: 4px;
}

.card-name-en {
  font-size: 12px;
  color: #9370db;
  margin-bottom: 12px;
}

.card-orientation {
  font-size: 16px;
  font-weight: bold;
  margin-bottom: 16px;
  padding: 4px 12px;
  border-radius: 20px;
}

.card-orientation.upright {
  background: rgba(0, 255, 0, 0.2);
  color: #00ff00;
}

.card-orientation.reversed {
  background: rgba(255, 0, 0, 0.2);
  color: #ff6b6b;
}

.card-meaning {
  font-size: 12px;
  color: #b0b0d0;
  text-align: center;
  line-height: 1.5;
}

@media (max-width: 768px) {
  .tarot-card-container {
    width: 160px;
    height: 260px;
  }

  .card-name {
    font-size: 20px;
  }
}
</style>
