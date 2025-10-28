<script setup lang="ts">
type TemplateItem = {
  id: string
  title: string
  thumb: string
  tags?: string[]
  description?: string
}
const props = defineProps<{ items: TemplateItem[] }>()
const emit = defineEmits<{ (e: 'select', item: TemplateItem): void }>()

import { ref } from 'vue'
const preview = ref<TemplateItem | null>(null)
function close() { preview.value = null }
</script>

<template>


  <section class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-1 items-stretch">
    <TemplateCard v-for="it in items" :key="it.id" :item="it" @select="emit('select', it)" @preview="preview = it"
      class="h-full max-w-sm w-full mx-auto scale-75 sm:scale-80" />
  </section>




  <div v-if="preview" class="fixed inset-0 z-50 flex items-center justify-center">
    <div class="absolute inset-0 bg-black/30" @click="close" />
    <div
      class="relative z-10 max-h-[90vh] w-[min(80vw,640px)] bg-white shadow-xl ring-1 ring-black/5 rounded-2xl overflow-hidden flex flex-col">

      <!-- Scrollbarer Bereich -->
      <div class="flex-1 overflow-y-auto">
        <div class="aspect-[210/297] bg-gray-100">
          <img :src="preview!.thumb" :alt="preview!.title" class="h-full w-full object-contain" />
        </div>
      </div>

      <!-- Fixierter unterer Bereich (bleibt immer sichtbar und abgerundet) -->
      <div
        class="sticky bottom-0 bg-white border-t border-gray-200 p-5 rounded-b-2xl shadow-[0_-2px_8px_rgba(0,0,0,0.05)]">
        <h3 class="text-base font-semibold tracking-tight">{{ preview!.title }}</h3>
        <p class="mt-1 text-sm text-gray-600">
          {{ preview!.description || 'Klassisches Layout mit klarer Typografie und sauberer Gliederung.' }}
        </p>
        <div class="mt-4 flex flex-wrap gap-2">
          <button
            class="rounded-xl px-4 py-2 bg-gray-900 text-white hover:bg-gray-800 whitespace-nowrap text-sm flex-shrink-0 w-full sm:w-auto"
            @click="$emit('select', preview!); close()">
            Dieses Design nutzen
          </button>
          <button
            class="rounded-xl px-4 py-2 ring-1 ring-black/10 hover:bg-gray-50 whitespace-nowrap text-sm flex-shrink-0 w-full sm:w-auto"
            @click="close">
            Schließen
          </button>
        </div>
      </div>
    </div>
  </div>


  <!-- Alte Version mit Vollbild vom A4 Lebenslauf ohne scrollen. -->

  <!-- <div v-if="preview" class="fixed inset-0 z-50 flex items-center justify-center">

    <div class="absolute inset-0 bg-black/30" @click="close" />
    <div class="relative z-10 w-[min(50vw,440px)] rounded-2xl bg-white shadow-xl ring-1 ring-black/5">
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
  </div> -->











</template>