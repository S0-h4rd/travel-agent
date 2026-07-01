<template>
  <el-card v-if="itinerary" class="itinerary-card">
    <template #header>
      <div class="header">
        <h2>{{ itinerary.title }}</h2>
        <el-tag type="success">预计 ¥{{ itinerary.total_budget }}</el-tag>
      </div>
    </template>
    <p>目的地：{{ itinerary.destination }}</p>
    <el-collapse v-model="activeDays">
      <DayPlan v-for="day in itinerary.days" :key="day.day" :day="day" />
    </el-collapse>
    <div v-if="itinerary.tips" class="tips">
      <strong>小贴士：</strong>{{ itinerary.tips }}
    </div>
  </el-card>
  <el-empty v-else description="在左侧输入需求，生成您的专属行程" />
</template>

<script setup lang="ts">
import { ref } from 'vue'
import type { Itinerary } from '../api/chat'
import DayPlan from './DayPlan.vue'

defineProps<{ itinerary: Itinerary | null }>()
const activeDays = ref([1])
</script>

<style scoped>
.itinerary-card {
  height: 100%;
  overflow-y: auto;
}
.header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}
.tips {
  margin-top: 16px;
  padding: 12px;
  background: #f0f9ff;
  border-radius: 8px;
}
</style>
