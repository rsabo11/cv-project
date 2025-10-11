<script setup lang="ts">
import { computed, ref } from 'vue'

const templates = [
  {
    id: 'classic',
    title: 'Classic',
    thumb: '/templates/classic.png',
    tags: ['seriös', 'übersichtlich'],
    description: 'Klassisches Layout mit klarer Typografie und sauberer Gliederung.'
  },
  {
    id: 'modern',
    title: 'Modern',
    thumb: '/templates/modern.png',
    tags: ['zweispaltig', 'Akzentfarbe'],
    description: 'Zeitgemäßes, zweispaltiges Layout mit dezenten Akzenten.'
  },
  {
    id: 'minimal',
    title: 'Minimal',
    thumb: '/templates/minimal.png',
    tags: ['einspaltig', 'luftig'],
    description: 'Reduziertes, einspaltiges Layout mit viel Weißraum.'
  },
  {
  id: 'modern2',
  title: 'Modern Plus',
  thumb: '/templates/modern.png', // erstmal das gleiche Bild
  tags: ['zweispaltig', 'Akzentfarbe'],
  description: 'Variante des modernen Layouts.'
}
]

const router = useRouter()
function onSelect(t: any) {
  router.push({ path: '/builder', query: { design: t.id } })
}

/* ---------- Filter-Logik ---------- */

// Alle verfügbaren Tags einmalig aus den Templates sammeln
const allTags = computed<string[]>(() => {
  const s = new Set<string>()
  templates.forEach(t => t.tags?.forEach(tag => s.add(tag)))
  return Array.from(s)
    // optional sortieren:
    .sort((a, b) => a.localeCompare(b, 'de'))
})

// aktiv ausgewählte Tags (Mehrfachauswahl)
const activeTags = ref<string[]>([])

// Ist mindestens 1 Tag aktiv?
const hasActive = computed(() => activeTags.value.length > 0)

// Templates filtern: wenn keine Tags aktiv → alle anzeigen
const filteredTemplates = computed(() => {
  if (!hasActive.value) return templates
  return templates.filter(t =>
    (t.tags || []).some(tag => activeTags.value.includes(tag))
  )
})

function toggleTag(tag: string) {
  const i = activeTags.value.indexOf(tag)
  if (i >= 0) activeTags.value.splice(i, 1)
  else activeTags.value.push(tag)
}

function clearFilters() {
  activeTags.value = []
}
</script>

<template>
  <!-- Galerie / Vorlagen -->
  <section class="mt-1">
    <h2 class="text-2xl font-bold tracking-tight mb-2">Vorlagen</h2>
    <p class="text-gray-600">
      Wähle ein Design, das zu dir passt – du kannst es sofort anschauen und für deinen Lebenslauf übernehmen.
    </p>

    <!-- Filter-Menü -->
    <div class="mt-4 rounded-2xl bg-white ring-1 ring-black/5 shadow-sm p-4">
      <div class="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-3">
        <div class="text-sm text-gray-600">
          <span class="font-medium text-gray-900">Filter:</span>
          <span v-if="!hasActive" class="ml-1">Keine aktiv – alle Vorlagen</span>
          <span v-else class="ml-1">
            {{ filteredTemplates.length }} Ergebnis{{ filteredTemplates.length === 1 ? '' : 'se' }}
          </span>
        </div>

        <div class="flex flex-wrap gap-2">
          <!-- "Alle" -->
          <button
            type="button"
            class="px-3 py-1.5 rounded-lg text-sm ring-1 transition
                   hover:bg-gray-50"
            :class="!hasActive ? 'ring-gray-900 bg-gray-900 text-white hover:bg-gray-800'
                               : 'ring-black/10 text-gray-800'"
            @click="clearFilters">
            Alle
          </button>

          <!-- Tag-Pills -->
          <button
            v-for="tag in allTags"
            :key="tag"
            type="button"
            @click="toggleTag(tag)"
            class="px-3 py-1.5 rounded-lg text-sm ring-1 transition"
            :class="activeTags.includes(tag)
              ? 'ring-gray-900 bg-gray-900 text-white hover:bg-gray-800'
              : 'ring-black/10 text-gray-800 hover:bg-gray-50'">
            {{ tag }}
          </button>
        </div>
      </div>
    </div>

    <!-- Galerie mit gefilterten Items -->
    <TemplateGallery :items="filteredTemplates" @select="onSelect" class="mt-4" />
  </section>
</template>