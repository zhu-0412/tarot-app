<template>
  <div class="spread-selector">
    <div
      v-for="spread in spreads"
      :key="spread.id"
      class="spread-card"
      :class="{ selected: selected === spread.id }"
      @click="$emit('select', spread.id)"
    >
      <div class="spread-name">{{ spread.name }}</div>
      <div class="spread-desc">{{ spread.description }}</div>
      <div class="spread-preview">
        <div
          v-for="i in spread.card_count"
          :key="i"
          class="mini-card"
        >
          {{ spread.positions[i - 1] }}
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import type { Spread } from '../types/reading'

defineProps<{
  spreads: Spread[]
  selected: string | null
}>()

defineEmits<{
  select: [id: string]
}>()
</script>

<style scoped>
.spread-selector {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
  gap: 16px;
  margin: 20px 0;
}

.spread-card {
  background: rgba(255, 255, 255, 0.1);
  border: 2px solid transparent;
  border-radius: 12px;
  padding: 20px;
  cursor: pointer;
  transition: all 0.3s ease;
}

.spread-card:hover {
  background: rgba(255, 255, 255, 0.15);
  transform: translateY(-2px);
}

.spread-card.selected {
  border-color: #ffd700;
  background: rgba(255, 215, 0, 0.1);
}

.spread-name {
  font-size: 20px;
  font-weight: bold;
  color: #ffd700;
  margin-bottom: 8px;
}

.spread-desc {
  font-size: 14px;
  color: #b0b0d0;
  margin-bottom: 16px;
  line-height: 1.5;
}

.spread-preview {
  display: flex;
  gap: 8px;
  flex-wrap: wrap;
}

.mini-card {
  background: rgba(255, 215, 0, 0.2);
  border: 1px solid rgba(255, 215, 0, 0.3);
  border-radius: 6px;
  padding: 6px 12px;
  font-size: 12px;
  color: #ffd700;
}

@media (max-width: 768px) {
  .spread-selector {
    grid-template-columns: 1fr;
  }
}
</style>
