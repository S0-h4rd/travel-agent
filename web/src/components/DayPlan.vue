<template>
  <el-collapse-item :title="`第 ${day.day} 天 · ${day.theme || '行程安排'}`" :name="day.day">
    <el-timeline>
      <el-timeline-item
        v-for="(activity, index) in day.activities"
        :key="index"
        :timestamp="activity.time"
      >
        <h4>{{ activity.name }}</h4>
        <p>{{ activity.description }}</p>
        <el-tag size="small">{{ activity.type }}</el-tag>
        <span v-if="activity.cost !== undefined">¥{{ activity.cost }}</span>
      </el-timeline-item>
    </el-timeline>
    <div v-if="day.meals?.length" class="section">
      <strong>餐饮：</strong>
      <span v-for="meal in day.meals" :key="meal.type">{{ meal.type }}: {{ meal.recommendation }} </span>
    </div>
    <div v-if="day.transport" class="section"><strong>交通：</strong>{{ day.transport }}</div>
    <div v-if="day.accommodation" class="section"><strong>住宿：</strong>{{ day.accommodation }}</div>
  </el-collapse-item>
</template>

<script setup lang="ts">
import type { DayPlan } from '../api/chat'
defineProps<{ day: DayPlan }>()
</script>

<style scoped>
.section {
  margin-top: 8px;
  font-size: 14px;
}
</style>
