---
layout: page
title: "Démarrage rapide"
description: "Configurer Claude Code sur un projet en sept étapes : CLAUDE.md, dossier .claude/, première rule, skill et agent, permissions et premiers réglages, chacune avec son test."
---

<script setup>
import { withBase } from 'vitepress'
</script>

<!-- Page générée depuis la planche validée (artifact « Planches menu Fonda-Code ») ; le texte reste ici, donc cherchable. -->
<div class="fcx">
<div class="fc th-light">
<div class="body doc cx3">
<main class="ct">
<div class="crow"><p class="crumb"><a :href="withBase('/guide/getting-started')">Bonnes pratiques</a><span aria-hidden="true">›</span><span>Démarrage rapide</span></p><span class="pg"><span class="pg-a off" aria-hidden="true">‹</span><b>1 / 3</b><a class="pg-a" :href="withBase('/guide/best-practices')" aria-label="Page suivante : Règles d&#x27;or">›</a></span></div>
<header class="dh">
<span class="chip"><i aria-hidden="true"></i>Bonnes pratiques · 15 minutes · une configuration en sept étapes</span>
<h1 id="top">Démarrage rapide<a class="header-anchor" href="#top" aria-hidden="true">#</a></h1>
<p class="lead">Une première configuration Claude Code complète, pas à pas : un <code>CLAUDE.md</code>, le dossier <code>.claude/</code>, une rule, une skill, un agent et des permissions. Chaque étape dit <b>ce qu'on fait</b>, montre <b>le fichier obtenu</b> et <b>comment le tester</b>.</p>
<div class="retain">
<p class="retain-h">À retenir</p>
<ol>
<li><b>Commencez par <code>/init</code></b>, puis gardez <code>CLAUDE.md</code> court (moins de 200 lignes) : il est chargé à chaque session.</li>
<li><b>Testez chaque brique dès sa création</b> : <code>/context</code> pour une rule, l'appel <code>/nom</code> pour une skill, une demande explicite pour un agent.</li>
<li><b>Commitez chaque état qui fonctionne</b> : <code>/rewind</code> n'annule ni les commandes ni le travail des agents.</li>
</ol>
</div>
</header>
<h2 id="apercu">Le parcours en un coup d'œil<a class="header-anchor" href="#apercu" aria-hidden="true">#</a></h2>
<div class="blk">
<p>Après les <a href="#prerequis">prérequis</a>, sept étapes. Chaque carte renvoie à son étape et indique le fichier qu'elle produit.</p>
<div class="dlm">
<a class="dl" href="#etape-1-initialiser-claude-md" style="--fc:#003CBE"><span class="dl-n">1</span><b>Initialiser <code>CLAUDE.md</code></b><span><code>CLAUDE.md</code></span></a>
<a class="dl" href="#etape-2-creer-le-dossier-claude" style="--fc:#475569"><span class="dl-n">2</span><b>Créer le dossier <code>.claude/</code></b><span><code>agents/</code> <code>skills/</code> <code>rules/</code></span></a>
<a class="dl" href="#etape-3-premiere-rule" style="--fc:#003CBE"><span class="dl-n">3</span><b>Première rule</b><span><code>rules/git.md</code></span></a>
<a class="dl" href="#etape-4-premiere-skill" style="--fc:#003CBE"><span class="dl-n">4</span><b>Première skill</b><span><code class="p">skills/quality-check/SKILL.md</code></span></a>
<a class="dl" href="#etape-5-premier-agent" style="--fc:#00287F"><span class="dl-n">5</span><b>Premier agent</b><span><code class="p">agents/code-explainer.md</code></span></a>
<a class="dl" href="#etape-6-configurer-les-permissions" style="--fc:#C81E5B"><span class="dl-n">6</span><b>Configurer les permissions</b><span><code>settings.json</code></span></a>
<a class="dl" href="#etape-7-premiers-reglages" style="--fc:#475569"><span class="dl-n">7</span><b>Premiers réglages</b><span><code>/permissions</code>, <code>/model</code>, <kbd>Shift+Tab</kbd>…</span></a>
<a class="dl" href="#structure-obtenue" style="--fc:#15803D"><span class="dl-n">✓</span><b>Structure obtenue</b><span>l'arborescence complète</span></a>
</div>
</div>
<h2 id="prerequis">Prérequis<a class="header-anchor" href="#prerequis" aria-hidden="true">#</a></h2>
<div class="blk">
<ol class="fct gs-f3">
<li><b>Claude Code installé</b><span>Méthode recommandée : l'<b>installeur natif</b>, qui assure les mises à jour automatiques (commandes ci-dessous).</span></li>
<li><b>Un compte Pro, Max, Team, Enterprise ou Console</b><span>L'offre gratuite de claude.ai n'inclut pas Claude Code. Autre possibilité : un fournisseur tiers (Amazon Bedrock, Google Cloud Vertex AI, Microsoft Foundry).</span></li>
<li><b>Un projet existant</b><span>Avec un dossier <code>.git/</code>.</span></li>
</ol>
<div class="mtx mtx-2 gs-k">
<div class="mtx-r mtx-hd"><span>Système</span><span>Installeur natif (recommandé)</span></div>
<div class="mtx-r"><span>macOS, Linux, WSL</span><span><code class="p">curl -fsSL https://claude.ai/install.sh | bash</code></span></div>
<div class="mtx-r"><span>Windows PowerShell</span><span><code class="p">irm https://claude.ai/install.ps1 | iex</code></span></div>
<div class="mtx-r"><span>Windows CMD</span><span><code class="p">curl -fsSL https://claude.ai/install.cmd -o install.cmd &amp;&amp; install.cmd &amp;&amp; del install.cmd</code></span></div>
<div class="mtx-r"><span>Alternatives</span><span>Homebrew, WinGet, <code class="p">npm install -g @anthropic-ai/claude-code</code> (Node.js 22+), ou l'extension VS Code. Voir la <a href="https://code.claude.com/docs/en/setup">page d'installation</a>.</span></div>
</div>
<div class="gs-ck">
<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M20 6 9 17l-5-5"></path></svg>
<p><b>Vérifier</b> l'installation avec <code class="w">claude --version</code>, puis lancer <code>claude</code> dans le dossier du projet.</p>
</div>
</div>
<h2 id="etape-1-initialiser-claude-md">Étape 1 · Initialiser <code>CLAUDE.md</code><a class="header-anchor" href="#etape-1-initialiser-claude-md" aria-hidden="true">#</a></h2>
<div class="blk">
<div class="idc">
<div class="idc-i"><span class="idc-k">Ce qu'on fait</span><p>Décrire le projet à Claude : stack, commandes, conventions.</p></div>
<div class="idc-i"><span class="idc-k">Fichier obtenu</span><p><code>CLAUDE.md</code>, à la racine du projet.</p></div>
<div class="idc-i"><span class="idc-k">Vérifier</span><p><code>/context</code> (fichiers mémoire chargés).</p></div>
</div>
<div class="duel">
<div class="du" style="--fc:#003CBE"><div class="du-h"><span class="ico"><svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3l1.9 5.1L19 10l-5.1 1.9L12 17l-1.9-5.1L5 10l5.1-1.9z"></path></svg></span><div><b><code>/init</code></b><small>alternative rapide</small></div></div><p>Dans Claude Code, <code>/init</code> génère automatiquement un <code>CLAUDE.md</code> adapté à votre projet : il analyse la structure, la stack et les commandes.</p></div>
<span class="du-or">ou</span>
<div class="du" style="--fc:#475569"><div class="du-h"><span class="ico"><svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"></path><path d="M14 2v6h6"></path><path d="M8 13h8M8 17h6"></path></svg></span><div><b>À la main</b><small>sur le modèle ci-dessous</small></div></div><p>Créer manuellement un fichier <code>CLAUDE.md</code> à la racine du projet, avec la stack, les commandes et les conventions.</p></div>
</div>
<p><code>CLAUDE.md</code> écrit à la main :</p><pre># Mon Projet
<span></span>
## Stack
- Runtime : Node.js 20
- Framework : Express
- Base de données : PostgreSQL
- Tests : Jest
<span></span>
## Commandes
- `npm test` : Lancer les tests
- `npm run lint` : Vérifier le style
- `npm run build` : Build de production
<span></span>
## Conventions
- camelCase pour les variables et fonctions
- PascalCase pour les classes
- Tests avant code (TDD)</pre><div class="tps">
<div class="tp"><b>Court et factuel</b><p>Gardez le fichier court (moins de 200 lignes recommandées) : Claude le charge à chaque session.</p></div>
<div class="tp"><b>Déjà un <code>AGENTS.md</code> ?</b><p>Si le dépôt contient déjà un <code>AGENTS.md</code> (utilisé par d'autres agents de code) et aucun <code>CLAUDE.md</code>, Claude Code le lit à la place.</p></div>
</div>
<div class="gs-ck">
<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M20 6 9 17l-5-5"></path></svg>
<p><b>Tester</b> : lancer <code>/context</code> et vérifier que <code>CLAUDE.md</code> figure parmi les fichiers mémoire chargés.</p>
</div>
<p class="gs-go"><span class="gs-go-k">Aller plus loin</span><a :href="withBase('/concepts/claude-md')"><code>CLAUDE.md</code></a> (bien l'écrire, pièges)<span class="gs-go-s">Doc officielle</span><a href="https://code.claude.com/docs/en/memory">mémoire et <code>CLAUDE.md</code></a>, <a href="https://code.claude.com/docs/en/memory#agents-md"><code>/init</code> et <code>AGENTS.md</code></a></p>
</div>
<h2 id="etape-2-creer-le-dossier-claude">Étape 2 · Créer le dossier <code>.claude/</code><a class="header-anchor" href="#etape-2-creer-le-dossier-claude" aria-hidden="true">#</a></h2>
<div class="blk">
<div class="idc">
<div class="idc-i"><span class="idc-k">Ce qu'on fait</span><p>Préparer les dossiers qui accueilleront les briques du projet.</p></div>
<div class="idc-i"><span class="idc-k">Fichier obtenu</span><p><code>.claude/</code> avec <code>agents/</code>, <code>skills/</code> et <code>rules/</code>, encore vides.</p></div>
<div class="idc-i"><span class="idc-k">Rempli aux étapes</span><p><a href="#etape-3-premiere-rule">3</a> (<code>rules/</code>), <a href="#etape-4-premiere-skill">4</a> (<code>skills/</code>) et <a href="#etape-5-premier-agent">5</a> (<code>agents/</code>).</p></div>
</div><pre>mkdir -p .claude/{agents,skills,rules}</pre><div class="tips">
<p><b>Et <code>commands/</code> ?</b></p>
<p>Les commandes sont désormais fusionnées dans les skills : une action déclenchée par <code>/nom</code> se crée comme une skill (<code class="p">.claude/skills/&lt;nom&gt;/SKILL.md</code>). Le dossier <code>commands/</code> reste lu, mais c'est un format historique.</p>
</div>
<p class="gs-go"><span class="gs-go-k">Aller plus loin</span><a :href="withBase('/introduction/architecture')">Architecture <code>.claude/</code></a> (rôle de chaque dossier)<span class="gs-go-s">Doc officielle</span><a href="https://code.claude.com/docs/en/features-overview">Extend Claude Code</a></p>
</div>
<h2 id="etape-3-premiere-rule">Étape 3 · Première rule<a class="header-anchor" href="#etape-3-premiere-rule" aria-hidden="true">#</a></h2>
<div class="blk">
<div class="idc">
<div class="idc-i"><span class="idc-k">Ce qu'on fait</span><p>Standardiser les commits avec une <a :href="withBase('/reference/glossary#rule')">rule</a>.</p></div>
<div class="idc-i"><span class="idc-k">Fichier obtenu</span><p><code class="p">.claude/rules/git.md</code></p></div>
<div class="idc-i"><span class="idc-k">Vérifier</span><p><code>/context</code> (section des fichiers mémoire).</p></div>
</div>
<div class="duel">
<div class="du" style="--fc:#003CBE"><div class="du-h"><span class="ico"><svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="m3 7 2 2 4-4"></path><path d="m3 17 2 2 4-4"></path><path d="M13 6h8M13 12h8M13 18h8"></path></svg></span><div><b>Sans frontmatter</b><small>le fichier à créer</small></div></div><p>Sans <a :href="withBase('/reference/glossary#frontmatter')">frontmatter</a>, la rule est <b>chargée à chaque session</b> :</p><pre># Git
<span></span>
- Toujours utiliser Conventional Commits : `type(scope): description`
- Types : feat, fix, refactor, docs, test, chore
- Ne jamais force-push sur main</pre></div>
<span class="du-or">ou</span>
<div class="du" style="--fc:#003CBE"><div class="du-h"><span class="ico"><svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M3 6h18M6 12h12M10 18h4"></path></svg></span><div><b>Avec <code>paths</code></b><small>en tête du fichier</small></div></div><p>Pour ne la charger que <b>lorsque Claude travaille sur certains fichiers</b>, ajouter un frontmatter <code>paths</code> :</p><pre>---
paths:
  - "src/api/**/*.ts"
---</pre></div>
</div>
<div class="gs-ck">
<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M20 6 9 17l-5-5"></path></svg>
<p><b>Tester</b> : lancer <code>/context</code> et vérifier que la rule apparaît dans la section des fichiers mémoire.</p>
</div>
<p class="gs-go"><span class="gs-go-k">Aller plus loin</span><a :href="withBase('/concepts/rules')">Rules</a> (<code>paths</code>, pièges des globs)<span class="gs-go-s">Doc officielle</span><a href="https://code.claude.com/docs/en/memory#organize-rules-with-claude/rules/">rules</a></p>
</div>
<h2 id="etape-4-premiere-skill">Étape 4 · Première skill<a class="header-anchor" href="#etape-4-premiere-skill" aria-hidden="true">#</a></h2>
<div class="blk">
<div class="idc">
<div class="idc-i"><span class="idc-k">Ce qu'on fait</span><p>Créer une <a :href="withBase('/reference/glossary#skill')">skill</a> de revue de code, appelée par <code>/quality-check</code>.</p></div>
<div class="idc-i"><span class="idc-k">Fichier obtenu</span><p><code class="p">.claude/skills/quality-check/SKILL.md</code></p></div>
<div class="idc-i"><span class="idc-k">Vérifier</span><p><code class="w">/quality-check src/auth/</code>, <code>/skills</code>.</p></div>
</div>
<div class="warnx">
<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M10.3 3.9 1.8 18a2 2 0 0 0 1.7 3h17a2 2 0 0 0 1.7-3L13.7 3.9a2 2 0 0 0-3.4 0z"></path><path d="M12 9v4M12 17h.01"></path></svg>
<p><b>Éviter les noms des skills intégrées.</b> Ne pas nommer sa skill <code>code-review</code> : ce nom est déjà pris par une skill intégrée de Claude Code (<code>/code-review</code>).</p>
</div><pre>---
name: quality-check
description: Review de code avec checklist qualité
disable-model-invocation: true
---
<span></span>
# Quality Check
<span></span>
Analyser $ARGUMENTS, ou à défaut les fichiers modifiés, et vérifier :
<span></span>
1. **Lisibilité** : nommage clair, fonctions courtes
2. **Sécurité** : pas d'injection, validation des entrees
3. **Tests** : couverture des cas principaux et limites
4. **Performance** : pas de N+1, pas de boucles inutiles
<span></span>
Donner un verdict : APPROVED / CORRECTIONS NEEDED</pre><div class="gs-ck">
<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M20 6 9 17l-5-5"></path></svg>
<p><b>Tester</b> : <code class="w">/quality-check src/auth/</code> (<code>src/auth/</code> remplace <code>$ARGUMENTS</code>). La commande <code>/skills</code> liste les skills disponibles.</p>
</div>
<p class="gs-go"><span class="gs-go-k">Aller plus loin</span><a :href="withBase('/concepts/skills')">Skills</a> (description, déclenchement, pièges)<span class="gs-go-s">Doc officielle</span><a href="https://code.claude.com/docs/en/skills">skills et frontmatter complet</a></p>
</div>
<h2 id="etape-5-premier-agent">Étape 5 · Premier agent<a class="header-anchor" href="#etape-5-premier-agent" aria-hidden="true">#</a></h2>
<div class="blk">
<div class="idc">
<div class="idc-i"><span class="idc-k">Ce qu'on fait</span><p>Créer un <a :href="withBase('/reference/glossary#agent')">agent</a> qui explique le code, limité à la lecture (<code>Read</code>, <code>Glob</code>, <code>Grep</code>) et au modèle <code>haiku</code>.</p></div>
<div class="idc-i"><span class="idc-k">Fichier obtenu</span><p><code class="p">.claude/agents/code-explainer.md</code></p></div>
<div class="idc-i"><span class="idc-k">Vérifier</span><p>Une demande qui nomme l'agent, puis <code>/tasks</code>.</p></div>
</div><pre>---
name: code-explainer
description: Explique le code avec des analogies et diagrammes
tools: Read, Glob, Grep
model: haiku
---
<span></span>
Quand on te demande d'expliquer du code :
<span></span>
1. Commence par une analogie du quotidien
2. Dessine un diagramme ASCII du flux
3. Explique étape par étape
4. Signale un piege courant</pre><div class="gs-ck">
<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M20 6 9 17l-5-5"></path></svg>
<p><b>Tester</b> : demander « Utilise l'agent code-explainer pour expliquer <code>src/auth/login.ts</code> ». L'agent s'exécute dans son propre contexte (en arrière-plan par défaut) ; <code>/tasks</code> liste le travail en cours.</p>
</div>
<p class="gs-go"><span class="gs-go-k">Aller plus loin</span><a :href="withBase('/concepts/agents')">Agents</a> (modèle, outils, parallélisme)<span class="gs-go-s">Doc officielle</span><a href="https://code.claude.com/docs/en/sub-agents">sub-agents</a></p>
</div>
<h2 id="etape-6-configurer-les-permissions">Étape 6 · Configurer les permissions<a class="header-anchor" href="#etape-6-configurer-les-permissions" aria-hidden="true">#</a></h2>
<div class="blk">
<div class="idc">
<div class="idc-i"><span class="idc-k">Ce qu'on fait</span><p>Dire ce que Claude exécute sans demander, ce qu'il doit demander et ce qui lui est interdit.</p></div>
<div class="idc-i"><span class="idc-k">Fichier obtenu</span><p><code class="p">.claude/settings.json</code></p></div>
<div class="idc-i"><span class="idc-k">Vérifier</span><p><code>/permissions</code> (règles allow / ask / deny).</p></div>
</div><pre>{
  "permissions": {
    "defaultMode": "default",
    "allow": [
      "Bash(npm test *)",
      "Bash(npm run lint *)",
      "Bash(git status)",
      "Bash(git diff *)",
      "Bash(git log *)"
    ],
    "ask": [
      "Bash(git commit *)",
      "Bash(git push *)"
    ],
    "deny": [
      "Read(.env*)",
      "Bash(rm -rf *)"
    ]
  }
}</pre><div class="warnx">
<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M10.3 3.9 1.8 18a2 2 0 0 0 1.7 3h17a2 2 0 0 0 1.7-3L13.7 3.9a2 2 0 0 0-3.4 0z"></path><path d="M12 9v4M12 17h.01"></path></svg>
<p><code class="w">Bash(rm -rf *)</code> ne bloque que cette forme exacte (<code class="w">rm -fr</code>, <code class="w">rm -r -f</code> passent) : voir <a :href="withBase('/concepts/hooks#couches-de-securite')">Hooks, couches de sécurité</a>.</p>
</div>
<div class="mtx mtx-2 gs-k">
<div class="mtx-r mtx-hd"><span>Clé</span><span>Effet</span></div>
<div class="mtx-r"><span><code>allow</code></span><span>Exécuté sans confirmation (<a :href="withBase('/reference/glossary#regles-de-permission')">règles de permission</a>).</span></div>
<div class="mtx-r"><span><code>ask</code></span><span>Toujours demander.</span></div>
<div class="mtx-r"><span><code>deny</code></span><span>Toujours bloqué, <b>prioritaire</b> sur les deux autres.</span></div>
<div class="mtx-r"><span><code>defaultMode</code></span><span>Mode de permission au démarrage (<code>default</code>, <code>acceptEdits</code>, <code>plan</code>…). Voir les <a href="https://code.claude.com/docs/en/permission-modes">modes de permission</a> et, pour choisir, <a :href="withBase('/concepts/which-mechanism#quel-mode-de-permission-a-quelle-etape')">L'essentiel</a>.</span></div>
<div class="mtx-r"><span><code>Read(...)</code>, <code>Edit(...)</code></span><span>Les règles de fichiers s'écrivent avec <code>Read(...)</code> et <code>Edit(...)</code> (<code>Edit</code> couvre tous les outils d'écriture).</span></div>
</div>
<div class="gs-ck">
<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M20 6 9 17l-5-5"></path></svg>
<p><b>Tester</b> : lancer <code>/permissions</code> et vérifier que les règles allow / ask / deny du fichier y figurent.</p>
</div>
<p class="gs-go"><span class="gs-go-k">Aller plus loin</span><a :href="withBase('/concepts/settings')">Settings</a>, <a :href="withBase('/concepts/which-mechanism#consigne-ou-blocage')">Consigne ou blocage ?</a><span class="gs-go-s">Doc officielle</span><a href="https://code.claude.com/docs/en/permissions">permissions</a>, <a href="https://code.claude.com/docs/en/permission-modes">modes de permission</a></p>
</div>
<h2 id="etape-7-premiers-reglages">Étape 7 · Premiers réglages<a class="header-anchor" href="#etape-7-premiers-reglages" aria-hidden="true">#</a></h2>
<div class="blk">
<div class="idc">
<div class="idc-i"><span class="idc-k">Ce qu'on fait</span><p>Prendre en main les commandes et raccourcis qui règlent la session.</p></div>
<div class="idc-i"><span class="idc-k">Fichier obtenu</span><p>Aucun nouveau fichier : tout se fait depuis Claude Code.</p></div>
<div class="idc-i"><span class="idc-k">Avant de continuer</span><p><a href="#commitez-chaque-etat">Commiter</a> l'état obtenu.</p></div>
</div>
<div class="mtx mtx-2 gs-k">
<div class="mtx-r mtx-hd"><span>Commande / raccourci</span><span>Usage</span></div>
<div class="mtx-r"><span><code>/permissions</code></span><span>Voir et modifier les règles allow / ask / deny</span></div>
<div class="mtx-r"><span><code>/memory</code></span><span>Éditer <code>CLAUDE.md</code>, <code>CLAUDE.local.md</code> et activer/désactiver l'<a :href="withBase('/reference/glossary#auto-memory')">auto memory</a></span></div>
<div class="mtx-r"><span><code>/model</code></span><span>Changer de modèle</span></div>
<div class="mtx-r"><span><code>/effort</code></span><span>Régler le niveau d'effort (<code>low</code> → <code>max</code>)</span></div>
<div class="mtx-r"><span><kbd>Shift+Tab</kbd></span><span>Faire défiler les modes de permission, dont le <b><a :href="withBase('/reference/glossary#plan-mode')">plan mode</a></b> (analyse sans modification)</span></div>
<div class="mtx-r"><span><code>/context</code></span><span>Visualiser l'occupation du contexte et les fichiers mémoire chargés</span></div>
<div class="mtx-r"><span><code>/skills</code></span><span>Lister les skills disponibles</span></div>
<div class="mtx-r"><span><code>/doctor</code></span><span>Diagnostiquer l'installation, les réglages et les <code>CLAUDE.md</code></span></div>
</div>
<div class="warnx" id="commitez-chaque-etat">
<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M10.3 3.9 1.8 18a2 2 0 0 0 1.7 3h17a2 2 0 0 0 1.7-3L13.7 3.9a2 2 0 0 0-3.4 0z"></path><path d="M12 9v4M12 17h.01"></path></svg>
<p><b>Commitez chaque état qui fonctionne.</b> <code>/rewind</code> (<kbd>Esc</kbd> <kbd>Esc</kbd>) n'annule ni ce que font les commandes (Docker, npm, générateurs) ni le travail des agents. Un commit à chaque étape qui marche vous donne un point de retour fiable. Voir <a :href="withBase('/concepts/which-mechanism#annuler-une-erreur-rewind-ou-git')"><code>/rewind</code> ou git ?</a></p>
</div>
<p class="gs-go"><span class="gs-go-k">Aller plus loin</span><a :href="withBase('/reference/cheatsheet')">Cheatsheet</a><span class="gs-go-s">Doc officielle</span><a href="https://code.claude.com/docs/en/commands">commandes</a>, <a href="https://code.claude.com/docs/en/interactive-mode">raccourcis</a></p>
</div>
<h2 id="structure-obtenue">Structure obtenue<a class="header-anchor" href="#structure-obtenue" aria-hidden="true">#</a></h2>
<div class="blk">
<div class="gs-tree"><pre>mon-projet/
├── CLAUDE.md
├── .claude/
│   ├── settings.json
│   ├── agents/
│   │   └── code-explainer.md
│   ├── skills/
│   │   └── quality-check/
│   │       └── SKILL.md
│   └── rules/
│       └── git.md
└── src/</pre><ol class="gs-leg">
<li><a class="gs-sn" href="#etape-1-initialiser-claude-md">1</a><span><code>CLAUDE.md</code> : contexte du projet</span></li>
<li><a class="gs-sn" href="#etape-2-creer-le-dossier-claude">2</a><span><code>.claude/</code> et ses trois dossiers</span></li>
<li><a class="gs-sn" href="#etape-3-premiere-rule">3</a><span><code>rules/git.md</code> : conventions de commit</span></li>
<li><a class="gs-sn" href="#etape-4-premiere-skill">4</a><span><code class="p">skills/quality-check/SKILL.md</code> : <code>/quality-check</code></span></li>
<li><a class="gs-sn" href="#etape-5-premier-agent">5</a><span><code class="p">agents/code-explainer.md</code> : agent en lecture seule</span></li>
<li><a class="gs-sn" href="#etape-6-configurer-les-permissions">6</a><span><code>settings.json</code> : allow / ask / deny</span></li>
</ol>
</div>
<div class="home">
<p class="home-k"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="m3 10 9-7 9 7v10a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"></path><path d="M9 22V12h6v10"></path></svg>Chez nous · le même squelette, à l'échelle du projet de modernisation</p>
<div class="stt">
<div><b>82</b><span>lignes de <code>CLAUDE.md</code></span></div>
<div><b>7</b><span>rules</span></div>
<div><b>12</b><span>skills</span></div>
<div><b>11</b><span>agents</span></div>
<div><b>1</b><span>hook</span></div>
</div>
<dl class="hm-dl">
<dt>CLAUDE.md</dt><dd>82 lignes, sous le seuil de 200 : stack, table des chemins, commandes, renvois vers les skills de conventions.</dd>
<dt>Rules</dt><dd><code>git.md</code> est la seule des 7 rules sans frontmatter, donc chargée à chaque session ; les 6 autres ont un <code>paths</code> (par exemple <code>legacy-readonly</code> sur <code class="p">php-legacy/**</code>).</dd>
<dt>Skills</dt><dd>12 skills dans <code class="p">.claude/skills/</code>. Les 8 commandes <code>/dev:*</code> et <code>/review:*</code> sont restées dans <code class="p">.claude/commands/</code>, le format historique toujours lu ; les revues s'appellent <code>/review:symfony-review</code> et <code>/review:frontend-review</code>, pas <code>/code-review</code>.</dd>
<dt>Agents</dt><dd>11 agents, chacun avec ses <code>tools</code> et son <code>model</code> : 7 en <code>sonnet</code>, 2 en <code>opus</code>, 2 en <code>haiku</code> (<code>health-check</code>, <code>legacy-functional-analyzer-auditor</code>).</dd>
<dt>Permissions</dt><dd>Même forme que l'étape 6 : <code class="w">git commit</code> et <code class="w">git push</code> en <code>ask</code> (avec 6 commandes Doctrine destructrices, comme <code class="w">doctrine:schema:drop</code>), <code>Read(.env*)</code> et <code class="w">Bash(rm -rf *)</code> en <code>deny</code> (avec <code>Edit(/php-legacy/**)</code> et <code>Edit(.env*)</code>), 43 règles <code>allow</code>, pas de <code>defaultMode</code>. Les variantes <code class="w">rm -fr</code> et <code class="w">rm -r -f</code> sont arrêtées par le hook <code>block-rm.sh</code>.</dd>
<dt>Commits</dt><dd>La rule <code>git</code> demande à Claude de ne pas lancer <code class="w">git commit</code> lui-même mais de proposer <code>/dev:commit</code> (Conventional Commits) ; seul <code>/mod-migrate-feature</code> commite chaque lot vérifié, sous confirmation.</dd>
</dl>
</div>
</div>
<h2 id="prochaines-etapes">Prochaines étapes<a class="header-anchor" href="#prochaines-etapes" aria-hidden="true">#</a></h2>
<div class="blk">
<div class="rfs gs-rf4">
<a class="rf rf-in" :href="withBase('/concepts/which-mechanism')"><b>L'essentiel : quelle brique pour quel besoin ?</b><span>Les hésitations que vous allez rencontrer, et nos choix.</span></a>
<a class="rf rf-in" :href="withBase('/guide/best-practices')"><b>Bonnes pratiques</b><span>Les règles d'or et la checklist complète.</span></a>
<a class="rf rf-in" :href="withBase('/guide/warns')"><b>Catalogue des pièges</b><span>Les erreurs fréquentes, classées par gravité.</span></a>
<a class="rf rf-in" :href="withBase('/concepts/settings#sandbox')"><b>Settings, sandbox</b><span>Durcir la configuration.</span></a>
</div>
</div>
<p class="src-note">Page vérifiée avec <b>Claude Code v2.1.295</b> contre la documentation officielle le 10 octobre 2026 ; une fonctionnalité plus récente peut manquer : voir le <a href="https://code.claude.com/docs/en/changelog">journal des modifications</a>.</p>
<nav class="pn" aria-label="Pages de la rubrique">
<a class="nx" :href="withBase('/guide/best-practices')"><span>Suivant →</span><b>Règles d&#x27;or</b></a>
</nav>
</main>
<aside class="otl" aria-label="Sur cette page">
<p class="otl-t">Sur cette page</p>
<nav class="otl-l">
<a class="cur" href="#apercu">Le parcours en un coup d'œil</a>
<a href="#prerequis">Prérequis</a>
<a href="#etape-1-initialiser-claude-md">Étape 1 · Initialiser CLAUDE.md</a>
<a href="#etape-2-creer-le-dossier-claude">Étape 2 · Créer le dossier .claude/</a>
<a href="#etape-3-premiere-rule">Étape 3 · Première rule</a>
<a href="#etape-4-premiere-skill">Étape 4 · Première skill</a>
<a href="#etape-5-premier-agent">Étape 5 · Premier agent</a>
<a href="#etape-6-configurer-les-permissions">Étape 6 · Configurer les permissions</a>
<a href="#etape-7-premiers-reglages">Étape 7 · Premiers réglages</a>
<a href="#structure-obtenue">Structure obtenue</a>
<a href="#prochaines-etapes">Prochaines étapes</a>
</nav>
</aside>
</div>
</div>
<FondaSpy />
</div>
