<script setup lang="ts">
type TemplateItem = {
  id: string
  title: string
  thumb: string
  tags?: string[]
  description?: string
}

const props = defineProps<{ item: TemplateItem }>()
const emit = defineEmits<{
  (e: 'select', item: TemplateItem): void
  (e: 'preview', item: TemplateItem): void
}>()
</script>

<template>
  <article
    class="group rounded-2xl bg-white ring-1 ring-black/5 shadow-sm overflow-hidden transition
           hover:shadow-md hover:-translate-y-0.5">
    
    <!-- Bildbereich -->
    <!-- <div class="aspect-[3/4] bg-gray-100 overflow-hidden p-3"> -->
    <div class="aspect-[210/297] bg-gray-100 overflow-hidden p-3">
      <img
        :src="item.thumb"
        :alt="item.title"
        width="700"
        height="1000"
        class="h-full w-full object-contain rounded-lg"
        loading="lazy"
        decoding="async"
      />
    </div>

    <!-- Textbereich -->
    <div class="p-4">
      <h3 class="text-base font-semibold tracking-tight">{{ item.title }}</h3>

      <div v-if="item.tags?.length" class="mt-2 flex flex-wrap gap-1.5">
        <span
          v-for="t in item.tags"
          :key="t"
          class="text-xs rounded-full px-2 py-0.5 ring-1 ring-black/10 text-gray-600"
        >
          {{ t }}
        </span>
      </div>

      <!-- Buttons -->
      <div class="mt-4 grid gap-2">
        <button
          class="inline-flex items-center justify-center rounded-xl px-3.5 py-2 bg-gray-900 text-white hover:bg-gray-800"
          @click="emit('select', item)"
        >
          Design auswählen
        </button>
        <button
          class="inline-flex items-center justify-center rounded-xl px-3.5 py-2 ring-1 ring-black/10 hover:bg-gray-50"
          @click="emit('preview', item)"
        >
          Anschauen
        </button>
      </div>
    </div>
  </article>
</template>