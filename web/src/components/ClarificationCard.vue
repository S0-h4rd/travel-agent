<template>
  <el-card class="clarification-card" shadow="never">
    <p>{{ content }}</p>
    <el-tag v-for="field in missingFields" :key="field" size="small" type="warning">{{ field }}</el-tag>
  </el-card>
</template>

<script setup lang="ts">
defineProps<{ content: string; missingFields?: string[] }>()
</script>

<style scoped>
.clarification-card {
  background: #fdf6ec;
}
</style>
