<script setup lang="ts">
type TemplateItem = {
  id: string
  title: string
  thumb: string
  tags?: string[]
  description?: string
}
const props = defineProps<{ items: TemplateItem[] }>()
const emit = defineEmits<{ (e:'select', item:TemplateItem):void }>()

import { ref } from 'vue'
const preview = ref<TemplateItem | null>(null)
function close(){ preview.value = null }
</script>

<template>
  <!-- kompakteres Grid -->

  
  <section
    class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-1 items-stretch"
  >
    <TemplateCard
      v-for="it in items" :key="it.id" :item="it"
      @select="emit('select', it)"
      @preview="preview = it"
      class="h-full max-w-sm w-full mx-auto scale-75 sm:scale-80"
    />
  </section>


  <!-- Modal unverändert (optional anpassen) -->
  <div v-if="preview" class="fixed inset-0 z-50 flex items-center justify-center">
    <div class="absolute inset-0 bg-black/30" @click="close" />
    <div class="relative z-10 w-[min(90vw,720px)] rounded-2xl bg-white shadow-xl ring-1 ring-black/5">
      <div class="aspect-[210/297] bg-gray-100 rounded-t-2xl overflow-hidden">
        <img :src="preview!.thumb" :alt="preview!.title" class="h-full w-full object-cover" />
      </div>
      <div class="p-5">
        <h3 class="text-lg font-semibold tracking-tight">{{ preview!.title }}</h3>
        <p class="mt-2 text-sm text-gray-600">
          {{ preview!.description || 'Schlankes, bewerbungsfreundliches Layout.' }}
        </p>
        <div class="mt-4 flex gap-2">
          <button class="rounded-xl px-3.5 py-2 bg-gray-900 text-white hover:bg-gray-800"
                  @click="$emit('select', preview!); close()">
            Dieses Design nutzen
          </button>
          <button class="rounded-xl px-3.5 py-2 ring-1 ring-black/10 hover:bg-gray-50" @click="close">
            Schließen
          </button>
        </div>
      </div>
    </div>
  </div>
</template>