<script setup lang="ts">
import type { CvModel } from '~/composables/useCv'

const props = defineProps<{ cv: CvModel }>()
const name  = computed(() => props.cv?.personal?.name || 'Vorname Nachname')
const title = computed(() => props.cv?.personal?.title || 'Position/Titel')
</script>

<template>
  <!-- A4-Box -->
  <div class="aspect-[210/297] w-full bg-white rounded-lg ring-1 ring-black/10 overflow-hidden">
    <div class="h-full w-full p-6 md:p-8 text-[13px] leading-relaxed text-gray-800">

      <!-- Kopf -->
      <header class="flex items-start gap-4 pb-4">
        <div>
          <h1 class="text-2xl font-semibold tracking-tight">
            {{ name }}
          </h1>
          <p class="text-gray-500 -mt-0.5">
            {{ title }}
          </p>
        </div>

        <img
          v-if="props.cv?.personal?.photo"
          :src="props.cv.personal.photo"
          alt="Foto"
          class="h-20 w-20 object-cover rounded-md ring-1 ring-black/10" />
      </header>

      <!-- Trennlinie -->
      <div class="h-px bg-gray-200 mt-2 mb-3"></div>

      <!-- Kontakt -->
      <section class="mb-3">
        <h3 class="text-sm font-semibold tracking-tight text-gray-900 mb-1">Kontakt</h3>
        <p class="text-gray-800">
          {{
            [props.cv.personal.email, props.cv.personal.phone, props.cv.personal.location]
              .filter(Boolean)
              .join(' · ') || '—'
          }}
        </p>
      </section>

      <!-- Skills -->
      <section v-if="props.cv.skills?.length" class="mb-3">
        <h3 class="text-sm font-semibold tracking-tight text-gray-900 mb-1">Skills</h3>
        <div class="flex flex-wrap gap-1">
          <span
            v-for="(s, i) in props.cv.skills"
            :key="i"
            class="px-2 py-0.5 text-[12px] rounded-md bg-gray-100 ring-1 ring-gray-300">
            {{ s || 'Skill' }}
          </span>
        </div>
      </section>

      <!-- Profil -->
      <section v-if="props.cv.summary" class="mb-3">
        <h3 class="text-sm font-semibold tracking-tight text-gray-900 mb-1">Profil</h3>
        <p class="text-gray-700">{{ props.cv.summary }}</p>
      </section>

      <!-- Berufserfahrung -->
      <section v-if="props.cv.experience?.length" class="mb-3">
        <h3 class="text-sm font-semibold tracking-tight text-gray-900 mb-1">Berufserfahrung</h3>
        <div class="space-y-3">
          <article v-for="(e, i) in props.cv.experience" :key="i">
            <div class="font-medium">
              {{ e?.role || 'Rolle' }}
              <span class="text-gray-500"> · {{ e?.company || 'Firma' }}</span>
            </div>
            <div class="text-gray-500 text-[12px]">
              {{ (e?.start || '') + (e?.start || e?.end ? ' – ' : '') + (e?.end || '') }}
            </div>
            <p v-if="e?.desc" class="mt-0.5 text-gray-800">
              {{ e.desc }}
            </p>
          </article>
        </div>
      </section>

      <!-- Ausbildung -->
      <section v-if="props.cv.education?.length">
        <h3 class="text-sm font-semibold tracking-tight text-gray-900 mb-1">Ausbildung</h3>
        <ul class="space-y-2">
          <li v-for="(ed, i) in props.cv.education" :key="i">
            <div class="font-medium">{{ ed?.degree || 'Abschluss' }}</div>
            <div class="text-gray-500 text-[12px]">
              {{ (ed?.school || 'Schule/Uni') + ' · ' + (ed?.year || 'Jahr') }}
            </div>
          </li>
        </ul>
      </section>

    </div>
  </div>
</template>