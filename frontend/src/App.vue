<script setup lang="ts">
import { onMounted, ref } from 'vue'
import { fetchHealth } from './api/health'

type ConnectionState = 'checking' | 'connected' | 'unavailable'

const connectionState = ref<ConnectionState>('checking')

onMounted(async () => {
  try {
    await fetchHealth()
    connectionState.value = 'connected'
  } catch {
    connectionState.value = 'unavailable'
  }
})
</script>

<template>
  <main>
    <h1>Order Desk</h1>
    <p v-if="connectionState === 'checking'">Checking connection.</p>
    <p v-else-if="connectionState === 'connected'">Backend connected.</p>
    <p v-else>Backend unavailable. The backend cannot be reached.</p>
  </main>
</template>

<style scoped>
main {
  font-family: sans-serif;
  margin: 2rem;
}
</style>
