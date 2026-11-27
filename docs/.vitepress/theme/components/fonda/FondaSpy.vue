<script setup>
// Pages Concepts (contenu en Markdown) : la colonne de droite met en avant la section en cours de lecture,
// et sa puce reste visible dans la barre mobile. Ne rend rien.
import { onMounted, onBeforeUnmount } from 'vue'

let spy = null
onMounted(() => {
  const root = document.querySelector('.fcx')
  if (!root || !('IntersectionObserver' in window)) return
  const links = [...root.querySelectorAll('.otl-l a')]
  const byId = new Map(links.map((a) => [decodeURIComponent(a.getAttribute('href').slice(1)), a]))
  const seen = new Map()
  const setCur = (id) => {
    const a = byId.get(id)
    if (!a || a.classList.contains('cur')) return
    links.forEach((x) => { x.classList.toggle('cur', x === a); x.removeAttribute('aria-current') })
    a.setAttribute('aria-current', 'location')
    const bar = a.parentElement
    if (bar.scrollWidth > bar.clientWidth) bar.scrollTo({ left: a.offsetLeft - 16, behavior: 'smooth' })
  }
  spy = new IntersectionObserver((entries) => {
    entries.forEach((e) => seen.set(e.target.id, e.isIntersecting))
    const first = [...byId.keys()].find((id) => seen.get(id))
    if (first) setCur(first)
  }, { rootMargin: '-130px 0px -55% 0px' })
  byId.forEach((_, id) => { const s = root.querySelector('#' + CSS.escape(id)); if (s) spy.observe(s) })
})
onBeforeUnmount(() => spy && spy.disconnect())
</script>

<template><span hidden /></template>
