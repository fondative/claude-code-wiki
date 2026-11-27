<script setup>
// Référence du plugin : structure du plugin.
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
      <p class="crumb"><a :href="withBase('/')">Plugin Fonda-Code</a><span aria-hidden="true">›</span><a :href="withBase('/fonda-code/manuel/')">Manuel d'utilisation</a><span aria-hidden="true">›</span><span>Structure du plugin</span></p>
      <nav class="mtabs" aria-label="Manuel d'utilisation">
        <a :href="withBase('/fonda-code/manuel/')"><i>1</i>Vue d'ensemble</a>
        <a :href="withBase('/fonda-code/manuel/pipeline')"><i>2</i>Pipeline</a>
        <a :href="withBase('/fonda-code/manuel/qualite')"><i>3</i>Contrôle qualité</a>
        <a class="cur" aria-current="page" :href="withBase('/fonda-code/manuel/structure')"><i>4</i>Structure du plugin</a>
        <a :href="withBase('/fonda-code/manuel/modeles')"><i>5</i>Stratégie de modèles</a>
      </nav>
      <header class="dh">
        <span class="chip"><i aria-hidden="true"></i>Plugin Fonda-Code 1.19.0</span>
        <h1>Structure du plugin</h1>
        <p class="lead">Tout ce que fait Fonda-Code tient dans un plugin Claude Code : des skills que vous lancez, des sous-agents qu'elles appellent, et des hooks qui veillent en permanence. Il écrit dans votre workspace et dans son dossier de données (configuration, état des hooks, jeton) ; ses propres fichiers ne changent jamais.</p>
      </header>

      <h2 id="vue">Vue d'ensemble</h2>
      <div class="blk">
        <div class="kpis">
          <div class="kpi"><b>17</b><span>skills, en 7 étapes</span></div>
          <div class="kpi"><b>6</b><span>sous-agents</span></div>
          <div class="kpi"><b>8</b><span>hooks déclarés</span></div>
          <div class="kpi"><b>32</b><span>gabarits de pages d'Insight Hub</span></div>
        </div>
        <p>Une seule skill peut être déclenchée par le modèle : <code>onboarding</code>. Les 16 autres portent <code class="w">disable-model-invocation: true</code> et ne partent que sur votre commande. Aucune skill n'en appelle une autre.</p>
      </div>

      <h2 id="arborescence">Arborescence complète</h2>
<pre>fonda-code/
├── .claude-plugin/plugin.json      <span class="c"># nom et version (1.19.0)</span>
├── skill-context.md                <span class="c"># injecté avant chaque skill : layout, type, config</span>
├── agents/                         <span class="c"># 6 sous-agents</span>
│   ├── module-analyst.md   analysis-reviewer.md   task-reviewer.md
│   └── conformity-analyst.md   review-triager.md   docs-sync.md
├── hooks/
│   ├── hooks.json                  <span class="c"># 8 déclarations sur 4 événements</span>
│   └── *.sh                        <span class="c"># 15 scripts, la plupart avec leur test</span>
├── skills/&lt;nom&gt;/
│   ├── SKILL.md                    <span class="c"># 17 skills</span>
│   ├── references/                 <span class="c"># méthodes, grilles, gabarits</span>
│   └── scripts/                    <span class="c"># .mjs, .sh, filtres jq</span>
├── skills/generate-docs/references/
│   ├── templates/                  <span class="c"># le VitePress d'Insight Hub</span>
│   └── pages/                      <span class="c"># 32 gabarits *.md.tpl</span>
└── tests.sh  agents.test.sh  skills.test.sh  hooks.test.sh  guides.test.sh</pre>

      <h2 id="skills">Le catalogue : 17 skills en 7 groupes</h2>
      <div class="tbox"><table>
        <thead><tr><th>Groupe</th><th>Skill</th><th>Rôle</th><th>Arguments</th></tr></thead>
        <tbody>
          <tr><td rowspan="2"><b>Démarrer</b></td><td><code>onboarding</code></td><td>Setup en 5 dialogues, écrit le <code>.conf</code>, affiche la commande suivante</td><td>—</td></tr>
          <tr><td><code>generate-guide</code></td><td>Écrit le guide de conventions d'un projet qui n'en a pas</td><td><code>&lt;cible&gt;</code></td></tr>
          <tr><td rowspan="2"><b>Connaître l'existant</b></td><td><code>analyze-app</code></td><td>Cartographie le projet : <code>main.md</code></td><td>—</td></tr>
          <tr><td><code>analyze-module</code></td><td>Analyse approfondie, relue et testée</td><td><code class="w">&lt;module_id…&gt; | all</code></td></tr>
          <tr><td rowspan="4"><b>Cadrer et spécifier</b></td><td><code>explore-need</code></td><td>Brouillon → besoin structuré</td><td><code>&lt;fichier_brouillon.md&gt;</code></td></tr>
          <tr><td><code>write-spec</code></td><td>Spec feature par feature, impact sur l'existant</td><td><code class="w">&lt;need_id&gt; [impact]</code></td></tr>
          <tr><td><code>write-migration</code></td><td>Plan de migration d'un module (le delta)</td><td><code>&lt;module_id&gt;</code></td></tr>
          <tr><td><code>resolve-decisions</code></td><td>Fait trancher les décisions en attente, écrit les réponses signées</td><td><code class="w">&lt;scope_id&gt; [feature_id]</code></td></tr>
          <tr><td rowspan="2"><b>Réaliser</b></td><td><code>plan-tasks</code></td><td>Découpe une feature en tâches TDD-ready</td><td><code class="w">&lt;scope_id&gt; [feature_id]</code></td></tr>
          <tr><td><code>implement-tasks</code></td><td>TDD, relecture par sous-agent, un commit par tâche</td><td><code class="w">&lt;scope_id&gt; [feature_id [task_id]]</code></td></tr>
          <tr><td rowspan="2"><b>Qualité</b></td><td><code>check-conformity</code></td><td>Rapport versionné, noté sur 100</td><td><code class="w">&lt;scope_id&gt; [feature_id]</code></td></tr>
          <tr><td><code>fix-conformity</code></td><td>Corrige en TDD les issues Critical et High</td><td><code class="w">&lt;scope_id&gt; [feature_id]</code></td></tr>
          <tr><td rowspan="3"><b>À tout moment</b></td><td><code>fix-bug</code></td><td>Corrige un bug en TDD, le consigne dans <code>.bugs.md</code></td><td><code class="w">[scope_id [feature_id]] [description du bug]</code></td></tr>
          <tr><td><code>fix-review</code></td><td>Traite la review d'une PR GitHub ou d'une MR GitLab</td><td><code class="w">[scope_id [feature_id]] [pr_number | url] [thread_id…]</code></td></tr>
          <tr><td><code>ui-references</code></td><td>Captures, maquettes et comparaison d'écrans</td><td><code class="w">&lt;module_id | need_id&gt; [feature_id]</code></td></tr>
          <tr><td rowspan="2"><b>Documenter</b></td><td><code>build-graphs-data</code></td><td>Arbre des fonctionnalités et graphe de dépendances</td><td>—</td></tr>
          <tr><td><code>generate-docs</code></td><td>Génère ou met à jour Fonda Insight Hub</td><td><code class="w">[all | module_id [feature_id]] [status]</code></td></tr>
        </tbody>
      </table></div>

      <h2 id="agents">Les 6 sous-agents</h2>
      <div class="blk">
        <p>Un sous-agent travaille en contexte neuf : il ne voit ni la conversation ni le raisonnement de la session. C'est ce qui rend une relecture indépendante. Aucun ne se lance à la main.</p>
        <div class="tbox"><table>
          <thead><tr><th>Sous-agent</th><th>Rôle</th><th>Lancé par</th><th>Outils</th></tr></thead>
          <tbody>
            <tr><td><code>module-analyst</code></td><td>Analyse un module et écrit son fichier d'analyse</td><td><code>analyze-module</code>, quand plusieurs modules sont demandés (lots de 4)</td><td>Read, Write, Edit, Bash, Glob, Grep</td></tr>
            <tr><td><code>analysis-reviewer</code></td><td>Relit une analyse contre le code : inventaire à l'aveugle, justesse, tests, oublis</td><td><code>analyze-module</code>, après chaque analyse</td><td>Read, Grep, Glob, Bash</td></tr>
            <tr><td><code>task-reviewer</code></td><td>Relit le diff d'une tâche selon la grille ; « Prêt à commiter » ou « Corrections requises »</td><td><code>implement-tasks</code>, <code>fix-conformity</code>, <code>fix-bug</code>, <code>fix-review</code> ; un nouveau à chaque tour</td><td>Read, Grep, Glob, Bash</td></tr>
            <tr><td><code>conformity-analyst</code></td><td>Exécute les outils de la cible, calcule le score, écrit le rapport</td><td><code>check-conformity</code> ; la V1 d'office, en fin de tour (sauf feature à écrans)</td><td>Read, Grep, Glob, Bash, Write</td></tr>
            <tr><td><code>review-triager</code></td><td>Qualifie un groupe de commentaires de PR ou MR, propose correctif et réponse</td><td><code>fix-review</code>, 4 groupes en parallèle au plus</td><td>Read, Grep, Glob, Bash</td></tr>
            <tr><td><code>docs-sync</code></td><td>Synchronise Insight Hub : graphes, pages, journal</td><td>Le hook de fin de tour, en arrière-plan</td><td>Read, Write, Edit, Bash, Glob, Grep</td></tr>
          </tbody>
        </table></div>
      </div>

      <h2 id="hooks">Hooks : la couche de sécurité</h2>
      <div class="blk">
        <p>Les hooks agissent sans qu'on les appelle : ils s'appliquent sans dépendre de la bonne volonté du modèle. La vraie frontière reste le sandbox.</p>
        <div class="tbox"><table>
          <thead><tr><th>Moment</th><th>Script</th><th>Ce qu'il fait ou bloque</th></tr></thead>
          <tbody>
            <tr><td>Avant chaque skill</td><td><code>pre-skill.sh</code></td><td>Injecte le contexte et la configuration résolue ; bloque si un prérequis manque (sauf pour <code>onboarding</code>) ; fait demander puis écrire une clé requise absente ; tient la <b>porte des décisions</b> ; clone les cibles absentes</td></tr>
            <tr><td>Avant chaque commande shell</td><td><code>block-rm.sh</code></td><td>Refuse les suppressions récursives : <code class="w">rm -r</code>, <code class="w">git rm -r</code> sans <code>--cached</code>, <code class="w">find -delete</code>, <code class="w">git clean</code>, <code class="w">rsync --delete</code>…</td></tr>
            <tr><td>Avant chaque lecture ou écriture</td><td><code>guard-paths.sh</code></td><td>Rend illisibles <code>.env*</code> (sauf les gabarits comme <code>.env.example</code>) et les identifiants git ; refuse toute écriture dans le legacy et dans les guides</td></tr>
            <tr><td>Commande tapée</td><td><code>pre-skill.sh</code></td><td>Même rôle quand vous tapez <code class="p"None>/fonda-code:&lt;skill&gt;</code></td></tr>
            <tr><td>Fin d'échange</td><td><code>on-stop.sh</code></td><td>Demande la V1 de conformité d'une feature finalisée (sauf feature à écrans) et la synchronisation de Fonda Insight Hub</td></tr>
            <tr><td>Démarrage de session</td><td><code>migrate-legacy-data.sh</code>, <code>conformity-trigger.sh</code>, <code>serve-on-start.sh</code></td><td>Reprend les données de l'ancienne installation recode sans rien écraser ; mémorise les features déjà finalisées ; sert Insight Hub (port 5300 par défaut)</td></tr>
          </tbody>
        </table></div>
        <div class="msg warn"><span class="mi"><svg class="ic sm" viewBox="0 0 24 24" aria-hidden="true"><path d="m21.73 18-8-14a2 2 0 0 0-3.48 0l-8 14A2 2 0 0 0 4 21h16a2 2 0 0 0 1.73-3"></path><path d="M12 9v4"></path><path d="M12 17h.01"></path></svg></span><div><b class="mt">Un garde-fou, pas une frontière</b><code>guard-paths.sh</code> le dit lui-même : il évite l'erreur, il ne remplace pas le sandbox. Une lecture de la source par Bash reste possible.</div></div>
      </div>

      <h2 id="relations">Relations clés</h2>
      <div class="blk">

        <h3>Les portes de décision</h3>
        <p>Avant <code>write-migration</code>, <code>plan-tasks</code> et <code>implement-tasks</code>, <code>pre-skill.sh</code> calcule les décisions en attente, avec le même calcul que la page « Décisions » de Fonda Insight Hub. Si le contrôle ne peut pas se faire, la commande est refusée : jamais de passage à l'aveugle.</p>
        <div class="tbox"><table>
          <thead><tr><th>Ce qui bloque</th><th>Commande arrêtée</th><th>Pour débloquer</th></tr></thead>
          <tbody>
            <tr><td>Une règle de l'analyse « à confirmer » ou remise en cause</td><td><code>write-migration</code> (pour cette feature seulement)</td><td><code class="w">resolve-decisions &lt;module&gt;</code></td></tr>
            <tr><td>Un écart « À arbitrer », un défaut non pris en compte, une question ouverte, une entrée « À préserver » non confirmée, une décision commune au module</td><td><code>plan-tasks</code>, <code>implement-tasks</code></td><td><code class="w">resolve-decisions &lt;module&gt; [feature]</code></td></tr>
            <tr><td>Un plan à écrire ou à refaire</td><td><code>plan-tasks</code>, <code>implement-tasks</code></td><td><code class="w">write-migration &lt;module&gt;</code></td></tr>
            <tr><td>Un écran de référence à fournir</td><td><code>plan-tasks</code>, <code>implement-tasks</code></td><td><code class="w">ui-references &lt;module&gt; [feature]</code></td></tr>
            <tr><td>L'arbre des fonctionnalités absent</td><td>Les trois</td><td><code>build-graphs-data</code></td></tr>
            <tr><td>Commande lancée sans argument</td><td>Les trois</td><td>La relancer avec <code class="w">&lt;module&gt; [feature]</code></td></tr>
          </tbody>
        </table></div>

        <h3>La synchronisation de Fonda Insight Hub</h3>
        <p>À la fin de chaque échange, <code>docs-sync.sh</code> compare l'empreinte des artefacts suivis : analyses, migrations, specs, besoins, plans, rapports, références d'écran. Si quelque chose a changé, le sous-agent <code>docs-sync</code> part en arrière-plan. Il met à jour les pages, lance un seul build, puis <code>docs:verify</code> et <code>docs:audit</code>, et rafraîchit le serveur.</p>

        <h3>Exemple : ce qui se passe pendant <code>implement-tasks</code></h3>
<pre>/fonda-code:implement-tasks 01_static_content 02_public_page
<span class="c"># en évolution, même déroulé : implement-tasks 01_gestion_priorites_echeances 02_task_priority</span>
 ├─ pre-skill.sh        <span class="c"># prérequis, configuration, porte des décisions</span>
 ├─ init                <span class="c"># dérive du plan (hash), Base SHA, commandes de test confirmées, baseline</span>
 └─ pour chaque tâche
     ├─ Red             <span class="c"># les tests depuis les AC, qui échouent pour la bonne raison</span>
     ├─ Green           <span class="c"># le code minimal, aucune régression par rapport à la baseline</span>
     ├─ Refactor
     ├─ portes qualité  <span class="c"># tests, lint, typecheck sur les fichiers de la tâche</span>
     ├─ task-reviewer   <span class="c"># contexte neuf ; 3 tours au plus, puis vous tranchez</span>
     └─ commit          <span class="c"># un par tâche, [T01] après le type</span>
 finalisation           <span class="c"># planche d'écrans validée, squash par dépôt, .progress.md → .done.md</span>
 fin d'échange          <span class="c"># on-stop.sh : V1 d'office (sauf écrans), synchronisation de Fonda Insight Hub</span></pre>
      </div>

      <h2 id="ecrit">Ce que le plugin écrit chez vous</h2>
      <div class="blk">
        <div class="cards" style="grid-template-columns:1fr 1fr">
<pre><span class="k">Modernisation legacy</span>
workspace/
├── source/            <span class="c"># le legacy : jamais écrit</span>
├── work/target-back/  <span class="c"># les cibles</span>
├── work/target-front/
├── guides/            <span class="c"># jamais écrits</span>
├── docs/              <span class="c"># Fonda Insight Hub</span>
└── artifacts/
    analyses/ migrations/ tasks/
    reports/ ui/ data/</pre>
<pre><span class="k">Évolution d'un projet existant</span>
workspace/
├── work/&lt;nom du dépôt&gt;/  <span class="c"># clone dédié</span>
├── guides/            <span class="c"># jamais écrits</span>
├── docs/              <span class="c"># Fonda Insight Hub</span>
└── artifacts/
    needs/drafts/      <span class="c"># vos brouillons</span>
    needs/explored/ specs/
    analyses/ tasks/
    reports/ ui/ data/</pre>
        </div>
        <div class="tbox"><table>
          <thead><tr><th>Où</th><th>Quoi</th></tr></thead>
          <tbody>
            <tr><td><code>artifacts/</code></td><td>Analyses, besoins, specs ou plans de migration, plans de tâches, rapports, références d'écran</td></tr>
            <tr><td>Dépôts cibles</td><td>Code, tests, un commit par tâche, puis un commit par feature et par dépôt</td></tr>
            <tr><td><code>docs/</code></td><td>Fonda Insight Hub, régénéré seul</td></tr>
            <tr><td>Données du plugin</td><td>Le <code>.conf</code>, l'état des hooks, le jeton git (droits 0600) ; le chemin est affiché dans « Configuration résolue »</td></tr>
          </tbody>
        </table></div>
      </div>

      <p class="verif">Vérifié contre le plugin fonda-code 1.19.0 (frontmatters des skills et des agents, hooks.json, en-têtes des scripts), le 27 novembre 2026.</p>

      <nav class="pn" aria-label="Pages du manuel">
        <a :href="withBase('/fonda-code/manuel/qualite')"><span>← Précédent</span><b>Contrôle qualité</b></a>
        <a class="nx" :href="withBase('/fonda-code/manuel/modeles')"><span>Suivant →</span><b>Stratégie de modèles</b></a>
      </nav>
    </main>
    <aside class="otl" aria-label="Sur cette page">
      <p class="otl-t">Sur cette page</p>
      <nav class="otl-l">
        <a class="cur" href="#vue">Vue d'ensemble</a>
        <a href="#arborescence">Arborescence complète</a>
        <a href="#skills">Le catalogue : 17 skills en 7 groupes</a>
        <a href="#agents">Les 6 sous-agents</a>
        <a href="#hooks">Hooks : la couche de sécurité</a>
        <a href="#relations">Relations clés</a>
        <a href="#ecrit">Ce que le plugin écrit chez vous</a>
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
