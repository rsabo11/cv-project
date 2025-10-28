<script setup lang="ts">
import type { CvModel } from '~/composables/useCv'
import CvPreviewClassic from '~/components/preview/designs/CvPreviewClassic.vue'
import CvPreviewMinimal from '~/components/preview/designs/CvPreviewMinimal.vue'
import CvPreviewModernPlus from '~/components/preview/designs/CvPreviewModernPlus.vue'
import CvPreviewModern from '~/components/preview/designs/CvPreviewModern.vue'

const props = defineProps<{ cv: CvModel }>()
const design = computed(() => props.cv?.design || 'classic')
</script>

<template>
  <CvPreviewClassic     v-if="design === 'classic' || !design" :cv="props.cv" />
  <CvPreviewMinimal     v-else-if="design === 'minimal'"        :cv="props.cv" />
  <CvPreviewModernPlus  v-else-if="design === 'modern_plus'"    :cv="props.cv" />
  <CvPreviewModern      v-else-if="design === 'modern'"         :cv="props.cv" />
  <CvPreviewClassic     v-else                                   :cv="props.cv" />
</template>