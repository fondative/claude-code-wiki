<script setup>
// Manuel d'utilisation, page 2 : le pipeline, phase par phase.
// Généré depuis la planche validée (artifact « Planches menu Fonda-Code ») par scratchpad/scripts/planche2vue2.py.
// La logique d'origine (renderVals) est conservée telle quelle et appelée avec un contexte { state, setState }.
import { reactive, computed, ref, onMounted, onBeforeUnmount } from 'vue'
import { useData, withBase } from 'vitepress'

const { isDark } = useData()
const S = reactive({ sel: 'humain', theme: null, flow: 'mod', menu: false, file: null, open: null, hub: 'direction', slide: 0 })
const ctx = { state: S, setState(o) { Object.assign(S, o) }, props: {} }

function renderVals() {
    const c = (name, plain, by, since) => ({ name, plain, by, since: since || '', hasSince: !!since });
    const P = [
      { key: 'base', title: 'Rien ne démarre sur une base fausse', sentence: 'Configuration, outils et accès sont vérifiés avant tout travail.', controls: [
        c('Configuration validée', 'Une configuration incomplète ou erronée arrête la commande avant qu’elle commence.', 'pre-skill.sh'),
        c('Prérequis vérifiés', 'S’il manque un outil ou l’accès aux dépôts, rien ne démarre.', 'check-prereqs.sh'),
        c('Outillage d’interface hors du projet', 'L’outil de capture d’écran s’installe à part, sans rien ajouter au projet.', 'ui-env.sh'),
        c('Aucun contrôle à l’aveugle', 'Si le contrôle des décisions ne peut pas se faire, la commande est refusée, jamais lancée sans lui.', 'pre-skill.sh', '1.17') ] },
      { key: 'source', title: 'Le code fait ce que la source demande, rien de plus', sentence: 'Chaque exigence a son test, et une note sur 100 le vérifie après livraison.', controls: [
        c('Analyse relue par un second agent', 'Chaque analyse est relue dans le code par un agent qui ne l’a pas écrite, inventaire du code d’abord.', 'analysis-reviewer'),
        c('Analyse testée sur l’application', 'Ce qu’affirme une analyse est joué sur l’application qui tourne ; rien n’est dit prouvé sans un test.', 'analyze-module'),
        c('Découpage des modules fixe', 'Le code se découpe en modules selon une règle écrite ; une relance ne fusionne ni ne scinde rien sans demande.', 'analyze-app'),
        c('Guide tiré du code', 'Un projet sans guide reçoit le sien, extrait de ce que le code fait vraiment.', 'generate-guide', '1.15'),
        c('Plans écrits pour être lus en entier', 'Un plan de tâches et un plan de migration suivent une forme imposée, qu’Insight Hub lit sans rien perdre.', 'plan-tasks, write-migration', '1.15'),
        c('Fraîcheur des analyses', 'Une analyse plus ancienne que le code est signalée avant d’être utilisée.', 'explore-need, write-spec, fix-bug'),
        c('Séquencement', 'Ajouter une fonctionnalité à un module en cours de migration est signalé.', 'explore-need'),
        c('Rien hors source', 'Chaque exigence testée vient de la spécification ; rien n’est inventé.', 'plan-tasks'),
        c('Conformité notée sur 100', 'Après livraison, chaque fonctionnalité reçoit une note sur 100, tests réellement exécutés.', 'conformity-analyst'),
        c('La preuve d’un bug est gardée', 'Un bug corrigé garde le test qui le reproduisait, et la correction ne doit rien changer d’autre.', 'fix-bug, task-reviewer') ] },
      { key: 'relu', title: 'Chaque tâche est testée, puis relue par un relecteur indépendant', sentence: 'Rien n’entre dans le code tant qu’un test échoue ou qu’un défaut sérieux reste.', controls: [
        c('Portes qualité', 'Un test qui ne passe plus, ou une erreur de qualité nouvelle, bloque la tâche.', 'implement-tasks'),
        c('Relecture indépendante, en tours', 'Un relecteur neuf relit chaque tâche ; un défaut sérieux empêche de l’enregistrer.', 'task-reviewer'),
        c('Historique protégé', 'L’historique déjà partagé n’est jamais réécrit.', 'squash-check.sh'),
        c('Reprise sans doublon', 'Un travail interrompu reprend où il s’était arrêté, sans refaire ce qui est fait.', 'resume-check.sh, pr-review.sh') ] },
      { key: 'ecrans', title: 'Les écrans livrés sont identiques à leur référence', sentence: 'Comparés état par état ; ce qui n’a pas pu être comparé est dit.', controls: [
        c('Interface décidée au départ', 'Pour chaque écran, on décide au départ : le reproduire, suivre une maquette ou le concevoir.', 'write-migration, write-spec'),
        c('Référence figée', 'Une maquette est copiée telle que validée ; elle ne peut plus changer après coup.', 'ui-references'),
        c('Interface comparée état par état', 'Chaque état d’écran est comparé à sa référence ; une différence non acceptée garde la tâche ouverte.', 'compare-ui.mjs, implement-tasks'),
        c('Données simulées déclarées', 'Un écran testé avec des données fictives doit le déclarer.', 'extract-ui.mjs'),
        c('Ce qui n’a pas été comparé est dit', 'Ce qui n’a pas pu être comparé est annoncé, jamais passé sous silence.', 'compare-ui.mjs'),
        c('Planche validée avant la fin', 'Les écrans livrés sont montrés à côté de leur référence, et validés, avant la fin.', 'artboard.mjs, implement-tasks') ] },
      { key: 'humain', title: 'Dès qu’il y a un doute, un humain décide', sentence: 'Rien n’est supposé, envoyé ou corrigé sans validation.', controls: [
        c('Questions au client', 'Ce que l’analyse ne permet pas de trancher est posé au client.', 'write-spec'),
        c('Points à confirmer présentés', 'Ce que le code ne tranche pas dans une analyse est présenté avant le développement.', 'analyze-module'),
        c('Source ambiguë arbitrée', 'Deux sources se contredisent : l’utilisateur choisit.', 'plan-tasks'),
        c('Arbitrage humain', 'Après 3 relectures sans accord, un humain tranche.', 'implement-tasks, fix-bug, fix-conformity'),
        c('Seuil de 80', 'Une note encore sous 80 après correction revient à un humain.', 'fix-conformity'),
        c('Bug qualifié avant correction', 'Un bug n’est corrigé qu’une fois son diagnostic validé.', 'fix-bug'),
        c('Revue de code qualifiée', 'Sur une revue de code, rien n’est modifié ni répondu sans confirmation.', 'review-triager, fix-review'),
        c('Décisions tranchées avant le découpage', 'Une fonctionnalité qui a une décision en attente ne se découpe pas en tâches.', 'resolve-decisions, plan-tasks', '1.16'),
        c('Décisions signées', 'Chaque décision dit qui l’a prise, quand, et dans quel cadre.', 'resolve-decisions, write-migration', '1.16'),
        c('Une étape à la fois', 'Le plan n’écrit pas la section d’une fonctionnalité dont une règle attend.', 'write-migration, plan-tasks, pre-skill.sh', '1.17'),
        c('Une décision rouverte se voit', 'Quand le code contredit une décision déjà prise, elle est marquée « remise en cause » et redemandée.', 'analyze-module, resolve-decisions', '1.17') ] },
      { key: 'sensible', title: 'Rien de sensible n’est lu, modifié ou détruit', sentence: 'Secrets, code d’origine, fichiers et production sont protégés.', controls: [
        c('Secrets illisibles', 'Les fichiers de mots de passe et de jetons ne sont jamais lus.', 'guard-paths.sh'),
        c('Code d’origine et guides en lecture seule', 'Le code d’origine et les guides ne sont jamais modifiés.', 'guard-paths.sh'),
        c('Pas de suppression massive', 'Les suppressions massives de fichiers sont refusées.', 'block-rm.sh'),
        c('Identifiants jamais écrits', 'Les identifiants de connexion ne sont écrits nulle part, et sont masqués sur les captures.', 'ui-references, pr-review.sh'),
        c('Base de test lue, jamais modifiée', 'Un test ne fait que lire la base, et ne s’adresse qu’à l’application de test.', 'analyze-module'),
        c('Jamais la production', 'Un test qui modifie des données attend la confirmation qu’on n’est pas en production.', 'ui-references, analyze-module') ] },
      { key: 'wiki', title: 'Insight Hub n’affiche aucun chiffre faux', sentence: 'Chaque nombre est recalculé à chaque génération.', controls: [
        c('Chaque chiffre recalculé', 'Chaque nombre affiché est recalculé ; un seul faux, et Insight Hub n’est pas publié.', 'docs:verify'),
        c('Couleurs et styles contrôlés', 'La lisibilité des couleurs et la cohérence des styles sont vérifiées à chaque génération.', 'docs:audit'),
        c('Rien des sources n’est perdu', 'Une section écrite qu’Insight Hub afficherait vide, ou un plan lu en partie, bloque la publication.', 'docs:verify', '1.15'),
        c('Aucune section vide', 'Une page ne montre jamais un titre suivi de rien.', 'docs:verify', '1.15'),
        c('Aucun signal trompeur', 'Une couleur de réussite n’apparaît que si c’est vrai.', 'tests.sh', '1.15'),
        c('Une page ne se contredit pas', 'Un titre suit son badge, un nombre annoncé est le nombre listé.', 'docs:verify', '1.16'),
        c('Chaque écart dit où il en est', 'À arbitrer, à corriger ou corrigé, et qui l’a décidé : chaque écart l’affiche.', 'docs:verify', '1.15'),
        c('Décisions et blocage d’accord', 'La page « Décisions » et le blocage du découpage lisent le même calcul.', 'docs:verify', '1.16'),
        c('Tâches à reprendre signalées', 'Quand le plan change après l’écriture des tâches, la fonctionnalité l’affiche.', 'docs:verify', '1.17') ] }
    ];
    const L = withBase('/exemple-fonda-code-modernisation'), E = withBase('/exemple-fonda-code-evolution');
    const C = (t, note) => ({ k: 'cmd', t, note }), A = (t, note) => ({ k: 'agent', t, note }), V = (note) => ({ k: 'you', t: 'Vous', note });
    const chips = (arr) => arr.map((c, j) => ({ t: c.t, cls: 'tl-k ' + c.k, note: c.note || '', hasNote: !!c.note, hasSep: j > 0 }));
    const S = (title, chain, from, guard, doc, path, contains, why, link, ok) => ({ title, chain: chips(chain), from, guard, doc, path, contains, why, link, docCls: ok ? 'tl-doc ok' : 'tl-doc' });
    const PH = (n, name, tag, steps, ok) => ({ isPhase: true, isGate: false, n, name, tag, hasTag: !!tag, cls: (ok ? 'ph ok' : 'ph') + ' ph-' + n, steps: steps.map((s, i) => ({ ...s, sub: n + '.' + (i + 1), hasSub: steps.length > 1, sepCls: i > 0 ? 'st st-next' : 'st' })) });
    const G = (who, blocks, note) => ({ isPhase: false, isGate: true, chain: chips([C('resolve-decisions'), V(who)]), blocks, note });
    const ANALYSE = 'Les règles métier, les écrans et leurs états, les flux pas à pas.';
    const RELU = 'Relue par un agent qui ne l’a pas écrite, puis vérifiée sur l’application.';
    const impl = (src, lt, ld) => [
      S('Découper en tâches', [C('plan-tasks')], src, 'Chaque critère vient de la source : rien n’est inventé.', 'Le plan de tâches', 'tasks/<périmètre>_<fonctionnalité>.md', 'Les tâches et leurs critères d’acceptation, chacun relié à sa source.', 'Définir « terminé » avant d’écrire le code : chaque critère devient un test.', lt),
      S('Tester d’abord, coder, faire relire', [C('implement-tasks', 'TDD'), A('task-reviewer', 'à chaque tâche'), V('après 3 tours')], 'le plan de tâches', 'Un défaut sérieux bloque l’enregistrement.', 'Le code et son suivi', 'commits + tasks/….done.md', 'Un commit par tâche, et le journal des tests et des relectures.', 'Prouver que chaque tâche a été testée et relue, et reprendre sans rien refaire.', ld)
    ];
    const qual = (lk) => [S('Noter, corriger, renoter', [A('conformity-analyst', 'V1, d’office'), C('fix-conformity'), C('check-conformity', 'V2'), V('sous 80')], 'le code et son suivi', 'Les tests sont réellement exécutés.', 'Le rapport de conformité', 'reports/…_CONFORMITY_REPORT.md', 'La note sur 100, le détail par critère, les points à corriger.', 'Une qualité mesurée, pas déclarée. Sous 80, un humain décide.', lk, true)];
    const MOD = [
      PH('1', 'Connaître l’existant', '', [S('Comprendre le code existant', [C('analyze-app'), C('analyze-module', '×4 en parallèle'), A('analysis-reviewer')], 'le code legacy', RELU, 'L’analyse du module', 'analyses/<module>.md', ANALYSE, 'Savoir exactement ce que fait l’existant avant de le réécrire.', L + '/modules/01_static_content-functional')]),
      G('confirmez les règles', 'bloque write-migration', 'Tant qu’une règle de l’analyse attend « à confirmer », write-migration n’écrit pas la section de cette fonctionnalité.'),
      PH('2', 'Planifier la migration', '', [S('Écrire ce qui change et ce qui reste', [C('write-migration')], 'l’analyse du module', 'Seules les sections prêtes sont écrites : une fonctionnalité qui attend patiente, les autres avancent.', 'Le plan de migration', 'migrations/<module>.md', 'Ce qui change, ce qui reste, et la décision prise pour chaque écart.', 'Ne rien laisser au hasard : aucun écart n’est reproduit ou corrigé sans décision.', L + '/modules/01_static_content-migration')]),
      G('tranchez écarts, défauts, questions', 'bloque plan-tasks et implement-tasks', 'Tant qu’un point attend, rien ne se découpe ni ne se code. Une règle jugée non voulue fait reprendre le plan de migration.'),
      PH('3', 'Implémentation', 'commun aux deux parcours', impl('le plan de migration', L + '/modernisation/01_static_content/02_public_page-back', L + '/modernisation/01_static_content/02_public_page')),
      PH('4', 'Qualité', 'commun aux deux parcours', qual(L + '/modernisation/01_static_content/02_public_page-conformity'), true)
    ];
    const EVO = [
      PH('1', 'Connaître l’existant', 'une fois, au démarrage', [S('Comprendre le projet existant', [C('analyze-app'), C('analyze-module all', '×4 en parallèle'), A('analysis-reviewer')], 'le code du projet', RELU, 'L’analyse du module', 'analyses/<module>.md', ANALYSE, 'Connaître l’existant pour mesurer l’impact de chaque demande.', E + '/modules/01_tasks-functional')]),
      PH('2', 'Cadrer et spécifier', 'pour chaque demande', [
        S('Cadrer la demande', [C('explore-need'), V('choisissez l’approche')], 'le brouillon du client', 'Deux ou trois approches comparées avant d’en retenir une.', 'Le besoin cadré', 'needs/explored/<besoin>.md', 'Le périmètre, l’approche retenue et celles écartées, les fonctionnalités.', 'Se mettre d’accord sur ce qu’on fait, avant de le spécifier.', E + '/modules/01_gestion_priorites_echeances'),
        S('Spécifier et mesurer l’impact', [C('write-spec')], 'le besoin cadré', 'Ce que le code ne tranche pas est posé au client ; ce qui doit continuer de marcher devient des tests.', 'La spécification', 'specs/<besoin>.md', 'Les fonctionnalités, leur impact sur l’existant, les questions au client.', 'Ne rien casser : l’impact devient des tests de non-régression.', E + '/modules/01_gestion_priorites_echeances-migration')
      ]),
      G('répondez aux questions', 'bloque plan-tasks et implement-tasks', 'Tant qu’une question au client ou un point « à préserver » attend, rien ne se découpe ni ne se code.'),
      PH('3', 'Implémentation', 'commun aux deux parcours', impl('la spécification', E + '/modernisation/01_gestion_priorites_echeances/02_task_priority-todo_list', E + '/modernisation/01_gestion_priorites_echeances/01_test_foundation')),
      PH('4', 'Qualité', 'commun aux deux parcours', qual(E + '/modernisation/01_gestion_priorites_echeances/01_test_foundation-conformity'), true)
    ];
    const tl = this.state.flow === 'evo' ? EVO : MOD;
    const HL = withBase('/exemple-fonda-code-modernisation');
    const HS = [
      ['direction', 'Vue Direction', 'Où en est le projet ?', '/', [
        ['direction', 'Où en est la migration : livré, engagé, à cadrer'],
        ['direction-chantiers', 'L’avancement par chantier'],
        ['direction-qualite', 'La qualité mesurée, et ce qui demande une décision']]],
      ['suivi', 'Suivi', 'Où en est chaque fonctionnalité ?', '/modernisation/', [
        ['suivi', 'Vue Delivery : les cinq étapes du pipeline'],
        ['suivi-progression', 'La progression : tâches faites, par chantier'],
        ['suivi-couplage', 'La distribution du couplage'],
        ['suivi-tableau', 'Le tableau des fonctionnalités : étape, tâches, tests, conformité'],
        ['suivi-chantiers', 'Les chantiers et la répartition de leurs fonctionnalités']]],
      ['cartographie', 'Cartographie', 'Ce qui dépend de quoi, et par quoi commencer ?', '/mapping/', [
        ['cartographie', 'Prêts à démarrer, boucles de dépendances, reste à faire'],
        ['carto-arbre', 'L’arbre fonctionnel'],
        ['carto-graphe', 'Le graphe des dépendances et les boucles de couplage'],
        ['carto-vagues', 'Les vagues de migration']]],
      ['fonctionnalite', 'Fiche fonctionnalité', 'Qu’est-ce qui a été fait, testé et relu ?', '/modernisation/01_static_content/02_public_page', [
        ['fiche', 'La fiche : la chaîne de production'],
        ['fiche-migration', 'Le plan de migration du module'],
        ['fiche-taches', 'Le plan de tâches : chaque critère et sa source'],
        ['fiche-relecture', 'Les commits et les tours de relecture'],
        ['fiche-interface', 'L’interface : référence et livré comparés'],
        ['fiche-conformite', 'Le rapport de conformité']]],
      ['decisions', 'Décisions', 'Qu’est-ce qui attend une décision ?', '/modules/03_regions-decisions', [
        ['decisions-regions', 'Régions : les décisions en attente'],
        ['decisions-categories', 'Catégories : les décisions du module']]],
      ['analyses', 'Analyses et spécifications', 'Que fait le système, et comment ?', '/analyses/', [
        ['analyses', 'Le sommaire des analyses'],
        ['analyses-module', 'L’analyse fonctionnelle d’un module'],
        ['analyses-acteurs', 'Les acteurs et leurs droits'],
        ['analyses-sante', 'La santé du code']]],
      ['harness', 'Harness', 'Comment le travail est-il produit ?', '/modernisation/claude-harness', [
        ['harness', 'Le harnais, en tête de page'],
        ['harness-capacites', 'Ce que Fonda-Code sait faire'],
        ['harness-gardefous', 'Les garde-fous'],
        ['harness-workflows', 'Les workflows'],
        ['harness-plugin', 'Le plugin, dossier par dossier']]],
      ['journal', 'Journal', 'Que s’est-il passé, et quand ?', '/modernisation/changelog', [
        ['journal', 'Le journal du projet']]]
    ];
    const hk = this.state.hub || 'direction';
    const hc = HS.find((x) => x[0] === hk) || HS[0];
    const hn = hc[4].length;
    const hi = Math.min(this.state.slide || 0, hn - 1);
    const hsl = hc[4][hi];
    const hub = {
      screens: HS.map((x) => ({ label: x[1], q: x[2], count: x[4].length > 1 ? x[4].length + ' vues' : '1 vue', on: x[0] === hk, cls: x[0] === hk ? 'sel' : '', pick: () => this.setState({ hub: x[0], slide: 0 }) })),
      cur: { label: hc[1], link: HL + hc[3] },
      slide: { img: withBase('/fonda-code/captures/' + hsl[0] + '.jpg'), caption: hsl[1], alt: 'Capture d’Insight Hub, ' + hc[1] + ' : ' + hsl[1] },
      multi: hn > 1,
      pos: (hi + 1) + ' / ' + hn,
      prev: () => this.setState({ slide: (hi + hn - 1) % hn }),
      next: () => this.setState({ slide: (hi + 1) % hn }),
      dots: hc[4].map((s, i) => ({ cls: i === hi ? 'on' : '', label: 'Vue ' + (i + 1) + ' : ' + s[1], pick: () => this.setState({ slide: i }) }))
    };
    const sel = this.state.sel;
    const theme = this.state.theme ?? (this.props.theme ?? 'clair');
    const isDark = theme !== 'clair';
    const cls = {}, pick = {};
    P.forEach((p) => { cls[p.key] = p.key === sel ? 'sel' : ''; pick[p.key] = () => this.setState({ sel: p.key }); });
    return {
      cls, pick,
      cur: P.find((p) => p.key === sel),
      isDark, isLight: !isDark,
      themeCls: isDark ? 'th-dark' : 'th-light',
      swLabel: isDark ? 'Passer en mode clair' : 'Passer en mode sombre',
      toggle: () => this.setState({ theme: isDark ? 'clair' : 'sombre' }),
      menu: {
        open: this.state.menu,
        cls: this.state.menu ? 'on open' : 'on',
        toggle: () => this.setState({ menu: !this.state.menu }),
        show: () => this.setState({ menu: true }),
        hide: () => this.setState({ menu: false })
      },
      tl,
      hub,
      flow: {
        isMod: this.state.flow === 'mod',
        isEvo: this.state.flow === 'evo',
        clsMod: this.state.flow === 'mod' ? 'sel' : '',
        clsEvo: this.state.flow === 'evo' ? 'sel' : '',
        pickMod: () => this.setState({ flow: 'mod', file: null }),
        pickEvo: () => this.setState({ flow: 'evo', file: null })
      }
    };
  }

const v = computed(() => {
  const r = renderVals.call(ctx)
  r.themeCls = isDark.value ? 'th-dark' : 'th-light'
  return r
})

// « Sur cette page » : la section visible est mise en avant, et sa puce reste visible dans la barre mobile
const root = ref(null)
let spy = null
function onParcours(e) { if (e.detail === 'evo' || e.detail === 'mod') S.flow = e.detail }
onMounted(() => {
  const el = root.value
  const q = new URLSearchParams(location.search).get('parcours')
  if (q === 'evo' || q === 'mod') S.flow = q
  window.addEventListener('fonda-parcours', onParcours)
  if (!el || !('IntersectionObserver' in window)) return
  const links = [...el.querySelectorAll('.otl-l a')]
  const byId = new Map(links.map((a) => [a.getAttribute('href').slice(1), a]))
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
  byId.forEach((_, id) => { const s = el.querySelector('#' + CSS.escape(id)); if (s) spy.observe(s) })
})
onBeforeUnmount(() => { spy && spy.disconnect(); window.removeEventListener('fonda-parcours', onParcours) })
</script>

<template>
<div ref="root" :class="'fc ' + v.themeCls">
  <div class="body doc">
    <main class="ct">
      <p class="crumb"><a :href="withBase('/')">Plugin Fonda-Code</a><span aria-hidden="true">›</span><a :href="withBase('/fonda-code/manuel/')">Manuel d'utilisation</a><span aria-hidden="true">›</span><span>Pipeline</span></p>
      <nav class="mtabs" aria-label="Manuel d'utilisation">
        <a :href="withBase('/fonda-code/manuel/')"><i>1</i>Vue d'ensemble</a>
        <a class="cur" aria-current="page" :href="withBase('/fonda-code/manuel/pipeline')"><i>2</i>Pipeline</a>
        <a :href="withBase('/fonda-code/manuel/qualite')"><i>3</i>Contrôle qualité</a>
        <a :href="withBase('/fonda-code/manuel/structure')"><i>4</i>Structure du plugin</a>
        <a :href="withBase('/fonda-code/manuel/modeles')"><i>5</i>Stratégie de modèles</a>
      </nav>
      <header class="dh">
        <span class="chip"><i aria-hidden="true"></i>Plugin Fonda-Code 1.19.0</span>
        <h1>Le pipeline, phase par phase</h1>
        <p class="lead">Pour chaque phase : ce qui entre, la commande, ce qui sort et ce que vous décidez. Les phases 1 et 2 dépendent de l'entrée ; l'implémentation et la qualité sont communes aux deux parcours.</p>
      </header>

      <h2 id="preparer">Phase 0 · Préparer</h2>
      <div class="stp" style="--pc:#64748B">
        <div class="stp-h"><span class="n">0</span><b>Configurer le workspace</b><span class="tag2">les deux parcours</span></div>
        <div class="stp-g">
          <div><em>Entrée</em>Le dossier de travail, le jeton git déclaré</div>
          <div><em>Commande</em><code>onboarding</code>, puis <code class="w">generate-guide &lt;cible&gt;</code> si le projet n'a pas de guide</div>
          <div><em>Sortie</em>Le <code>.conf</code> du workspace ; les cibles clonées au premier appel</div>
          <div class="you"><em>Vous décidez</em>Type de projet, emplacement du code, guide, dossiers, premier besoin</div>
        </div>
      </div>

      <h2 id="connaitre">Phase 1 · Connaître l'existant</h2>
      <div class="blk">
        <div class="stp" style="--pc:#3B6EDF">
          <div class="stp-h"><span class="n">1a</span><b>La carte de l'application</b><span class="tag2">les deux parcours</span></div>
          <div class="stp-g">
            <div><em>Entrée</em>Le legacy (modernisation) ou les cibles (évolution)</div>
            <div><em>Commande</em><code>analyze-app</code></div>
            <div><em>Sortie</em><code>main.md</code> : contexte et stack, modules et flux, intégrations, acteurs et droits, audit</div>
            <div class="you"><em>Vous décidez</em>Rien : le découpage suit une règle en 7 points, puis reste figé</div>
          </div>
        </div>
        <div class="stp" style="--pc:#3B6EDF">
          <div class="stp-h"><span class="n">1b</span><b>L'analyse d'un module, relue et testée</b><span class="tag2">modernisation : au fil de l'eau · évolution : <code>all</code>, une fois</span></div>
          <div class="stp-g">
            <div><em>Entrée</em><code>main.md</code> et le code du module</div>
            <div><em>Commande</em><code class="w">analyze-module &lt;module_id…&gt; | all</code></div>
            <div><em>Sortie</em><code>&lt;module_id&gt;.md</code> en 8 sections ; les tests joués dans <code class="p"None>verification/&lt;module_id&gt;/</code></div>
            <div class="you"><em>Vous décidez</em>Les règles « à confirmer », lors de la relecture métier</div>
          </div>
          <div class="stp-b"><ul>
            <li>Plusieurs modules partent en parallèle, par lots de 4 sous-agents <code>module-analyst</code> ; un seul module est analysé par la session.</li>
            <li>Un <code>analysis-reviewer</code> relit chaque analyse en contexte neuf : il inventorie d'abord le code à l'aveugle, puis vérifie chaque point écrit.</li>
            <li>Quand une application de test est disponible, les scénarios y sont joués ; chaque test est marqué <code>prouvé</code>, <code>contredit</code> ou <code class="w">non testé</code> dans <code>results.md</code>. Sinon, l'analyse est « relue, non testée ».</li>
            <li>Une règle est <code>*observé*</code> quand le code l'établit, <code class="w">*à confirmer*</code> quand l'intention métier est incertaine, le comportement ambigu ou un défaut constaté.</li>
          </ul></div>
        </div>
        <p class="src-note">En évolution, plus jamais d'analyse complète après le setup : le contrôle de fraîcheur propose seulement de relancer les modules en retard sur le code. Sur un dépôt vide, il n'y a rien à analyser.</p>
      </div>

      <div class="gate-row"><i>Porte</i>Modernisation : une feature dont une règle est encore « à confirmer » n'est pas écrite par <code>write-migration</code>. Les autres partent.</div>

      <h2 id="cadrer">Phase 2 · Planifier la migration, ou cadrer et spécifier</h2>
      <div class="blk">
        <div class="stp" style="--pc:#2A5BD7">
          <div class="stp-h"><span class="n">2</span><b>Planifier la migration</b><span class="tag2">modernisation</span></div>
          <div class="stp-g">
            <div><em>Entrée</em>L'analyse du module, <code>main.md</code>, la stack des cibles</div>
            <div><em>Commande</em><code class="w">write-migration &lt;module_id&gt;</code></div>
            <div><em>Sortie</em><code class="p"None>{MIGRATION_PATH}/&lt;module_id&gt;.md</code></div>
            <div class="you"><em>Vous décidez</em>Les transpositions, chaque écart au legacy, l'approbation du plan</div>
          </div>
          <div class="stp-b">
            <p>Le plan s'ouvre sur les transpositions techniques <code>TR-&lt;NN&gt;</code>, puis les décisions structurantes <code>D-A</code>…, puis une section par feature : description, baseline résumée, delta, écarts au legacy, mapping vers la cible.</p>
            <div class="ecart">
              <div class="ec-h"><span class="ec-id">E01</span><div><b>Anatomie d'un écart</b><span>Un exemple réel : le module Catégories du cas modernisation</span></div><a class="cas" :href="withBase('/exemple-fonda-code-modernisation/modules/02_categories-migration')" target="_blank" rel="noopener">Voir le plan ↗</a></div>
              <div class="ec-g">
                <div class="ec-hd"><span>Champ</span><span>Dans l'exemple</span><span>Valeurs possibles</span></div>
                <div class="ec-r"><b>Comportement legacy</b><span>Un slug déjà pris est accepté sans avertissement<small>source : <code class="p"None>admin/category-create.php:38-51</code></small></span><span class="ec-free">Ce que fait le legacy, avec sa source</span></div>
                <div class="ec-r"><b>Nature</b><span>Intégrité des données</span><span><span class="ch">Bug</span><span class="ch">Sécurité</span><span class="ch on">Intégrité des données</span><span class="ch">Libellé</span><span class="ch">Interface</span><span class="ch">Performance</span><span class="ch">Autre</span></span></div>
                <div class="ec-r"><b>Proposition</b><span>Slug unique, contrainte en base ; un doublon est refusé (409)</span><span class="ec-free">Ce que la cible ferait</span></div>
                <div class="ec-r"><b>Recommandation</b><span>Corriger</span><span><span class="ch on">Corriger</span><span class="ch">Reproduire</span><span class="ch">Sans objet (TR-&lt;NN&gt;)</span></span></div>
                <div class="ec-r ec-dec"><b>Décision</b><span><code class="w">Corriger : slug unique</code><small>— décidé par PO et Tech lead, 2026-11-25, atelier métier</small></span><span><span class="ch">À arbitrer</span><span class="ch">Reproduire</span><span class="ch on">Corriger : …</span><small class="ec-cadre">Cadre : <span class="ch on">atelier métier</span><span class="ch">arbitrage technique</span><span class="ch">recommandation acceptée</span></small></span></div>
              </div>
            </div>
            <p>« Un report n'est pas une décision » : un écart encore <code class="w">À arbitrer</code> bloque la phase 3.</p>
          </div>
        </div>
        <div class="stp" style="--pc:#C81E5B">
          <div class="stp-h"><span class="n">2</span><b>Cadrer et spécifier</b><span class="tag2">évolution, ou enrichissement d'un module migré</span></div>
          <div class="stp-g">
            <div><em>Entrée</em>Votre brouillon, déposé dans <code class="p"None>{NEEDS_PATH}/drafts/</code> (jamais modifié)</div>
            <div><em>Commande</em><code class="w">explore-need &lt;brouillon.md&gt;</code>, puis <code class="w">write-spec &lt;need_id&gt; [impact]</code></div>
            <div><em>Sortie</em>Le besoin exploré, puis <code class="p"None>{SPEC_PATH}/&lt;need_id&gt;.md</code></div>
            <div class="you"><em>Vous décidez</em>L'approche parmi 2 ou 3, les features, chaque question ouverte</div>
          </div>
          <div class="stp-b">
            <p>La spec a une section propre : <b>Impact sur l'existant</b>. Chaque élément touché porte un statut (<code>modifié</code>, <code>couvert</code>, <code>impacté</code>, <code class="w">impacté, non vérifiable</code>, <code>consommé</code>), et la liste <b>« À préserver »</b> deviendra des tests de non-régression. Avec l'argument <code>impact</code>, seule l'étude d'impact est écrite, pour chiffrer avant de spécifier.</p>
          </div>
        </div>
      </div>

      <div class="gate-row"><i>Porte</i>Les deux parcours : <code>plan-tasks</code> et <code>implement-tasks</code> refusent une feature qui attend une décision. On la lève avec <code>resolve-decisions</code>.</div>
      <div class="blk">
        <p><code class="w">resolve-decisions &lt;scope_id&gt; [feature_id]</code> traite d'abord les décisions communes au module, puis les features dont le plan est à écrire ou à refaire, puis celles dont le plan est prêt mais qui attendent une décision avant le découpage. Une fonctionnalité à la fois, quatre questions au plus. Les réponses sont écrites dans le document source :</p>
        <ul>
          <li>un écart : <code class="w">Corriger : …</code> ou <code>Reproduire</code> — décidé par l'auteur, à une date, dans un cadre ;</li>
          <li>une règle confirmée : <code class="w">*observé — confirmé par &lt;auteur&gt;, &lt;date&gt;*</code> ;</li>
          <li>une question : « Tranché par &lt;auteur&gt;, &lt;date&gt; : … ».</li>
        </ul>
        <p>Les autres blocages et leur remède sont dans <a :href="withBase('/fonda-code/manuel/structure')">Structure du plugin</a>.</p>
      </div>

      <h2 id="implementation">Phase 3 · Implémentation</h2>
      <div class="blk">
        <div class="stp" style="--pc:#003CBE">
          <div class="stp-h"><span class="n">3a</span><b>Découper en tâches</b><span class="tag2">commun aux deux parcours</span></div>
          <div class="stp-g">
            <div><em>Entrée</em>Le plan de migration ou la spec, le guide de la cible, le code cible</div>
            <div><em>Commande</em><code class="w">plan-tasks &lt;scope_id&gt; [feature_id]</code></div>
            <div><em>Sortie</em><code class="p"None>{TASKS_PATH}/&lt;scope_id&gt;_&lt;feature_id&gt;.md</code></div>
            <div class="you"><em>Vous décidez</em>Une source ambiguë ; l'absence de guide</div>
          </div>
          <div class="stp-b"><ul>
            <li>Une tâche porte un comportement, jamais une couche isolée. Un plan issu d'une migration suit le big bang par sous-domaine ; un plan issu d'une spec, le Walking Skeleton.</li>
            <li>Chaque critère d'acceptation est testable et cite sa source. Un écart « Corriger » donne un critère du comportement corrigé ; « Reproduire », un critère de caractérisation ; « À préserver », un critère de non-régression.</li>
            <li>Le plan garde l'empreinte de la section du document source, spec ou plan de migration : si elle change, l'implémentation le détecte.</li>
          </ul></div>
        </div>
        <div class="stp" style="--pc:#00287F">
          <div class="stp-h"><span class="n">3b</span><b>Coder en TDD</b><span class="tag2">commun aux deux parcours</span></div>
          <div class="stp-g">
            <div><em>Entrée</em>Le plan de tâches</div>
            <div><em>Commande</em><code class="w">implement-tasks &lt;scope_id&gt; [feature_id [task_id]]</code></div>
            <div><em>Sortie</em>Code et tests dans les cibles, un commit par tâche ; <code>.progress.md</code> puis <code>.done.md</code></div>
            <div class="you"><em>Vous décidez</em>Les commandes de test de la cible, une dérive du plan, les défauts restants après 3 tours</div>
          </div>
        </div>
        <div class="flow">
          <div class="ph" style="--pc:#C81E5B"><span class="n">Red</span><b>Un test qui échoue</b><ul><li>Écrit depuis les AC</li><li>Échoue pour la bonne raison</li></ul></div>
          <div class="ph" style="--pc:#2A5BD7"><span class="n">Green</span><b>Le code minimal</b><ul><li>Aucune régression par rapport à la baseline</li></ul></div>
          <div class="ph" style="--pc:#003CBE"><span class="n">Refactor</span><b>Même comportement</b><ul><li>Puis les portes qualité : tests, lint, typecheck</li></ul></div>
          <div class="ph" style="--pc:#00287F"><span class="n">Relecture · commit</span><b>Un regard neuf</b><ul><li><code>task-reviewer</code>, 3 tours au plus</li><li>Un commit par tâche</li></ul></div>
        </div>
        <div class="msg tip"><span class="mi"><svg class="ic sm" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"></path><path d="m9 12 2 2 4-4"></path></svg></span><div><b class="mt">Conseil : une branche dédiée</b>Créez la branche de la feature avant <code>implement-tasks</code> : le plugin prévient s'il est sur <code>main</code> ou <code>master</code>, mais ne la crée pas. En fin de feature, les commits des tâches sont regroupés en un seul par dépôt, après vérification ; jamais de push forcé. Une commande interrompue repart de la première tâche non terminée.</div></div>
      </div>

      <h2 id="qualite">Phase 4 · Qualité</h2>
      <div class="stp" style="--pc:#00287F">
        <div class="stp-h"><span class="n">4</span><b>Noter, corriger, renoter</b><span class="tag2">commun aux deux parcours</span></div>
        <div class="stp-g">
          <div><em>Entrée</em>Le plan, le <code>.done.md</code>, la source, le guide et le code</div>
          <div><em>Commande</em><code>check-conformity</code> ; <code>fix-conformity</code> pour les issues Critical et High</div>
          <div><em>Sortie</em>Un rapport noté sur 100 (V1, puis V2…) ; un commit par issue corrigée</div>
          <div class="you"><em>Vous décidez</em>La liste des issues à corriger ; la suite si la V2 reste sous 80</div>
        </div>
        <div class="stp-b"><p>La V1 part d'office à la fin de l'échange qui finalise la feature. Pour une feature à écrans, lancez <code>check-conformity</code> vous-même : il rejoue d'abord les écrans. Le détail de la note est dans <a :href="withBase('/fonda-code/manuel/qualite')">Contrôle qualité</a>.</p></div>
      </div>

      <h2 id="tout-moment">À tout moment</h2>
        <div class="any">
          <div class="any-h"><span class="ico"><svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="10"></circle><path d="M12 6v6l4 2"></path></svg></span><p><span class="ey">À tout moment</span><b>Trois commandes, quelle que soit l'entrée</b><span>Modernisation ou évolution, avant comme après la livraison : elles s'utilisent sans attendre une phase.</span></p></div>
          <div class="any-g">
            <div class="any-c">
              <div class="top"><span class="ico"><svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="m8 2 1.88 1.88"></path><path d="M14.12 3.88 16 2"></path><path d="M9 7.13v-1a3 3 0 1 1 6 0v1"></path><path d="M12 20c-3.3 0-6-2.7-6-6v-3a4 4 0 0 1 4-4h4a4 4 0 0 1 4 4v3c0 3.3-2.7 6-6 6"></path><path d="M12 20v-9"></path></svg></span><code>fix-bug</code></div>
              <h3>Un bug constaté</h3>
              <dl>
                <dt>Quand</dt><dd>Sur une fonctionnalité livrée, ou hors plan, sur un module existant.</dd>
                <dt>Ce qu'il fait</dt><dd>Qualifie le bug contre le plan ou l'analyse du module, et vous le fait valider. Puis le test qui reproduit le bug d'abord, le correctif ensuite, relu par <code>task-reviewer</code>.</dd>
                <dt>Ce qui reste</dt><dd>Un commit par bug, consigné dans <code>.bugs.md</code>.</dd>
              </dl>
              <p class="ex">fix-bug 01_static_content 02_public_page<br>fix-bug "&lt;description du bug&gt;"</p>
            </div>
            <div class="any-c">
              <div class="top"><span class="ico"><svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><circle cx="18" cy="18" r="3"></circle><circle cx="6" cy="6" r="3"></circle><path d="M13 6h3a2 2 0 0 1 2 2v7"></path><path d="M6 9v12"></path></svg></span><code>fix-review</code></div>
              <h3>La review d'une PR ou d'une MR</h3>
              <dl>
                <dt>Quand</dt><dd>À chaque tour de review, sur GitHub ou GitLab : la plateforme est déduite du dépôt.</dd>
                <dt>Ce qu'il fait</dt><dd>Regroupe les commentaires par cause, fait qualifier chaque groupe par un <code>review-triager</code> en contexte neuf, puis corrige en TDD ce qui est fondé.</dd>
                <dt>Ce qui reste</dt><dd>Un commit par groupe ; le push et les réponses, seulement après votre accord.</dd>
              </dl>
              <p class="ex">fix-review<br>fix-review &lt;pr_number | url&gt;</p>
            </div>
            <div class="any-c">
              <div class="top"><span class="ico"><svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><rect x="2" y="3" width="20" height="14" rx="2"></rect><path d="M8 21h8"></path><path d="M12 17v4"></path></svg></span><code>ui-references</code></div>
              <h3>Un écran nouveau ou modifié</h3>
              <dl>
                <dt>Quand</dt><dd>Après une nouvelle maquette, ou quand l'écran du legacy a changé.</dd>
                <dt>Ce qu'il fait</dt><dd>Refait les références d'écran : captures ou maquettes, état par état, puis la comparaison avec l'écran livré.</dd>
                <dt>Ce qui reste</dt><dd>Des références à jour et une planche de comparaison.</dd>
              </dl>
              <p class="ex">ui-references &lt;module_id | need_id&gt; [feature_id]</p>
            </div>
          </div>
        </div>

      <p class="verif">Vérifié contre le plugin fonda-code 1.19.0 (SKILL.md des skills concernées, review-grid.md, pre-skill.sh), le 27 novembre 2026.</p>

      <nav class="pn" aria-label="Pages du manuel">
        <a :href="withBase('/fonda-code/manuel/')"><span>← Précédent</span><b>Vue d'ensemble</b></a>
        <a class="nx" :href="withBase('/fonda-code/manuel/qualite')"><span>Suivant →</span><b>Contrôle qualité</b></a>
      </nav>
    </main>
    <aside class="otl" aria-label="Sur cette page">
      <p class="otl-t">Sur cette page</p>
      <nav class="otl-l">
        <a class="cur" href="#preparer">Phase 0 · Préparer</a>
        <a href="#connaitre">Phase 1 · Connaître l'existant</a>
        <a href="#cadrer">Phase 2 · Planifier la migration, ou cadrer et spécifier</a>
        <a href="#implementation">Phase 3 · Implémentation</a>
        <a href="#qualite">Phase 4 · Qualité</a>
        <a href="#tout-moment">À tout moment</a>
      </nav>
      <div class="otl-box">
        <p class="otl-t" style="margin:0">Les cas réels</p>
        <a :href="withBase('/exemple-fonda-code-modernisation/')" target="_blank" rel="noopener">Modernisation ↗</a>
        <a :href="withBase('/exemple-fonda-code-evolution/')" target="_blank" rel="noopener">Évolution ↗</a>
      </div>
    </aside>
  </div>
</div>
</template>

<style scoped src="./fonda-theme.css"></style>
<style scoped>


.hero{border:1px solid var(--card-b);border-radius:20px;padding:36px 36px 32px;background:var(--hero);display:flex;flex-direction:column;gap:16px;box-shadow:var(--shadow)}
.chip{align-self:flex-start;display:inline-flex;align-items:center;gap:8px;font-size:12px;font-weight:600;color:var(--t2);background:var(--bg-elv);border:1px solid var(--div);border-radius:999px;padding:6px 12px}
.chip i{width:8px;height:8px;border-radius:50%;background:linear-gradient(135deg,#00287F,#2563eb)}
.sub{font-size:24px;line-height:1.3;font-weight:700;margin:0;background:linear-gradient(135deg,var(--na),var(--nb));-webkit-background-clip:text;background-clip:text;-webkit-text-fill-color:transparent}
.one{font-size:17px;line-height:1.65;color:var(--t1);margin:0;max-width:760px}
.ctas{display:flex;flex-wrap:wrap;gap:10px;margin-top:4px}
.kp{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,138px),1fr));gap:10px}
.kp .stat{flex-direction:row;align-items:center;gap:12px}
.kp .stat div{display:flex;flex-direction:column}
.kp .stat b{font-size:24px}
.kp .ico{width:38px;height:38px}
.atout{background:var(--card);border:1px solid var(--card-b);border-radius:14px;padding:18px 20px;display:flex;flex-direction:column;gap:10px}
.atout .hd{display:flex;align-items:center;gap:12px}
.pf{align-self:flex-start;display:inline-flex;align-items:center;gap:6px;font-size:12px;font-weight:700;color:var(--accent);background:var(--accent-soft);border-radius:999px;padding:4px 10px}
.role{background:var(--card);border:1px solid var(--card-b);border-radius:14px;padding:16px 18px;display:flex;flex-direction:column;gap:10px}
.role ul{margin:0;padding-left:18px;font-size:13.5px;line-height:1.65;color:var(--t2)}
.pr{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,210px),1fr));gap:10px}
.pr button{font:inherit;cursor:pointer;min-height:44px;text-align:left;background:var(--card);border:1px solid var(--card-b);border-radius:12px;padding:12px 14px;color:var(--t1);display:flex;gap:12px;align-items:flex-start}
.pr button div{display:flex;flex-direction:column;gap:3px}
.pr button b{font-size:13.5px}
.pr button span{font-size:12px;color:var(--t3)}
.pr button i{font-style:normal;font-size:11.5px;font-weight:700;color:var(--t3)}
.pr button.sel{border-color:var(--accent);background:var(--accent-soft);box-shadow:inset 0 0 0 1px var(--accent)}
.pr button.sel i{color:var(--accent)}
.detail{background:var(--card);border:1px solid var(--card-b);border-radius:14px;padding:22px 24px;display:flex;flex-direction:column;gap:10px}
.ctl{display:grid;grid-template-columns:minmax(160px,230px) minmax(0,1fr) minmax(120px,170px);gap:14px;padding:11px 0;border-top:1px solid var(--div);font-size:13.5px;color:var(--t2)}
.ctl b{color:var(--t1)}
.ctl .by{font-family:'JetBrains Mono',monospace;font-size:12px;color:var(--brand)}
.since{font-size:10.5px;font-weight:700;color:var(--accent);background:var(--accent-soft);border-radius:999px;padding:1px 7px;margin-left:6px}
.grid5{display:grid;grid-template-columns:150px repeat(5,minmax(0,1fr));gap:10px;align-items:center}
.grid5 .lb{font-size:12.5px;font-weight:700;text-align:right;padding-right:6px}
.grid5 .ph{font-size:12px;color:var(--t3);text-align:center;font-weight:600}
.grid5 .nd{white-space:normal;font-size:12px;padding:8px}
.grid5 .vc{display:flex;justify-content:center}
.case{display:flex;flex-direction:column;gap:12px}
.case ul{list-style:none;margin:0;padding:0;display:flex;flex-direction:column}
.case li{border-top:1px solid var(--div)}
.case li a{display:flex;justify-content:space-between;align-items:center;gap:12px;min-height:44px;font-size:14px;font-weight:600}
.case li a span{font-weight:400;font-size:12.5px;color:var(--t3)}
.more{display:flex;flex-direction:column;gap:8px;background:var(--card);border:1px solid var(--card-b);border-radius:14px;padding:16px 18px;min-height:44px}
.more b{color:var(--t1);font-size:14.5px;display:flex;align-items:center;gap:10px}
.more span{font-size:13px;color:var(--t2);line-height:1.55}
.more:hover{border-color:var(--accent)}
.seg{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,300px),1fr));gap:10px}
.seg button{font:inherit;cursor:pointer;min-height:44px;text-align:left;display:grid;grid-template-columns:auto 1fr;column-gap:10px;row-gap:2px;align-items:center;background:var(--card);border:1px solid var(--card-b);border-radius:12px;padding:14px 16px;color:var(--t1);font-size:15px;font-weight:700}
.seg button span{grid-column:2;font-size:12.5px;font-weight:400;color:var(--t3)}
.seg button svg{color:var(--t3)}
.seg button.sel{border-color:var(--accent);background:var(--accent-soft);box-shadow:inset 0 0 0 1px var(--accent)}
.seg button.sel svg{color:var(--accent)}
.w3-anyb{display:flex;flex-wrap:wrap;align-items:center;gap:8px 10px;padding:10px 12px;border-radius:10px;background:#00287F;box-shadow:0 4px 14px rgba(0,40,127,.22)}
.w3-anyl{display:inline-flex;align-items:center;gap:7px;margin-right:4px;font-size:11px;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:#fff}
.w3-anyl .ic{stroke:#fff}
.w3-anyc{display:inline-flex;align-items:center;gap:7px;padding:4px 10px 4px 4px;border-radius:999px;background:#fff;font-size:12px;font-weight:700;color:#00287F}
.w3-anyc code{font-size:11px;font-weight:700;color:#fff;background:#C81E5B;border:0;border-radius:999px;padding:2px 8px}
.th-dark .w3-anyb{background:#1e3a8a}
/* Une commande ne se coupe jamais ; seuls les chemins de fichiers (code.p) peuvent passer à la ligne */
.fc code,.fc .tl-k,.fc .w3-t b{white-space:nowrap}
.fc code.p{white-space:normal;overflow-wrap:anywhere}
.fc code.w{white-space:normal}
/* Promesses : deux bandeaux du même style, « Dans l’ordre » puis « À chaque étape » */
.gt2 .sock{margin-top:0}
.sock.ord{grid-template-columns:auto repeat(4,minmax(0,1fr));gap:4px 14px}
.sock-lab small{display:block;margin-top:2px;font-size:10.5px;font-weight:600;letter-spacing:0;text-transform:none;color:var(--t3)}
.sock-lab{flex-direction:column;align-items:flex-start;justify-content:center}
.sk-n{flex:none;width:26px;height:26px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:12.5px;font-weight:800;color:#003CBE;border:1.5px solid color-mix(in srgb,#003CBE 40%,transparent);background:var(--bg-elv)}
.sk.sel .sk-n{background:#003CBE;border-color:#003CBE;color:#fff}
.ord .sk{position:relative}
.ord .sk+.sk::before{content:"›";position:absolute;left:-11px;top:50%;transform:translateY(-50%);font-size:18px;font-weight:700;color:color-mix(in srgb,#003CBE 55%,transparent)}
/* Navigation de droite : sans titre, fixe pendant la lecture (ordinateur) */
.otl>.otl-t{display:none}
@media (min-width:901px){.fc .otl{position:sticky;top:calc(var(--vp-nav-height,0px) + 24px);align-self:flex-start;max-height:calc(100vh - var(--vp-nav-height,0px) - 48px);overflow-y:auto;padding-top:28px}}

.ecart{border:1px solid var(--card-b);border-radius:14px;background:var(--card);overflow:hidden}
.ec-h{display:flex;align-items:center;gap:14px;padding:12px 16px;background:var(--bg-alt);border-bottom:1px solid var(--div)}
.ec-id{flex:none;font-family:'JetBrains Mono',monospace;font-size:15px;font-weight:700;color:#fff;background:#C81E5B;border-radius:9px;padding:6px 10px}
.ec-h div{flex:1;display:flex;flex-direction:column;gap:2px}
.ec-h b{font-size:15px;color:var(--t1)}
.ec-h div span{font-size:12.5px;color:var(--t3)}
.ec-g{display:flex;flex-direction:column}
.ec-hd,.ec-r{display:grid;grid-template-columns:150px minmax(0,1.1fr) minmax(0,1.3fr);gap:14px;padding:10px 16px;align-items:start}
.ec-hd{padding-top:8px;padding-bottom:8px;border-bottom:1px solid var(--div)}
.ec-hd span{font-size:10.5px;font-weight:700;letter-spacing:.07em;text-transform:uppercase;color:var(--t3)}
.ec-r{border-top:1px solid var(--div)}
.ec-hd+.ec-r{border-top:0}
.ec-r b{font-size:13px;color:var(--t1)}
.ec-r>span{display:flex;flex-wrap:wrap;align-items:center;gap:5px;font-size:13.5px;line-height:1.5;color:var(--t2)}
.ec-r small{display:block;flex-basis:100%;font-size:12px;color:var(--t3)}
.ec-free{font-style:italic;color:var(--t3)!important}
.ch{font-size:11.5px;font-weight:600;color:var(--t2);border:1px solid var(--div2);border-radius:999px;padding:2px 9px;background:var(--card)}
.ch.on{color:#fff;background:#00287F;border-color:#00287F}
.ec-dec{background:color-mix(in srgb,#00287F 4%,var(--card))}
.ec-cadre{display:flex!important;flex-wrap:wrap;align-items:center;gap:5px;margin-top:4px}
.deliv tr.grp td{padding:9px 16px;background:color-mix(in srgb,var(--pc) 8%,var(--card));border-top:1px solid color-mix(in srgb,var(--pc) 25%,transparent);border-left:4px solid var(--pc)}
.deliv tr.grp span{font-size:12px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:var(--pc)}
.deliv tr.grp em{font-style:normal;font-weight:600;letter-spacing:0;text-transform:none;margin-left:8px;padding:1px 8px;border-radius:999px;background:var(--card);border:1px solid color-mix(in srgb,var(--pc) 30%,transparent)}
.deliv td:first-child{width:34%}
.deliv td:last-child{width:24%}
.any{display:flex;flex-direction:column;gap:14px;padding:20px 22px;border-radius:18px;background:color-mix(in srgb,#00287F 5%,var(--card));border:1px solid color-mix(in srgb,#00287F 22%,transparent);box-shadow:var(--sh)}
.any-h{display:flex;align-items:center;gap:14px}
.any-h .ico{flex:none;width:44px;height:44px;border-radius:12px;background:#00287F;color:#fff;display:flex;align-items:center;justify-content:center}
.any-h .ico .ic{stroke:#fff}
.any-h p{margin:0}
.any-h .ey{font-size:11.5px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:#C81E5B}
.any-h b{display:block;font-size:20px;letter-spacing:-.01em;color:var(--t1)}
.any-h span{font-size:13.5px;color:var(--t2)}
.any-g{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px}
.any-c{display:flex;flex-direction:column;gap:10px;background:var(--card);border:1px solid var(--card-b);border-radius:14px;padding:16px 16px 14px;box-shadow:var(--sh)}
.any-c .top{display:flex;align-items:center;gap:10px}
.any-c .top .ico{flex:none;width:36px;height:36px;border-radius:10px;background:#00287F;display:flex;align-items:center;justify-content:center}
.any-c .top .ico .ic{stroke:#fff;width:18px;height:18px}
.any-c .top code{font-size:13px;font-weight:700;color:#00287F;background:color-mix(in srgb,#00287F 7%,var(--card));border-color:color-mix(in srgb,#00287F 20%,transparent)}
.any-c h3{font-size:16px;margin:0;color:var(--t1)}
.any-c dl{margin:0;display:flex;flex-direction:column;gap:7px}
.any-c dt{font-size:10.5px;font-weight:700;letter-spacing:.07em;text-transform:uppercase;color:var(--t3)}
.any-c dd{margin:0;font-size:13.5px;line-height:1.55;color:var(--t2)}
.any-c .ex{margin-top:auto;padding-top:10px;border-top:1px dashed var(--div2);font-family:'JetBrains Mono',monospace;font-size:11.5px;color:var(--t1);line-height:1.6}
.start{display:grid;grid-template-columns:1fr 1fr;gap:14px}
.start .sc{display:flex;flex-direction:column;gap:12px;background:var(--card);border:1px solid var(--card-b);border-left:4px solid var(--c);border-radius:16px;padding:18px 20px;box-shadow:var(--sh)}
.start .sc-h{display:flex;align-items:center;gap:12px}
.start .sc-h .ico{flex:none;color:#fff;background:var(--c)}
.start .sc-h .ico .ic{stroke:#fff}
.start .sc-h b{font-size:17px;color:var(--t1);display:block}
.start .sc-h span{font-size:13px;color:var(--t3)}
.start ol{margin:0;padding:0;list-style:none;display:flex;flex-direction:column;gap:8px;counter-reset:n}
.start li{counter-increment:n;display:grid;grid-template-columns:24px 1fr;gap:10px;align-items:start;font-size:13.5px;line-height:1.5;color:var(--t2)}
.start li::before{content:counter(n);width:22px;height:22px;border-radius:50%;background:var(--c);color:#fff;font-size:11px;font-weight:700;display:flex;align-items:center;justify-content:center;margin-top:1px}
.start li code{font-size:12.5px}
.route{display:flex;flex-direction:column;gap:8px;background:var(--card);border:1px solid var(--card-b);border-radius:16px;padding:16px 18px;box-shadow:var(--sh)}
.route-h{display:flex;align-items:baseline;gap:10px;font-size:15px;font-weight:700;color:var(--t1)}
.route-h span{font-size:12.5px;font-weight:500;color:var(--t3)}
.route-r{display:flex;align-items:stretch;gap:6px}
.rp{flex:1 1 0;min-width:0;display:flex;flex-direction:column;gap:6px;padding:10px 12px;border-radius:12px;background:color-mix(in srgb,var(--pc) 7%,var(--card));border:1px solid color-mix(in srgb,var(--pc) 30%,transparent)}
.rp .n{font-size:10.5px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:var(--pc)}
.rp b{font-size:13.5px;color:var(--t1);line-height:1.3}
.rp code{align-self:flex-start;font-size:11px;white-space:nowrap;padding:1px 4px}
.gate{width:72px}
.rp small{font-size:11.5px;color:var(--t3);line-height:1.4}
.gate{flex:none;align-self:center;display:flex;flex-direction:column;align-items:center;gap:3px;width:78px;text-align:center;font-size:10.5px;line-height:1.3;color:#C81E5B}
.gate i{font-style:normal;font-size:10px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;border:1px dashed #E89AB6;border-radius:999px;padding:2px 8px;background:#FCEFF4}
.arr{flex:none;align-self:center;color:var(--t3);font-size:14px}
.anytime{display:flex;flex-wrap:wrap;align-items:center;gap:8px;font-size:13px;color:var(--t2);padding:10px 14px;border:1px dashed var(--div2);border-radius:12px}
.anytime b{color:var(--t1)}
.stp{background:var(--card);border:1px solid var(--card-b);border-radius:16px;box-shadow:var(--sh);overflow:hidden}
.stp-h{display:flex;flex-wrap:wrap;align-items:center;gap:10px;padding:12px 18px;background:color-mix(in srgb,var(--pc,#003CBE) 7%,var(--card));border-bottom:1px solid var(--div)}
.stp-h .n{width:26px;height:26px;border-radius:8px;background:var(--pc,#003CBE);color:#fff;font-size:13px;font-weight:700;display:flex;align-items:center;justify-content:center}
.stp-h b{font-size:16px;color:var(--t1)}
.stp-h .tag2{font-size:11.5px;font-weight:600;color:var(--t3);border:1px solid var(--div2);border-radius:999px;padding:2px 9px;background:var(--card)}
.stp-g{display:grid;grid-template-columns:repeat(4,minmax(0,1fr))}
.stp-g>div{padding:14px 16px;border-left:1px solid var(--div);display:flex;flex-direction:column;gap:6px;font-size:13.5px;line-height:1.55;color:var(--t2)}
.stp-g>div:first-child{border-left:0}
.stp-g em{font-style:normal;font-size:10.5px;font-weight:700;letter-spacing:.07em;text-transform:uppercase;color:var(--t3)}
.stp-g .you em{color:#C2410C}
.stp-b{padding:12px 18px 14px;border-top:1px solid var(--div);display:flex;flex-direction:column;gap:6px}
.stp-b li,.stp-b p{font-size:13.5px}
.gate-row{display:block;padding:10px 16px;border:1px dashed #E89AB6;border-radius:12px;background:#FDF4F7;font-size:13.5px;color:var(--t2)}
.gate-row i{display:inline-block;margin-right:10px;font-style:normal;font-size:11px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:#C81E5B}
.lex{background:var(--card);border:1px solid var(--card-b);border-radius:16px;box-shadow:var(--sh)}
.lex summary{cursor:pointer;padding:14px 18px;font-weight:700;color:var(--t1);font-size:15px;list-style:none;display:flex;justify-content:space-between}
.lex summary::after{content:'+';color:var(--t3);font-weight:400}
.lex[open] summary::after{content:'−'}
.lex dl{margin:0;padding:4px 18px 16px;display:grid;grid-template-columns:200px minmax(0,1fr);gap:8px 16px;font-size:13.5px;line-height:1.55}
.lex dt{font-weight:700;color:var(--t1)}
.lex dd{margin:0;color:var(--t2)}
.mtabs{display:flex;flex-wrap:wrap;gap:6px;padding:6px;margin:-6px 0 -8px;background:var(--bg-alt);border:1px solid var(--div);border-radius:14px}
.mtabs a{flex:1 1 auto;display:flex;align-items:center;gap:9px;min-height:44px;padding:8px 12px;border-radius:10px;font-size:13.5px;white-space:nowrap;font-weight:600;color:var(--t2);text-decoration:none}
.mtabs a i{flex:none;width:22px;height:22px;border-radius:7px;display:flex;align-items:center;justify-content:center;font-style:normal;font-size:12px;font-weight:700;background:var(--card);border:1px solid var(--div2);color:var(--t3)}
.mtabs a:hover{color:var(--t1);background:var(--card)}
.mtabs a.cur{background:var(--card);color:#00287F;box-shadow:var(--sh)}
.mtabs a.cur i{background:#00287F;border-color:#00287F;color:#fff}
.pn{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-top:6px}
.pn a{display:flex;flex-direction:column;gap:4px;padding:16px 18px;border:1px solid var(--card-b);border-radius:14px;background:var(--card);box-shadow:var(--sh);text-decoration:none}
.pn a:hover{border-color:var(--accent)}
.pn a span{font-size:12px;font-weight:600;color:var(--t3)}
.pn a b{font-size:16px;color:#00287F}
.pn a.nx{text-align:right;grid-column:2}
.doc{display:flex;align-items:flex-start;justify-content:center}
.doc .sb{position:sticky;top:0;align-self:flex-start;min-height:100%}
.doc .ct{flex:1 1 760px;max-width:1160px;gap:30px;padding:32px 56px 72px}

.dh{display:flex;flex-direction:column;gap:12px}
.dh h1{font-size:38px;line-height:1.12;letter-spacing:-.03em;margin:0;color:var(--t1)}
.dh .lead{font-size:17px;line-height:1.65;color:var(--t2);margin:0}
.doc h2{font-size:24px;letter-spacing:-.02em;margin:0;color:var(--t1);padding-top:22px;border-top:1px solid var(--div)}
.doc h3{font-size:17px;margin:0;color:var(--t1)}
.doc p,.doc li{font-size:15px;line-height:1.7;color:var(--t2)}
.doc p{margin:0}
.doc ul{margin:0;padding-left:20px}
.doc code{font-family:'JetBrains Mono',monospace;font-size:.86em;background:var(--bg-alt);border:1px solid var(--div);border-radius:6px;padding:1px 5px;color:var(--t1)}
.doc .blk{display:flex;flex-direction:column;gap:14px}
.doc pre{margin:0;background:#0f172a;color:#e2e8f0;border-radius:14px;padding:18px 20px;font-family:'JetBrains Mono',monospace;font-size:12.8px;line-height:1.65;overflow-x:auto;box-shadow:var(--sh)}
.doc pre .c{color:#94a3b8}
.doc pre .k{color:#93c5fd;font-weight:600}
.doc pre code{background:none;border:0;padding:0;color:inherit;font-size:inherit}
.doc .tbox td code.p{overflow-wrap:anywhere}
.doc .tbox td small{display:block;margin-top:3px;font-size:12px;color:var(--t3)}
.doc .tbox td{font-size:13.5px;line-height:1.55}
.doc .tbox td b{color:var(--t1)}
.doc .cas{font-weight:600;color:var(--brand);white-space:nowrap}
.doc .cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,240px),1fr));gap:12px}
.doc .card{display:flex;flex-direction:column;gap:6px;background:var(--card);border:1px solid var(--card-b);border-radius:16px;padding:16px 18px;box-shadow:var(--sh)}
.doc .card b{color:var(--t1);font-size:15px;display:flex;align-items:center;gap:10px}
.doc .card span{font-size:13.5px;line-height:1.55;color:var(--t2)}
.doc a.card:hover{border-color:var(--accent)}
.doc .flow{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,190px),1fr));gap:10px}
.doc .ph{display:flex;flex-direction:column;gap:8px;background:var(--card);border:1px solid var(--card-b);border-top:3px solid var(--pc,#003CBE);border-radius:14px;padding:14px 16px;box-shadow:var(--sh)}
.doc .ph .n{font-size:11px;font-weight:700;letter-spacing:.07em;text-transform:uppercase;color:var(--pc,#003CBE)}
.doc .ph b{color:var(--t1);font-size:15px}
.doc .ph ul{padding-left:16px}
.doc .ph li{font-size:13px;line-height:1.55}
.doc .kpis{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,150px),1fr));gap:10px}
.doc .kpi{background:var(--card);border:1px solid var(--card-b);border-radius:14px;padding:14px 16px;box-shadow:var(--sh);display:flex;flex-direction:column;gap:2px}
.doc .kpi b{font-size:26px;letter-spacing:-.02em;color:var(--t1)}
.doc .kpi span{font-size:12.5px;color:var(--t3);line-height:1.4}
.doc .warn-t{font-size:15px;color:var(--t1);margin:0;display:flex;gap:10px;align-items:baseline}
.doc .warn-t code{color:#C81E5B;background:#FCEFF4;border-color:#F5C2D4}
.doc .verif{font-size:12.5px;color:var(--t3);font-style:italic;border-top:1px dashed var(--div2);padding-top:14px}
.doc .src-note{font-size:12px;color:var(--t3);border-top:1px dashed var(--div2);padding-top:12px}

</style>
<style scoped src="./fonda-mobile.css"></style>
