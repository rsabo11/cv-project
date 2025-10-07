<script setup lang="ts">
import { ref, onMounted, onBeforeUnmount } from 'vue'

// A4 @ ~96dpi (px). Du kannst das leicht anpassen, das Seitenverhältnis bleibt A4.
const BASE_W = 794
const BASE_H = 1123

const container = ref<HTMLDivElement|null>(null)
const scale = ref(1)

let ro: ResizeObserver | null = null

const recalc = () => {
  if (!container.value) return
  const cw = container.value.clientWidth
  const ch = container.value.clientHeight
  // skaliere so, dass A4 komplett reinpasst
  scale.value = Math.min(cw / BASE_W, ch / BASE_H)
}

onMounted(() => {
  recalc()
  ro = new ResizeObserver(recalc)
  ro.observe(container.value!)
})

onBeforeUnmount(() => {
  ro?.disconnect()
})
</script>

<template>
  <!-- Äußere Box: gib ihr Höhe/Breite von außen (z.B. h-[75vh] w-full) -->
  <div ref="container" class="relative overflow-hidden">
    <!-- Gerenderte A4-Seite (skaliert) -->
    <div
      class="relative"
      :style="{
        width: BASE_W + 'px',
        height: BASE_H + 'px',
        transform: `scale(${scale})`,
        transformOrigin: 'top left'
      }"
    >
      <!-- Rahmen/Shadow direkt um die Seite -->
      <div class="h-full w-full bg-white rounded-xl ring-1 ring-black/10 shadow-sm overflow-hidden">
        <!-- Inhalt kommt hier rein -->
        <slot />
      </div>
    </div>

    <!-- Platzhalter, damit der Container die skalierten Maße ‚reserviert‘ -->
    <div
      aria-hidden="true"
      :style="{
        width: (BASE_W * scale) + 'px',
        height: (BASE_H * scale) + 'px'
      }"
    />
  </div>
</template>