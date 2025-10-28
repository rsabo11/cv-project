<script setup lang="ts">
import type { CvModel } from '~/composables/useCv'
const props = defineProps<{ cv: CvModel }>()
</script>

<template>
  <!-- A4, zweispaltig, Akzentlinie -->
  <div class="aspect-[210/297] w-full bg-white rounded-lg ring-1 ring-black/10 overflow-hidden">
    <div class="h-full w-full p-6 md:p-8 text-[13px] leading-relaxed text-gray-800">
      <!-- Kopf -->
      <h1 class="text-[18px] leading-6 font-semibold">
        {{ props.cv.personal.name || 'Vorname Nachname' }}
      </h1>
      <p v-if="props.cv.personal.title" class="text-[11px] leading-[15px] text-gray-500 mt-0.5">
        {{ props.cv.personal.title }}
      </p>

      <!-- Akzentlinie -->
      <div class="mt-2 h-[1px] bg-[#2563EB]"></div>

      <!-- Spalten -->
      <div class="mt-3 grid grid-cols-3 gap-4">
        <!-- Sidebar -->
        <aside class="col-span-1 space-y-4">
          <section>
            <h3 class="text-[10.5px] leading-4 text-[#2563EB] mb-1">Kontakt</h3>
            <p class="text-[11px] leading-4 text-gray-500 whitespace-pre-line">
              {{
                [props.cv.personal.email, props.cv.personal.phone, props.cv.personal.location]
                .filter(Boolean)
                .join('\n') || '—'
              }}
            </p>
          </section>

          <section v-if="props.cv.skills?.length">
            <h3 class="text-[10.5px] leading-4 text-[#2563EB] mb-1">Skills</h3>
            <p class="text-[13px] leading-relaxed">
              {{ props.cv.skills.filter(Boolean).join(', ') || 'Skill' }}
            </p>
          </section>
        </aside>

        <!-- Main -->
        <main class="col-span-2 space-y-4">
          <section v-if="props.cv.summary">
            <h3 class="text-[10.5px] leading-4 text-[#2563EB] mb-1">Profil</h3>
            <p>{{ props.cv.summary }}</p>
          </section>

          <section v-if="props.cv.experience?.length">
            <h3 class="text-[10.5px] leading-4 text-[#2563EB] mb-1">Berufserfahrung</h3>
            <div class="space-y-2.5">
              <article v-for="(e,i) in props.cv.experience" :key="i">
                <div><b>{{ e.role || 'Rolle' }}</b> · {{ e.company || 'Firma' }}</div>
                <div v-if="e.start || e.end" class="text-[11px] leading-4 text-gray-500">
                  {{ (e.start || '') + ' – ' + (e.end || '') }}
                </div>
                <p v-if="e.desc" class="mt-0.5">{{ e.desc }}</p>
              </article>
            </div>
          </section>

          <section v-if="props.cv.education?.length">
            <h3 class="text-[10.5px] leading-4 text-[#2563EB] mb-1">Ausbildung</h3>
            <ul class="space-y-2">
              <li v-for="(ed,i) in props.cv.education" :key="i">
                <div><b>{{ ed.degree || 'Abschluss' }}</b></div>
                <div class="text-[11px] leading-4 text-gray-500">
                  {{ (ed.school || 'Schule/Uni') + ' · ' + (ed.year || 'Jahr') }}
                </div>
              </li>
            </ul>
          </section>
        </main>
      </div>
    </div>
  </div>
</template>