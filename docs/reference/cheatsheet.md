---
layout: page
title: "Cheatsheet"
description: "Aide-mémoire rapide : raccourcis, commandes, modes de permission, gestion du contexte, structure .claude/, prompt, modèles et anti-patterns, sur une seule page."
---

<script setup>
import { withBase } from 'vitepress'
</script>

<!-- Page générée depuis la planche validée (artifact « Planches menu Fonda-Code ») ; le texte reste ici, donc cherchable. -->
<div class="fcx">
<div class="fc th-light">
<div class="body doc cx3">
<main class="ct">
<div class="crow"><p class="crumb"><a :href="withBase('/reference/glossary')">Référence</a><span aria-hidden="true">›</span><span>Cheatsheet</span></p><span class="pg"><a class="pg-a" :href="withBase('/reference/glossary')" aria-label="Page précédente : Glossaire">‹</a><b>2 / 2</b><span class="pg-a off" aria-hidden="true">›</span></span></div>
<header class="dh">
<span class="chip"><i aria-hidden="true"></i>Référence · aide-mémoire · tout en 2 minutes</span>
<h1 id="top">Cheatsheet<a class="header-anchor" href="#top" aria-hidden="true">#</a></h1>
<p class="lead">Aide-mémoire rapide : <b>tout ce qu'il faut en 2 minutes</b>. Raccourcis, commandes, modes de permission, gestion du contexte, structure <code>.claude/</code>, prompt, modèles et anti-patterns, sur une seule page. Valable pour n'importe quel projet.</p>
<div class="retain">
<p class="retain-h">À retenir</p>
<ol>
<li><b><kbd>Esc</kbd> interrompt sans rien perdre</b>, <kbd>Shift+Tab</kbd> change de mode de permission, <kbd>Esc</kbd> <kbd>Esc</kbd> ouvre le rewind.</li>
<li><b>Le contexte se pilote</b> : <code>/compact</code> tôt, <code>/clear</code> entre deux tâches, <code>/context</code> pour voir ce qui l'occupe.</li>
<li><b>Un bon prompt dit quoi, où, comment et comment vérifier</b> ; puis toujours relire le diff (<code>/diff</code>).</li>
</ol>
</div>
</header>
<h2 id="raccourcis-clavier">Raccourcis clavier<a class="header-anchor" href="#raccourcis-clavier" aria-hidden="true">#</a></h2>
<div class="blk">
<div class="cs-keys">
<div class="cs-k"><span class="cs-kk"><kbd>Esc</kbd></span><p>Interrompre Claude ou fermer un dialogue <small>le travail déjà fait est conservé</small></p></div>
<div class="cs-k"><span class="cs-kk"><kbd>Esc</kbd> <kbd>Esc</kbd></span><p>Saisie vide : ouvrir le menu de rewind (checkpoints)</p></div>
<div class="cs-k"><span class="cs-kk"><kbd>Shift+Tab</kbd><i>ou</i><kbd>Alt+M</kbd></span><p>Cycler les <a :href="withBase('/reference/glossary#modes-de-permission')">modes de permission</a> <small><kbd>Alt+M</kbd> sous Windows dans certains terminaux</small></p></div>
<div class="cs-k"><span class="cs-kk"><kbd>Ctrl+C</kbd></span><p>Interrompre l'opération en cours <small>si rien ne tourne : vider la saisie, puis quitter au 2e appui</small></p></div>
<div class="cs-k"><span class="cs-kk"><kbd>Ctrl+B</kbd></span><p>Passer en arrière-plan les commandes Bash et agents en cours</p></div>
<div class="cs-k"><span class="cs-kk"><kbd>Ctrl+O</kbd></span><p>Afficher/masquer le transcript détaillé (appels d'outils)</p></div>
</div>
<p class="src-note">Liste complète : <a href="https://code.claude.com/docs/en/interactive-mode">raccourcis (doc officielle)</a>.</p>
</div>
<h2 id="commandes-integrees">Commandes intégrées<a class="header-anchor" href="#commandes-integrees" aria-hidden="true">#</a></h2>
<div class="blk">
<div class="cs-cg">
<div class="cs-g"><p class="cs-gh">Démarrer et régler</p><dl>
<div><dt><code>/init</code></dt><dd>Générer un CLAUDE.md initial pour le projet</dd></div>
<div><dt><code>/model</code> · <code>/effort</code></dt><dd>Changer de modèle · régler le niveau d'effort</dd></div>
<div><dt><code>/memory</code></dt><dd>Éditer les fichiers CLAUDE.md et gérer l'<a :href="withBase('/reference/glossary#auto-memory')">auto memory</a></dd></div>
<div><dt><code>/permissions</code></dt><dd>Gérer les <a :href="withBase('/reference/glossary#regles-de-permission')">règles allow / ask / deny</a></dd></div>
</dl></div>
<div class="cs-g"><p class="cs-gh">Contexte et conversations</p><dl>
<div><dt><code>/clear</code></dt><dd>Démarrer une nouvelle conversation au contexte vide (l'ancienne reste accessible via <code>/resume</code>)</dd></div>
<div><dt><code class="w">/compact [instructions]</code></dt><dd>Libérer du contexte en résumant la conversation</dd></div>
<div><dt><code>/context</code></dt><dd>Visualiser l'utilisation du contexte et les fichiers mémoire chargés</dd></div>
<div><dt><code>/resume</code></dt><dd>Reprendre une conversation</dd></div>
<div><dt><code>/rewind</code></dt><dd>Revenir à un point antérieur (conversation et/ou code) ; n'annule pas les commandes ni les agents (<a :href="withBase('/concepts/which-mechanism#annuler-une-erreur-rewind-ou-git')"><code>/rewind</code> ou git ?</a>)</dd></div>
</dl></div>
<div class="cs-g"><p class="cs-gh">Planifier et suivre</p><dl>
<div><dt><code class="w">/plan [description]</code></dt><dd>Entrer en <a :href="withBase('/reference/glossary#plan-mode')">mode Plan</a> (exploration en lecture seule)</dd></div>
<div><dt><code>/diff</code></dt><dd>Revoir les changements de l'arbre de travail</dd></div>
<div><dt><code>/tasks</code></dt><dd>Voir et gérer le travail en arrière-plan (shells, <a :href="withBase('/reference/glossary#agent')">subagents</a>)</dd></div>
<div><dt><code>/usage</code></dt><dd>Coût de la session et limites du forfait</dd></div>
</dl></div>
</div>
<p class="src-note">Liste complète : <a href="https://code.claude.com/docs/en/commands">commandes (doc officielle)</a>.</p>
</div>
<h2 id="modes-de-permission">Modes de permission<a class="header-anchor" href="#modes-de-permission" aria-hidden="true">#</a></h2>
<div class="blk">
<div class="modes">
<div class="md md-k"><code>default</code><b>Manual</b><span>Demande avant chaque action non pré-autorisée.</span></div>
<div class="md"><code>acceptEdits</code><b>Accept Edits</b><span>Éditions de fichiers acceptées, le reste est demandé.</span></div>
<div class="md"><code>plan</code><b>Plan</b><span>Lecture et commandes en lecture seule uniquement.</span></div>
<div class="md"><code>auto</code><b>Auto</b><span>Un classifieur valide les actions en arrière-plan.</span></div>
<div class="md"><code>dontAsk</code><b>Don't Ask</b><span>Refuse automatiquement tout ce qui n'est pas pré-autorisé.</span></div>
<div class="md md-x"><code>bypassPermissions</code><b>Bypass</b><span>Aucune demande : environnements isolés uniquement.</span></div>
</div>
<p class="src-note">Cycler : <kbd>Shift+Tab</kbd>. Détails et choix du mode : <a :href="withBase('/concepts/which-mechanism#quel-mode-de-permission-a-quelle-etape')">Quel mode de permission, à quelle étape</a> · <a :href="withBase('/introduction/#modes')">les modes en un coup d'œil</a> · <a href="https://code.claude.com/docs/en/permission-modes">doc officielle</a>.</p>
</div>
<h2 id="gestion-du-contexte">Gestion du contexte<a class="header-anchor" href="#gestion-du-contexte" aria-hidden="true">#</a></h2>
<div class="blk">
<p>Claude Code <b>compacte automatiquement</b> la conversation (<a :href="withBase('/reference/glossary#compaction')">compaction</a>) quand le contexte approche de sa limite (seuil réglable avec <code>/autocompact</code>). Selon le modèle et le fournisseur, la fenêtre peut atteindre <b>1M tokens</b>. Les seuils ci-dessous sont une <b>recommandation</b> de ce wiki pour garder un raisonnement de qualité, pas une règle de l'outil.</p>
<div class="cs-ctx" aria-label="Seuils recommandés">
<div class="cs-c" style="--fc:#15803D"><span class="cs-ck">Seuil recommandé</span><b>&lt; 70%</b><span>Normal : travailler</span></div>
<div class="cs-c" style="--fc:#C2410C"><span class="cs-ck">Seuil recommandé</span><b>~70%</b><span><code>/compact</code> : compresser en gardant l'essentiel</span></div>
<div class="cs-c" style="--fc:#C81E5B"><span class="cs-ck">Seuil recommandé</span><b>~85%</b><span><code>/compact</code> urgent, ou passer les tâches lourdes à des subagents</span></div>
<div class="cs-c" style="--fc:#475569"><span class="cs-ck">À tout moment</span><b>Changement de tâche</b><span><code>/clear</code> : repartir sur un contexte vide</span></div>
</div>
<div class="tips">
<p><b>Bonne pratique</b></p>
<p>Compacter tôt, de préférence à un point de transition, avec des instructions (<code class="p">/compact garde les décisions d'architecture</code>). <code>/context</code> montre ce qui occupe la fenêtre. Voir <a href="https://code.claude.com/docs/en/costs">Costs (doc officielle)</a>.</p>
</div>
</div>
<h2 id="structure-claude-en-30-secondes">Structure <code>.claude/</code> en 30 secondes<a class="header-anchor" href="#structure-claude-en-30-secondes" aria-hidden="true">#</a></h2>
<div class="blk">
<div class="cs-tree"><pre>.claude/
├── settings.json     # allow/ask/deny (le pare-feu)
├── agents/           # Instances spécialisées (1 fichier = 1 tâche)
├── skills/           # Connaissances + workflows (SKILL.md + references/)
├── rules/            # Contexte auto-injecté (&lt; 30 lignes : repère recommandé)
└── commands/         # Slash commands (format historique, fusionné avec skills)</pre><div class="cs-def">
<p class="cs-gh">Définitions (glossaire)</p>
<p class="cs-ch"><a :href="withBase('/reference/glossary#agent')">agent</a><a :href="withBase('/reference/glossary#skill')">skill</a><a :href="withBase('/reference/glossary#rule')">rule</a><a :href="withBase('/reference/glossary#hook')">hook</a><a :href="withBase('/reference/glossary#mcp')">MCP</a></p>
<p class="cs-gh">Pages Concepts</p>
<p class="cs-ch"><a :href="withBase('/concepts/settings')">Settings</a><a :href="withBase('/concepts/agents')">Agents</a><a :href="withBase('/concepts/skills')">Skills</a><a :href="withBase('/concepts/rules')">Rules</a><a :href="withBase('/concepts/commands')">Commands</a><a :href="withBase('/introduction/architecture')">Architecture .claude/</a></p>
</div>
</div>
</div>
<h2 id="formule-de-prompt-efficace">Formule de prompt efficace<a class="header-anchor" href="#formule-de-prompt-efficace" aria-hidden="true">#</a></h2>
<div class="blk">
<div class="idc cs-4">
<div class="idc-i"><span class="idc-k">Quoi</span><p>« Dans [fichier], [action précise] »</p></div>
<div class="idc-i"><span class="idc-k">Où</span><p>« lignes [N-M] » ou « [fonction/classe] »</p></div>
<div class="idc-i"><span class="idc-k">Comment</span><p>Contraintes, style, framework</p></div>
<div class="idc-i"><span class="idc-k">Vérifier</span><p>« lance les tests » ou « montre le diff »</p></div>
</div>
<p class="cs-ex"><b>Exemple</b></p><pre>Dans src/auth/login.ts, ajouter un refresh token JWT.
Suivre le pattern de src/auth/register.ts.
Lancer les tests après l'implémentation.</pre></div>
<h2 id="modeles-disponibles">Modèles disponibles<a class="header-anchor" href="#modeles-disponibles" aria-hidden="true">#</a></h2>
<div class="blk">
<div class="cs-mdl">
<div class="cs-m"><div class="cs-mh"><b>Fable 5.1</b><span class="cs-cost" aria-label="coût très élevé">$$$$</span></div><code class="p">claude-fable-5-1</code><p>Tâches les plus exigeantes</p></div>
<div class="cs-m"><div class="cs-mh"><b>Opus 5.5</b><span class="cs-cost" aria-label="coût élevé">$$$</span></div><code class="p">claude-opus-5-5</code><p>Raisonnement complexe, analyse</p></div>
<div class="cs-m"><div class="cs-mh"><b>Sonnet 5.5</b><span class="cs-cost" aria-label="coût moyen">$$</span></div><code class="p">claude-sonnet-5-5</code><p>Implémentation, planification</p></div>
<div class="cs-m"><div class="cs-mh"><b>Haiku 4.5</b><span class="cs-cost" aria-label="coût faible">$</span></div><code class="p">claude-haiku-4-5-20251001</code><p>Audit, vérifications</p></div>
</div>
<p class="cs-hm"><span class="hm-t">Chez nous</span>Haiku sert aux agents d'audit et de vérification : <code>health-check</code> et l'auditor <code>legacy-functional-analyzer-auditor</code>.</p>
<p>Alias utilisables dans <code>model</code> (settings, agents, skills) : <code>fable</code>, <code>opus</code>, <code>sonnet</code>, <code>haiku</code>, et <code>inherit</code> (reprendre le modèle de la session). Choisir le modèle d'un agent : <a :href="withBase('/concepts/agents#quel-modele-choisir')">Agents, quel modèle choisir ?</a></p>
<p class="src-note">Coûts en ordre de grandeur relatif ; montants exacts : <a href="https://www.anthropic.com/pricing">tarifs</a>.</p>
</div>
<h2 id="anti-patterns-a-eviter">Anti-patterns à éviter<a class="header-anchor" href="#anti-patterns-a-eviter" aria-hidden="true">#</a></h2>
<div class="blk">
<div class="mtx mtx-2 cs-ap">
<div class="mtx-r mtx-hd"><span class="cs-no"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M18 6 6 18M6 6l12 12"></path></svg>Ne pas faire</span><span class="cs-yes"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M20 6 9 17l-5-5"></path></svg>Faire</span></div>
<div class="mtx-r"><span>Prompts vagues (« fix this »)</span><span>Préciser fichier, ligne, comportement attendu</span></div>
<div class="mtx-r"><span>Accepter sans lire le diff</span><span>Toujours relire les changements (<code>/diff</code>)</span></div>
<div class="mtx-r"><span>Laisser le contexte se remplir sans contrôle</span><span><code>/compact</code> tôt, <code>/clear</code> entre deux tâches</span></div>
<div class="mtx-r"><span>Opus pour tout</span><span>Haiku pour le simple, Sonnet pour l'implémentation</span></div>
<div class="mtx-r"><span>Un agent qui fait tout</span><span>1 agent = 1 responsabilité</span></div>
<div class="mtx-r"><span>Conventions dans CLAUDE.md</span><span>Conventions dans les skills</span></div>
</div>
<div class="home">
<p class="home-k"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="m3 10 9-7 9 7v10a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"></path><path d="M9 22V12h6v10"></path></svg>Chez nous</p>
<p>Le projet de modernisation passe toutes les commandes backend par Docker (<code class="w">docker compose exec -T app …</code>, sans <code class="w">| cat</code> pour garder le code de sortie) et réserve le commit à <code>/dev:commit</code>, commande que seul l'utilisateur peut lancer. Seule exception : le lanceur <code>/mod-migrate-feature</code> commite chaque lot vérifié, après confirmation (<code class="w">git commit</code> est en <code>ask</code>).</p>
</div>
</div>
<h2 id="ressources">Ressources<a class="header-anchor" href="#ressources" aria-hidden="true">#</a></h2>
<div class="blk">
<div class="rfs">
<a class="rf" href="https://code.claude.com/docs/en/commands"><b>Documentation officielle, commandes</b><span>Toutes les commandes intégrées.</span></a>
<a class="rf" href="https://code.claude.com/docs/en/interactive-mode"><b>Documentation officielle, raccourcis et mode interactif</b><span>Tous les raccourcis clavier et le mode interactif.</span></a>
<a class="rf" href="https://agentskills.io"><b>Standard Agent Skills</b><span>Le standard ouvert des skills.</span></a>
</div>
</div>
<p class="src-note">Page vérifiée avec <b>Claude Code v2.1.295</b> contre la documentation officielle le 10 octobre 2026 ; une fonctionnalité plus récente peut manquer : voir le <a href="https://code.claude.com/docs/en/changelog">journal des modifications</a>.</p>
<nav class="pn" aria-label="Pages de la rubrique">
<a :href="withBase('/reference/glossary')"><span>← Précédent</span><b>Glossaire</b></a>
</nav>
</main>
<aside class="otl" aria-label="Sur cette page">
<p class="otl-t">Sur cette page</p>
<nav class="otl-l">
<a class="cur" href="#raccourcis-clavier">Raccourcis clavier</a>
<a href="#commandes-integrees">Commandes intégrées</a>
<a href="#modes-de-permission">Modes de permission</a>
<a href="#gestion-du-contexte">Gestion du contexte</a>
<a href="#structure-claude-en-30-secondes">Structure .claude/ en 30 secondes</a>
<a href="#formule-de-prompt-efficace">Formule de prompt efficace</a>
<a href="#modeles-disponibles">Modèles disponibles</a>
<a href="#anti-patterns-a-eviter">Anti-patterns à éviter</a>
<a href="#ressources">Ressources</a>
</nav>
</aside>
</div>
</div>
<FondaSpy />
</div>
