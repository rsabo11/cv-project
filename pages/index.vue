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
  <!-- <section class="bg-white rounded-2xl shadow-sm ring-1 ring-black/5 p-6">
    <h1 class="text-2xl font-semibold tracking-tight">Lebenslauf erstellen</h1>
    <p class="mt-2 text-gray-600">
      Starte mit dem Formular oder wähle eine Vorlage.
    </p>
    <div class="mt-6 flex gap-3">
      <NuxtLink to="/builder"
        class="inline-flex items-center justify-center rounded-xl px-4 py-2 bg-gray-900 text-white hover:bg-gray-800">
        Jetzt starten
      </NuxtLink>
      <NuxtLink to="/about"
        class="inline-flex items-center justify-center rounded-xl px-4 py-2 ring-1 ring-black/10 hover:bg-gray-50">
        Mehr erfahren
      </NuxtLink>
    </div>
  </section> -->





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