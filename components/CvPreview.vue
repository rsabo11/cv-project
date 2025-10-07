<script setup lang="ts">
// Wir erwarten das komplette CV-Objekt (aus useCv)
const props = defineProps<{ cv: any }>()
const design = computed(() => props.cv?.design || 'classic')
</script>

<template>
  <!-- A4-Seitenverhältnis, weiße Seite, feiner Rand -->
  <div class="aspect-[210/297] bg-white rounded-lg ring-1 ring-black/10 overflow-hidden">
    <!-- Innenabstand + Basis-Typografie -->
    <div class="h-full w-full p-6 md:p-8 text-[13px] leading-relaxed text-gray-800">

      <!-- HEADER -->
      <header class="flex items-start gap-4 pb-4 border-b border-black/10"
              :class="design === 'modern' ? 'justify-between' : ''">
        <div>
          <h1 class="text-2xl font-semibold tracking-tight">
            {{ props.cv?.personal?.name || 'Vorname Nachname' }}
          </h1>
          <p class="text-gray-500 -mt-0.5">
            {{ props.cv?.personal?.title || 'Position/Titel' }}
          </p>
        </div>

        <img v-if="props.cv?.personal?.photo"
             :src="props.cv.personal.photo"
             alt="Foto"
             class="h-20 w-20 object-cover rounded-md ring-1 ring-black/10" />
      </header>

      <!-- BODY: klassisch einspaltig ODER modern zweispaltig -->
      <div class="pt-4"
           :class="design === 'modern'
                    ? 'grid grid-cols-3 gap-6'
                    : 'grid grid-cols-1 gap-6'">

        <!-- SIDEBAR / KONTAKT (bei modern links in schmaler Spalte) -->
        <aside :class="design === 'modern' ? 'col-span-1 space-y-4' : 'order-2 space-y-4'">
          <section>
            <h3 class="text-xs font-semibold tracking-wide text-gray-500 uppercase">Kontakt</h3>
            <ul class="mt-1.5 space-y-0.5">
              <li v-if="props.cv?.personal?.email">{{ props.cv.personal.email }}</li>
              <li v-if="props.cv?.personal?.phone">{{ props.cv.personal.phone }}</li>
              <li v-if="props.cv?.personal?.location">{{ props.cv.personal.location }}</li>
            </ul>
          </section>

          <section v-if="Array.isArray(props.cv?.skills) && props.cv.skills.length">
            <h3 class="text-xs font-semibold tracking-wide text-gray-500 uppercase">Skills</h3>
            <div class="mt-1.5 flex flex-wrap gap-1">
              <span v-for="(s, i) in props.cv.skills" :key="i"
                    class="px-2 py-0.5 text-[12px] rounded-md ring-1 ring-black/10">
                {{ s || 'Skill' }}
              </span>
            </div>
          </section>
        </aside>

        <!-- MAIN-INHALT -->
        <main :class="design === 'modern' ? 'col-span-2 space-y-5' : 'order-1 space-y-5'">
          <!-- Kurzprofil -->
          <section v-if="props.cv?.summary">
            <h3 class="text-sm font-semibold tracking-tight mb-1">Profil</h3>
            <p class="text-gray-700">
              {{ props.cv.summary }}
            </p>
          </section>

          <!-- Berufserfahrung -->
          <section v-if="Array.isArray(props.cv?.experience)">
            <h3 class="text-sm font-semibold tracking-tight mb-1">Berufserfahrung</h3>
            <div class="space-y-3">
              <article v-for="(e, i) in props.cv.experience" :key="i">
                <div class="font-medium">
                  {{ e?.role || 'Rolle' }} <span class="text-gray-500">• {{ e?.company || 'Firma' }}</span>
                </div>
                <div class="text-gray-500 text-[12px]">
                  {{ e?.start || 'Start' }} – {{ e?.end || 'Ende' }}
                </div>
                <p v-if="e?.desc" class="mt-0.5">
                  {{ e.desc }}
                </p>
              </article>
            </div>
          </section>

          <!-- Ausbildung -->
          <section v-if="Array.isArray(props.cv?.education)">
            <h3 class="text-sm font-semibold tracking-tight mb-1">Ausbildung</h3>
            <ul class="space-y-2">
              <li v-for="(ed, i) in props.cv.education" :key="i">
                <div class="font-medium">{{ ed?.degree || 'Abschluss' }}</div>
                <div class="text-gray-500 text-[12px]">
                  {{ ed?.school || 'Schule/Uni' }} • {{ ed?.year || 'Jahr' }}
                </div>
              </li>
            </ul>
          </section>
        </main>
      </div>
    </div>
  </div>
</template>