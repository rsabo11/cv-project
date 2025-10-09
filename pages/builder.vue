<script setup lang="ts">
import CvPreview from '~/components/CvPreview.vue'
const route = useRoute()
const { cv, reset } = useCv()

// ausgewähltes Design aus Query übernehmen
if (route.query.design) cv.value.design = route.query.design as string

// Foto hochladen (nur Vorschau; später Backend/Upload)
function onPhotoChange(e: Event) {
  const f = (e.target as HTMLInputElement).files?.[0]
  if (!f) return
  const url = URL.createObjectURL(f)
  cv.value.personal.photo = url
}

// dynamische Felder
function addExp() { cv.value.experience.push({ role: '', company: '', start: '', end: '', desc: '' }) }
function delExp(i: number) { cv.value.experience.splice(i, 1) }

function addEdu() { cv.value.education.push({ degree: '', school: '', year: '' }) }
function delEdu(i: number) { cv.value.education.splice(i, 1) }

function addSkill() { cv.value.skills.push('') }
function delSkill(i: number) { cv.value.skills.splice(i, 1) }








// PDF generieren & herunterladen (direkt an FastAPI)
const isGenerating = ref(false)

async function downloadPDF() {
  if (isGenerating.value) return
  isGenerating.value = true
  try {
    const res = await fetch('http://127.0.0.1:8000/generate', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(cv.value),
    })
    if (!res.ok) {
      throw new Error('PDF-Erstellung fehlgeschlagen')
    }
    const blob = await res.blob()
    const url = URL.createObjectURL(blob)
    const a = document.createElement('a')
    a.href = url
    a.download = 'cv.pdf'
    a.click()
    URL.revokeObjectURL(url)
  } catch (e) {
    console.error(e)
    alert('PDF-Erstellung fehlgeschlagen.')
  } finally {
    isGenerating.value = false
  }
}















// Thumbnail pro Design
const designThumb = computed(() => {
  const id = cv.value.design || 'classic'
  const map: Record<string, string> = {
    classic: '/templates/classic.png',
    modern: '/templates/modern.png',
    minimal: '/templates/minimal.png'
  }
  return map[id] ?? map.classic
})
</script>

<template>
  <section class="grid md:grid-cols-2 gap-6">
    <!-- LEFT: Edit Blocks -->
    <div class="space-y-4">
      <!-- Persönliches -->
      <details open class="rounded-2xl bg-white ring-1 ring-black/5 shadow-sm">
        <summary class="cursor-pointer select-none px-4 py-3 text-sm font-semibold">Persönliches</summary>
        <div class="px-4 pb-4 grid sm:grid-cols-2 gap-3">
          <div class="sm:col-span-2">
            <label class="text-sm text-gray-600">Foto</label>
            <div class="mt-1 flex items-center gap-3">
              <img v-if="cv.personal.photo" :src="cv.personal.photo" alt=""
                class="h-16 w-16 rounded-lg object-cover ring-1 ring-black/10" />
              <input type="file" accept="image/*" @change="onPhotoChange"
                class="block text-sm file:mr-3 file:rounded-lg file:border-0 file:bg-gray-900 file:px-3 file:py-2 file:text-white file:hover:bg-gray-800" />
            </div>
          </div>
          <div>
            <label class="text-sm text-gray-600">Name</label>
            <input v-model="cv.personal.name"
              class="mt-1 w-full rounded-xl ring-1 ring-black/10 px-3 py-2 focus:outline-none focus:ring-2" />
          </div>
          <div>
            <label class="text-sm text-gray-600">Titel/Position</label>
            <input v-model="cv.personal.title"
              class="mt-1 w-full rounded-xl ring-1 ring-black/10 px-3 py-2 focus:ring-2" />
          </div>
          <div>
            <label class="text-sm text-gray-600">E-Mail</label>
            <input v-model="cv.personal.email" type="email"
              class="mt-1 w-full rounded-xl ring-1 ring-black/10 px-3 py-2 focus:ring-2" />
          </div>
          <div>
            <label class="text-sm text-gray-600">Telefon</label>
            <input v-model="cv.personal.phone"
              class="mt-1 w-full rounded-xl ring-1 ring-black/10 px-3 py-2 focus:ring-2" />
          </div>
          <div class="sm:col-span-2">
            <label class="text-sm text-gray-600">Ort</label>
            <input v-model="cv.personal.location"
              class="mt-1 w-full rounded-xl ring-1 ring-black/10 px-3 py-2 focus:ring-2" />
          </div>
          <div class="sm:col-span-2">
            <label class="text-sm text-gray-600">Kurzprofil</label>
            <textarea v-model="cv.summary" rows="3"
              class="mt-1 w-full rounded-xl ring-1 ring-black/10 px-3 py-2 focus:ring-2"></textarea>
          </div>
        </div>
      </details>

      <!-- Berufserfahrung (repeatable) -->
      <details open class="rounded-2xl bg-white ring-1 ring-black/5 shadow-sm">
        <summary class="cursor-pointer select-none px-4 py-3 text-sm font-semibold flex items-center justify-between">
          <span>Berufserfahrung</span>
          <button type="button" class="rounded-lg px-3 py-1.5 text-xs ring-1 ring-black/10 hover:bg-gray-50"
            @click.stop="addExp">+ Position</button>
        </summary>
        <div class="px-4 pb-4 space-y-4">
          <div v-for="(e, i) in cv.experience" :key="i"
            class="rounded-xl ring-1 ring-black/10 p-3 grid sm:grid-cols-2 gap-3">
            <div>
              <label class="text-sm text-gray-600">Rolle</label>
              <input v-model="e.role" class="mt-1 w-full rounded-lg ring-1 ring-black/10 px-3 py-2" />
            </div>
            <div>
              <label class="text-sm text-gray-600">Firma</label>
              <input v-model="e.company" class="mt-1 w-full rounded-lg ring-1 ring-black/10 px-3 py-2" />
            </div>
            <div>
              <label class="text-sm text-gray-600">Start</label>
              <input v-model="e.start" class="mt-1 w-full rounded-lg ring-1 ring-black/10 px-3 py-2" />
            </div>
            <div>
              <label class="text-sm text-gray-600">Ende</label>
              <input v-model="e.end" class="mt-1 w-full rounded-lg ring-1 ring-black/10 px-3 py-2" />
            </div>
            <div class="sm:col-span-2">
              <label class="text-sm text-gray-600">Beschreibung</label>
              <textarea v-model="e.desc" rows="2"
                class="mt-1 w-full rounded-lg ring-1 ring-black/10 px-3 py-2"></textarea>
            </div>
            <div class="sm:col-span-2 flex justify-end">
              <button type="button" class="text-xs rounded-lg px-3 py-1.5 ring-1 ring-black/10 hover:bg-gray-50"
                @click="delExp(i)">Entfernen</button>
            </div>
          </div>
        </div>
      </details>

      <!-- Ausbildung -->
      <details class="rounded-2xl bg-white ring-1 ring-black/5 shadow-sm">
        <summary class="cursor-pointer select-none px-4 py-3 text-sm font-semibold flex items-center justify-between">
          <span>Ausbildung</span>
          <button type="button" class="rounded-lg px-3 py-1.5 text-xs ring-1 ring-black/10 hover:bg-gray-50"
            @click.stop="addEdu">+ Eintrag</button>
        </summary>
        <div class="px-4 pb-4 space-y-3">
          <div v-for="(ed, i) in cv.education" :key="i" class="grid sm:grid-cols-3 gap-3">
            <input v-model="ed.degree" placeholder="Abschluss" class="rounded-lg ring-1 ring-black/10 px-3 py-2" />
            <input v-model="ed.school" placeholder="Schule/Uni" class="rounded-lg ring-1 ring-black/10 px-3 py-2" />
            <div class="flex gap-2">
              <input v-model="ed.year" placeholder="Jahr" class="flex-1 rounded-lg ring-1 ring-black/10 px-3 py-2" />
              <button type="button" class="text-xs rounded-lg px-3 py-1.5 ring-1 ring-black/10 hover:bg-gray-50"
                @click="delEdu(i)">Entfernen</button>
            </div>
          </div>
        </div>
      </details>

      <!-- Skills -->
      <details class="rounded-2xl bg-white ring-1 ring-black/5 shadow-sm">
        <summary class="cursor-pointer select-none px-4 py-3 text-sm font-semibold flex items-center justify-between">
          <span>Skills</span>
          <button type="button" class="rounded-lg px-3 py-1.5 text-xs ring-1 ring-black/10 hover:bg-gray-50"
            @click.stop="addSkill">+ Skill</button>
        </summary>
        <div class="px-4 pb-4 space-y-2">
          <div v-for="(s, i) in cv.skills" :key="i" class="flex gap-2">
            <input v-model="cv.skills[i]" class="flex-1 rounded-lg ring-1 ring-black/10 px-3 py-2" />
            <button type="button" class="text-xs rounded-lg px-3 py-1.5 ring-1 ring-black/10 hover:bg-gray-50"
              @click="delSkill(i)">Entfernen</button>
          </div>
        </div>
      </details>

      <!-- Aktionen -->
      <div class="flex gap-2">
        <button class="rounded-xl px-4 py-2 bg-gray-900 text-white hover:bg-gray-800">Speichern</button>
        <button class="rounded-xl px-4 py-2 ring-1 ring-black/10 hover:bg-gray-50" @click="reset">Zurücksetzen</button>
        <button class="rounded-xl px-4 py-2 bg-gray-800 text-white hover:bg-gray-700 disabled:opacity-50"
          :disabled="isGenerating" @click="downloadPDF">
          {{ isGenerating ? 'Erstelle PDF…' : 'PDF erstellen' }}
        </button>





      </div>
    </div>

    <!-- RIGHT: Preview -->
    <div>
      <div class="bg-white rounded-2xl shadow-sm ring-1 ring-black/5 p-4">
        <h2 class="text-lg font-semibold tracking-tight">Live-Preview</h2>
        <p class="text-sm text-gray-600">Design: <span class="font-medium">{{ cv.design }}</span></p>


        <!-- Hier kommt das Preview hin. Vorher war hier das Mockup, jetzt hier das echte. -->
        <!-- <div class="mt-4 aspect-[3/4] bg-gray-100 overflow-hidden p-3 max-h-[70vh] mx-auto"> -->
        <!-- Erstmal nur das Template-Bild + ein paar Text-Overlays als Mockup -->
        <!-- <img :src="designThumb" alt="" class="h-full w-auto object-contain rounded-lg" />
        </div> -->
        <div class="mt-4 max-h-[75vh] mx-auto">
          <CvPreview :cv="cv" />
        </div>


        <!-- Mini-Overlay mit Daten (später echtes Layout rendern) -->
        <div class="mt-4 text-sm text-gray-700">
          <div class="font-medium">{{ cv.personal.name || 'Vorname Nachname' }}</div>
          <div class="text-gray-500">{{ cv.personal.title || 'Position/Titel' }}</div>
        </div>
      </div>
    </div>


  </section>
</template>