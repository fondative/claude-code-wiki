<script setup lang="ts">
// Une entrée de la barre du haut (planche validée « 1 bis · Navigation globale ») : méga-menu au survol
// (ordinateur), accordéon dans le menu mobile. Le contenu des menus est dans nav-menus.ts.
import { ref, computed, watch, nextTick, onBeforeUnmount } from 'vue'
import { useData, useRoute, withBase } from 'vitepress'
import { MENUS, PLUGIN_VERSION, type NavItem } from './nav-menus'

const props = defineProps<{ menu: string; lang?: 'fr' | 'en'; screenMenu?: boolean }>()

const m = computed(() => MENUS[props.lang ?? 'fr'][props.menu])
const isPlugin = computed(() => m.value.kind === 'plugin')

const { page } = useData()
const route = useRoute()
const active = computed(() => new RegExp(m.value.match).test(page.value.relativePath))
const clean = (p: string) => p.replace(/(\.html|\/index\.html)$/, '').replace(/\/$/, '') || '/'
const isHere = (it: NavItem) => !it.ext && !it.link.includes('#') && clean(withBase(it.link)) === clean(route.path)

const open = ref(false)
const root = ref<HTMLElement | null>(null)
const panel = ref<HTMLElement | null>(null)
const shift = ref(0)
let timer: ReturnType<typeof setTimeout> | undefined

async function show() {
  clearTimeout(timer)
  if (open.value) return
  open.value = true
  shift.value = 0
  await nextTick()
  const r = panel.value?.getBoundingClientRect()
  if (!r) return
  const margin = 16
  if (r.right > window.innerWidth - margin) shift.value = window.innerWidth - margin - r.right
  else if (r.left < margin) shift.value = margin - r.left
}
function hideSoon() { clearTimeout(timer); timer = setTimeout(() => { open.value = false }, 140) }
function toggle() { open.value ? (open.value = false) : show() }
function onKey(e: KeyboardEvent) {
  if (e.key === 'Escape' && open.value) { open.value = false; root.value?.querySelector<HTMLElement>('.fdm-btn')?.focus() }
}
function onFocusOut(e: FocusEvent) { if (!root.value?.contains(e.relatedTarget as Node)) open.value = false }
function pick(_it: NavItem) {
  open.value = false
}
watch(() => route.path, () => { open.value = false })
onBeforeUnmount(() => clearTimeout(timer))

// Menu mobile : accordéon, ouvert sur la rubrique de la page en cours
const screenOpen = ref(active.value)
// Seules les adresses http(s) restent telles quelles : les liens du site (dont les démos ouvertes dans un nouvel onglet)
// passent par le chemin de base, pour un wiki servi dans un sous-dossier (miroir GitHub Pages)
const href = (it: NavItem) => (/^https?:\/\//.test(it.link) ? it.link : withBase(it.link))
</script>

<template>
  <!-- Barre du haut -->
  <div v-if="!screenMenu" ref="root" class="fdm" :class="{ plug: isPlugin }" @mouseenter="show" @mouseleave="hideSoon" @keydown="onKey" @focusout="onFocusOut">
    <button type="button" class="fdm-btn" :class="{ active, open }" :aria-expanded="open" aria-haspopup="true" @click="toggle">
      <span class="fdm-tx">{{ m.label }}</span>
      <span v-if="isPlugin" class="fdm-ver">{{ PLUGIN_VERSION }}</span>
      <svg class="fdm-ic fdm-chev" viewBox="0 0 24 24" aria-hidden="true"><path d="m6 9 6 6 6-6" /></svg>
    </button>
    <Transition name="fdm">
      <div v-show="open" ref="panel" class="fdm-panel" :class="'k-' + m.kind" :style="{ '--shift': shift + 'px' }" role="menu" :aria-label="m.label">
        <div v-if="m.head" class="fdm-ph">
          <span class="fdm-pt">{{ m.head.title }}</span><span class="fdm-pv">{{ m.head.version }}</span><span class="fdm-pd">{{ m.head.desc }}</span>
        </div>
        <div class="fdm-cols">
          <div v-for="c in m.cols" :key="c.title" class="fdm-col" :style="{ '--fc': c.color }">
            <p class="fdm-h"><i />{{ c.title }}<small v-if="c.tag">{{ c.tag }}</small><span v-if="c.isNew" class="fdm-new">nouveau</span></p>
            <a v-for="it in c.items" :key="it.text" class="fdm-i" :class="{ cur: isHere(it) }" role="menuitem" :href="href(it)"
               :target="it.ext ? '_blank' : undefined" :rel="it.ext ? 'noopener' : undefined" :aria-current="isHere(it) ? 'page' : undefined" @click="pick(it)">
              <span class="fdm-ii"><svg class="fdm-ic" viewBox="0 0 24 24" aria-hidden="true" v-html="it.icon" /></span>
              <span class="fdm-it"><b>{{ it.text }}</b><small>{{ it.desc }}</small></span>
            </a>
          </div>
        </div>
        <div v-if="m.foot" class="fdm-pf">
          <span>{{ m.foot.label }}</span>
          <a :href="href(m.foot.item)" role="menuitem" @click="pick(m.foot.item)">
            <svg class="fdm-ic" viewBox="0 0 24 24" aria-hidden="true" v-html="m.foot.item.icon" />{{ m.foot.item.text }}<code v-if="m.foot.code">{{ m.foot.code }}</code>
          </a>
          <a class="fdm-all" :href="href(m.foot.all)" role="menuitem" @click="pick(m.foot.all)">{{ m.foot.all.text }}</a>
        </div>
      </div>
    </Transition>
  </div>

  <!-- Menu mobile -->
  <div v-else class="fdm-screen" :class="{ open: screenOpen, plug: isPlugin }">
    <button type="button" class="fdm-sbtn" :aria-expanded="screenOpen" @click="screenOpen = !screenOpen">
      <span class="fdm-tx">{{ m.label }}</span>
      <span v-if="isPlugin" class="fdm-ver">{{ PLUGIN_VERSION }}</span>
      <span class="vpi-plus fdm-plus" aria-hidden="true" />
    </button>
    <div v-show="screenOpen" class="fdm-sitems">
      <template v-for="c in m.cols" :key="c.title">
        <p v-if="m.cols.length > 1" class="fdm-sh">{{ c.title }}</p>
        <a v-for="it in c.items" :key="it.text" :class="{ cur: isHere(it) }" :href="href(it)"
           :target="it.ext ? '_blank' : undefined" :rel="it.ext ? 'noopener' : undefined" @click="pick(it)">{{ it.text }}</a>
      </template>
      <template v-if="m.foot">
        <p class="fdm-sh">{{ m.foot.label }}</p>
        <a :class="{ cur: isHere(m.foot.item) }" :href="href(m.foot.item)">{{ m.foot.item.text }}</a>
      </template>
    </div>
  </div>
</template>

<style scoped>
/* ---- Entrée de la barre ---- */
.fdm { position: relative; display: flex; align-items: center; height: var(--vp-nav-height); }
.fdm-btn {
  position: relative; display: flex; align-items: center; gap: 6px; height: 100%; padding: 0 12px;
  font: inherit; font-size: 14px; font-weight: 600; color: #1E293B; white-space: nowrap;
  background: none; border: 0; cursor: pointer; transition: color .2s;
}
.fdm-btn:hover, .fdm-btn.open, .fdm-btn.active { color: var(--fd-blue, #003CBE); }
.fdm-btn.active::after { content: ''; position: absolute; left: 12px; right: 12px; bottom: 0; height: 2px; border-radius: 2px; background: var(--fd-blue, #003CBE); }
.fdm-btn:focus-visible { outline: 2px solid var(--fd-blue, #003CBE); outline-offset: -8px; border-radius: 10px; }
.fdm-ic { width: 16px; height: 16px; fill: none; stroke: currentColor; stroke-width: 2; stroke-linecap: round; stroke-linejoin: round; flex: none; }
.fdm-chev { width: 14px; height: 14px; color: #94A3B8; transition: transform .2s; }
.fdm-btn.open .fdm-chev { transform: rotate(180deg); }

/* Plugin : le seul dégradé de la barre (libellé et trait), pastille de version en contour */
.plug .fdm-tx { font-weight: 700; background: linear-gradient(135deg, #00287F, #eb286e); -webkit-background-clip: text; background-clip: text; -webkit-text-fill-color: transparent; }
.plug .fdm-chev { color: #eb286e; }
.plug .fdm-btn.active::after { background: linear-gradient(90deg, #00287F, #eb286e); }
.fdm-ver { font-size: 10.5px; font-weight: 700; line-height: 1.5; letter-spacing: .02em; color: #00287F; background: #fff; border: 1px solid #C9D7F8; border-radius: 999px; padding: 0 7px; -webkit-text-fill-color: #00287F; }

/* ---- Panneau ---- */
.fdm-panel {
  position: absolute; top: calc(100% - 6px); left: 50%; z-index: 30;
  transform: translateX(calc(-50% + var(--shift, 0px)));
  box-sizing: border-box; overflow: hidden; white-space: normal;
  background: #fff; border: 1px solid #E2E8F0; border-radius: 18px;
  box-shadow: 0 24px 48px -24px rgba(15, 23, 42, .35), 0 2px 6px rgba(15, 23, 42, .06);
}
.fdm-panel.k-plugin { width: min(1040px, calc(100vw - 32px)); }
.fdm-panel.k-wide { width: min(1180px, calc(100vw - 32px)); }
.fdm-panel.k-small { width: min(420px, calc(100vw - 32px)); }
/* zone de passage entre le bouton et le panneau, pour que le survol ne se perde pas */
.fdm-panel::before { content: ''; position: absolute; left: 0; right: 0; top: -14px; height: 14px; }
.fdm-enter-active, .fdm-leave-active { transition: opacity .16s ease, transform .16s ease; }
.fdm-enter-from, .fdm-leave-to { opacity: 0; transform: translateX(calc(-50% + var(--shift, 0px))) translateY(-4px); }

.fdm-ph { display: grid; grid-template-columns: auto auto minmax(0, 1fr); align-items: center; gap: 6px 14px; padding: 16px 22px; background: linear-gradient(135deg, #00287F, #5b1f7a 55%, #eb286e); color: #fff; }
.fdm-pt { font-size: 17px; font-weight: 800; }
.fdm-pv { font-size: 11.5px; font-weight: 700; background: rgba(255, 255, 255, .18); border: 1px solid rgba(255, 255, 255, .3); border-radius: 999px; padding: 2px 10px; white-space: nowrap; }
.fdm-pd { font-size: 13px; color: rgba(255, 255, 255, .88); justify-self: end; text-align: right; }

.fdm-cols { display: grid; gap: 4px; padding: 16px; }
.k-plugin .fdm-cols { grid-template-columns: repeat(3, minmax(0, 1fr)); }
.k-wide .fdm-cols { grid-template-columns: repeat(4, minmax(0, 1fr)); }
.k-small .fdm-cols { grid-template-columns: minmax(0, 1fr); }
.fdm-col { display: flex; flex-direction: column; gap: 2px; padding: 4px 6px; min-width: 0; }
.fdm-h { display: flex; align-items: center; gap: 8px; margin: 0 0 6px; padding: 0 8px; font-size: 11px; font-weight: 800; line-height: 1.4; letter-spacing: .08em; text-transform: uppercase; color: var(--fc); }
.fdm-h i { width: 8px; height: 8px; border-radius: 3px; background: var(--fc); flex: none; }
.fdm-h small { font-size: 11.5px; font-weight: 500; letter-spacing: 0; text-transform: none; color: #94A3B8; }
.fdm-new { font-size: 10px; font-weight: 700; letter-spacing: 0; text-transform: none; color: #C81E5B; background: #FCEFF4; border-radius: 999px; padding: 1px 7px; }

.fdm-i { display: flex; align-items: flex-start; gap: 12px; padding: 9px 10px; border-radius: 12px; text-decoration: none; color: inherit; transition: background-color .15s; }
.fdm-i:hover, .fdm-i.cur { background: color-mix(in srgb, var(--fc) 6%, #fff); }
.fdm-i:focus-visible { outline: 2px solid var(--fc); outline-offset: -2px; }
.fdm-ii { flex: none; width: 32px; height: 32px; border-radius: 9px; display: flex; align-items: center; justify-content: center; background: var(--fc); color: #fff; }
.fdm-it { min-width: 0; }
.fdm-it b { display: block; font-size: 14px; font-weight: 650; line-height: 1.3; color: #0F172A; }
.fdm-i.cur .fdm-it b { color: var(--fc); }
.fdm-it small { display: block; margin-top: 2px; font-size: 12.5px; line-height: 1.4; color: #64748B; }

.fdm-pf { display: flex; flex-wrap: wrap; align-items: center; gap: 8px 14px; padding: 12px 24px; border-top: 1px solid #E2E8F0; background: #F8FAFC; font-size: 13px; }
.fdm-pf > span { font-size: 11px; font-weight: 800; letter-spacing: .08em; text-transform: uppercase; color: #64748B; }
.fdm-pf a { display: inline-flex; align-items: center; gap: 8px; color: #334155; text-decoration: none; }
.fdm-pf a:hover { color: #003CBE; }
.fdm-pf code { font-size: 12px; background: #fff; border: 1px solid #E2E8F0; border-radius: 5px; padding: 0 5px; }
.fdm-pf .fdm-all { margin-left: auto; font-weight: 700; color: #003CBE; }

@media (max-width: 1279px) {
  .fdm-btn { padding: 0 8px; }
  .fdm-btn.active::after { left: 8px; right: 8px; }
}
@media (max-width: 1180px) {
  .k-wide .fdm-cols { grid-template-columns: repeat(2, minmax(0, 1fr)); }
  .k-plugin .fdm-cols { grid-template-columns: repeat(2, minmax(0, 1fr)); }
  .fdm-pd { grid-column: 1 / -1; justify-self: start; text-align: left; }
}
@media (prefers-reduced-motion: reduce) {
  .fdm-enter-active, .fdm-leave-active, .fdm-chev, .fdm-btn { transition: none; }
}

/* ---- Menu mobile ---- */
.fdm-screen { border-bottom: 1px solid var(--vp-c-divider); }
.fdm-sbtn {
  display: flex; align-items: center; gap: 8px; width: 100%; min-height: 48px; padding: 12px 4px 11px 0;
  font: inherit; font-size: 15px; font-weight: 600; line-height: 24px; color: var(--vp-c-text-1); background: none; border: 0; cursor: pointer; text-align: left;
}
.fdm-sbtn:hover { color: var(--fd-blue, #003CBE); }
.fdm-plus { width: 14px; height: 14px; margin: 0 6px 0 auto; transition: transform .25s; }
.fdm-screen.open .fdm-plus { transform: rotate(45deg); }
.fdm-sitems { display: flex; flex-direction: column; padding: 0 0 12px 4px; }
.fdm-sitems a { display: flex; align-items: center; min-height: 40px; padding: 0 10px; font-size: 14px; line-height: 1.35; color: #334155; text-decoration: none; border-left: 2px solid #E2E8F0; }
.fdm-sitems a:hover { color: var(--fd-blue, #003CBE); }
.fdm-sitems a.cur { color: var(--fd-blue, #003CBE); font-weight: 600; border-left-color: var(--fd-blue, #003CBE); }
.fdm-sh { margin: 10px 0 4px; font-size: 10.5px; font-weight: 800; letter-spacing: .08em; text-transform: uppercase; color: #94A3B8; }
</style>
