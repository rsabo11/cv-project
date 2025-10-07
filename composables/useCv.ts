// composables/useCv.ts
export type Experience = { role: string; company: string; start: string; end: string; desc: string }
export type Education = { degree: string; school: string; year: string }

export type CvModel = {
  design: string
  personal: { name: string; title: string; email: string; phone: string; location: string; photo?: string }
  summary: string
  experience: Experience[]
  education: Education[]
  skills: string[]
}

export const useCv = () => {
  const cv = useState<CvModel>('cv', () => ({
    design: 'classic',
    personal: { name: '', title: '', email: '', phone: '', location: '' },
    summary: '',
    experience: [{ role: '', company: '', start: '', end: '', desc: '' }],
    education: [{ degree: '', school: '', year: '' }],
    skills: ['']
  }))

  onMounted(() => {
    const raw = localStorage.getItem('cv')
    if (raw) try { cv.value = JSON.parse(raw) } catch {}
  })
  watch(cv, v => localStorage.setItem('cv', JSON.stringify(v)), { deep: true })

  const reset = () => {
    localStorage.removeItem('cv')
    cv.value = {
      design: 'classic',
      personal: { name: '', title: '', email: '', phone: '', location: '' },
      summary: '',
      experience: [{ role: '', company: '', start: '', end: '', desc: '' }],
      education: [{ degree: '', school: '', year: '' }],
      skills: ['']
    }
  }

  return { cv, reset }
}