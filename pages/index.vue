<script setup lang="ts">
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
  }
]

const router = useRouter()
function onSelect(t: any) {
  // Auswahl → weiter zum Builder, Design per Query/Param übergeben
  router.push({ path: '/builder', query: { design: t.id } })
}
</script>

<template>

  <!-- Galerie -->
  <section class="mt-1">
    <h2 class="text-2xl font-bold tracking-tight mb-2">
      Vorlagen
    </h2>
    <p class="text-gray-600 mb-1">
      Wähle ein Design, das zu dir passt – du kannst es sofort anschauen und für deinen Lebenslauf übernehmen.
    </p>

    <TemplateGallery :items="templates" @select="onSelect" />
  </section>




</template>