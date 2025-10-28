<script setup lang="ts">
import type { CvModel } from '~/composables/useCv'
const props = defineProps<{ cv: CvModel }>()
</script>

<template>
  <!-- A4-Verhältnis, schlichte Typo, viel Weißraum -->
  <div class="aspect-[210/297] w-full bg-white rounded-lg ring-1 ring-black/10 overflow-hidden">
    <div class="h-full w-full p-6 md:p-8 text-[13px] leading-relaxed text-gray-800">

      <!-- Kopf: Name + Rolle -->
      <h1 class="text-[16px] leading-5 font-medium">
        {{ props.cv.personal.name || 'Vorname Nachname' }}
      </h1>
      <p v-if="props.cv.personal.title" class="text-[10.5px] leading-4 text-gray-500 mt-0.5">
        {{ props.cv.personal.title }}
      </p>

      <!-- dünne Linie -->
      <div class="mt-2 h-px bg-gray-200"></div>

      <!-- Kontakt als eine Zeile, sehr reduziert -->
      <p v-if="props.cv.personal.email || props.cv.personal.phone || props.cv.personal.location"
         class="mt-2 text-[11px] leading-4 text-gray-500">
        {{
          [props.cv.personal.email, props.cv.personal.phone, props.cv.personal.location]
            .filter(Boolean)
            .join(' / ')
        }}
      </p>

      <!-- Summary -->
      <section v-if="props.cv.summary" class="mt-4">
        <h3 class="text-[9.5px] leading-4 text-gray-500 mb-1">Profil</h3>
        <p class="text-[13px] leading-relaxed">{{ props.cv.summary }}</p>
      </section>

      <!-- Berufserfahrung -->
      <section v-if="props.cv.experience?.length" class="mt-4">
        <h3 class="text-[9.5px] leading-4 text-gray-500 mb-1">Berufserfahrung</h3>
        <div class="space-y-2.5">
          <article v-for="(e,i) in props.cv.experience" :key="i">
            <div class="text-[13px]">
              <b>{{ e.role || 'Rolle' }}</b>
              <span> · {{ e.company || 'Firma' }}</span>
            </div>
            <div v-if="e.start || e.end" class="text-[11px] leading-4 text-gray-500">
              {{ (e.start || '') + ' – ' + (e.end || '') }}
            </div>
            <p v-if="e.desc" class="text-[13px] leading-relaxed mt-0.5">
              {{ e.desc }}
            </p>
          </article>
        </div>
      </section>

      <!-- Ausbildung -->
      <section v-if="props.cv.education?.length" class="mt-4">
        <h3 class="text-[9.5px] leading-4 text-gray-500 mb-1">Ausbildung</h3>
        <ul class="space-y-2">
          <li v-for="(ed,i) in props.cv.education" :key="i">
            <div class="text-[13px]"><b>{{ ed.degree || 'Abschluss' }}</b></div>
            <div class="text-[11px] leading-4 text-gray-500">
              {{ (ed.school || 'Schule/Uni') + ' · ' + (ed.year || 'Jahr') }}
            </div>
          </li>
        </ul>
      </section>

    </div>
  </div>
</template>