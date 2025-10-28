<script setup lang="ts">
import type { CvModel } from '~/composables/useCv'
const props = defineProps<{ cv: CvModel }>()
</script>

<template>
  <!-- A4, schlichtes „modernes“ Layout -->
  <div class="aspect-[210/297] w-full bg-white rounded-lg ring-1 ring-black/10 overflow-hidden">
    <div class="h-full w-full p-6 md:p-8 text-[13px] leading-relaxed text-gray-800">
      <!-- Kopf -->
      <h1 class="text-[17px] leading-[21px] font-semibold">
        {{ props.cv.personal.name || 'Vorname Nachname' }}
      </h1>
      <p class="text-[12px] leading-4 text-gray-500 -mt-0.5">
        {{ props.cv.personal.title || 'Position/Titel' }}
      </p>

      <!-- dünne Linie -->
      <div class="mt-2 h-px bg-gray-200"></div>

      <!-- Inhalte schlicht untereinander -->
      <div class="mt-3 space-y-4">
        <!-- Kontakt -->
        <section>
          <h3 class="text-[12px] leading-5 font-semibold">Kontakt</h3>
          <p class="text-[13px]">
            {{
              [props.cv.personal.email, props.cv.personal.phone, props.cv.personal.location]
                .filter(Boolean).join(' · ') || '—'
            }}
          </p>
        </section>

        <!-- Skills -->
        <section v-if="props.cv.skills?.length">
          <h3 class="text-[12px] leading-5 font-semibold">Skills</h3>
          <p>{{ props.cv.skills.filter(Boolean).join(', ') || 'Skill' }}</p>
        </section>

        <!-- Profil -->
        <section v-if="props.cv.summary">
          <h3 class="text-[12px] leading-5 font-semibold">Profil</h3>
          <p>{{ props.cv.summary }}</p>
        </section>

        <!-- Berufserfahrung -->
        <section v-if="props.cv.experience?.length">
          <h3 class="text-[12px] leading-5 font-semibold">Berufserfahrung</h3>
          <div class="space-y-2.5">
            <article v-for="(e,i) in props.cv.experience" :key="i">
              <div><b>{{ e.role || 'Rolle' }}</b> · {{ e.company || 'Firma' }}</div>
              <div v-if="e.start || e.end" class="text-[12px] text-gray-500">
                {{ (e.start || '') + ' – ' + (e.end || '') }}
              </div>
              <p v-if="e.desc" class="mt-0.5">{{ e.desc }}</p>
            </article>
          </div>
        </section>

        <!-- Ausbildung -->
        <section v-if="props.cv.education?.length">
          <h3 class="text-[12px] leading-5 font-semibold">Ausbildung</h3>
          <ul class="space-y-2">
            <li v-for="(ed,i) in props.cv.education" :key="i">
              <div><b>{{ ed.degree || 'Abschluss' }}</b></div>
              <div class="text-[12px] text-gray-500">
                {{ (ed.school || 'Schule/Uni') + ' · ' + (ed.year || 'Jahr') }}
              </div>
            </li>
          </ul>
        </section>
      </div>
    </div>
  </div>
</template>