---
layout: page
title: "Commands (ancien format)"
description: "L'ancien format des skills invoquées par /nom : commande ou skill, injection dynamique, nos 8 commandes, migration vers les skills."
---

<script setup>
import { withBase } from 'vitepress'
</script>

<!-- Page générée depuis la planche validée (artifact « Planches menu Fonda-Code ») ; le texte reste ici, donc cherchable. -->
<div class="fcx">
<div class="fc th-light">
<div class="body doc cx3">
<main class="ct">
<div class="crow"><p class="crumb"><a :href="withBase('/introduction/')">Concepts</a><span aria-hidden="true">›</span><span>Ancien format</span><span aria-hidden="true">›</span><span>Commands</span></p><span class="pg"><a class="pg-a" :href="withBase('/concepts/plugins')" aria-label="Page précédente : Plugins">‹</a><b>12 / 12</b><span class="pg-a off" aria-hidden="true">›</span></span></div>
<header class="dh">
<span class="chip"><i aria-hidden="true"></i>Ancien format · 12 minutes · fusionné avec les skills</span>
<h1 id="top">Commands<a class="header-anchor" href="#top" aria-hidden="true">#</a></h1>
<p class="lead">Les actions que l'utilisateur lance en tapant <code>/nom</code>, chacune définie par <b>un seul fichier Markdown</b> dans <code>.claude/commands/</code>. Elles sont fusionnées avec les <a :href="withBase('/concepts/skills')">skills</a> et continuent de fonctionner. Cette page dit quand garder un command ou passer en skill, comment migrer, et les écarts relevés dans les commands du projet.</p>
<div class="retain">
<p class="retain-h">À retenir</p>
<ol>
<li><b>Le nom vient du chemin</b> : <code class="p">.claude/commands/dev/commit.md</code> s'invoque <code>/dev:commit</code>, et un champ <code>name:</code> est ignoré.</li>
<li><b>Une skill du même nom gagne, sans avertissement</b> : les nouveaux workflows se créent directement en skills.</li>
<li><b><code class="w">disable-model-invocation: true</code> pour les effets de bord</b> (commit), jamais pour les vérifications : Claude doit pouvoir lancer tests et lint.</li>
</ol>
</div>
</header>
<h2 id="en-bref">En bref<a class="header-anchor" href="#en-bref" aria-hidden="true">#</a></h2>
<div class="blk">
<div class="idc">
<div class="idc-i"><span class="idc-k">Quoi</span><p>Actions invocables par l'utilisateur via <code>/nom</code>.</p></div>
<div class="idc-i"><span class="idc-k">Où</span><p><code class="p">.claude/commands/</code> (projet) ou <code class="p">~/.claude/commands/</code> (personnel).</p></div>
<div class="idc-i"><span class="idc-k">Priorité</span><p>Un command et un skill avec le même nom : le skill gagne.</p></div>
<div class="idc-i"><span class="idc-k">Statut</span><p>Fusionné avec les <a :href="withBase('/concepts/skills')">skills</a> : les commands continuent de fonctionner, les skills sont recommandées pour les nouveaux workflows.</p></div>
<div class="idc-i"><span class="idc-k">Namespace</span><p>Sous-dossier → préfixe avec <code>:</code> (<code class="p">.claude/commands/dev/commit.md</code> → <code>/dev:commit</code>).</p></div>
<div class="idc-i"><span class="idc-k">Arguments</span><p>Via <code>$ARGUMENTS</code>, <code>$0</code>, <code>$1</code>, <code>$nom</code>, <code>${CLAUDE_SESSION_ID}</code>, <code>${CLAUDE_SKILL_DIR}</code>…</p></div>
<div class="idc-i cm-w2"><span class="idc-k">Ce que cette page apporte</span><p>Quand garder un command ou passer en skill, comment migrer, et les écarts relevés dans les commands du projet.</p></div>
</div>
</div>
<h2 id="l-essentiel-en-2-minutes">L'essentiel en 2 minutes<a class="header-anchor" href="#l-essentiel-en-2-minutes" aria-hidden="true">#</a></h2>
<div class="blk">
<p>Un command (ou slash command) est un <b>fichier Markdown unique</b> dans <code>.claude/commands/</code> qui définit une action invocable via <code>/nom</code>. Depuis la fusion avec les skills, il accepte <b>le même <a :href="withBase('/reference/glossary#frontmatter')">frontmatter</a></b> qu'une skill, sauf <code>name</code> et <code>paths</code> ; il ne peut pas avoir de fichiers de support. Les skills sont recommandées pour les nouveaux workflows.</p>
<ol class="stg">
<li><span class="stg-s">L'utilisateur tape</span><code class="stg-m">/dev:commit</code></li>
<li><span class="stg-s">Claude charge</span><span class="stg-a"><code class="p">.claude/commands/dev/commit.md</code></span></li>
<li><span class="stg-s">Il exécute les instructions</span><span class="stg-w">1. <code class="w">git diff --staged</code><br>2. Déterminer type/scope<br>3. Rédiger le message</span></li>
<li><span class="stg-s">Puis valide avec l'utilisateur</span><span class="stg-w">4. Valider avec l'utilisateur → commiter</span></li>
</ol>
<p>Un command minimal, avec son invocation :</p><pre>&lt;!-- .claude/commands/dev/php-test.md  →  /dev:php-test unit --&gt;
---
description: Lancer les tests backend via Docker Compose
argument-hint: "[unit|integration|functional|path]"
---
Lancer `docker compose exec -T app php bin/phpunit $ARGUMENTS 2&gt;&amp;1`</pre><div class="home">
<p class="home-k"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="m3 10 9-7 9 7v10a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"></path><path d="M9 22V12h6v10"></path></svg>Chez nous · convention de ce projet : <code>/dev/commit</code> → <code>/dev:commit</code></p>
<p>Le <code>CLAUDE.md</code> et les rules écrivent <code>/dev:commit</code>, <code>/dev:php-test</code>, <code>/review:symfony-review</code>… : un fichier <code class="p">.claude/commands/dev/commit.md</code> s'invoque avec <b><code>/dev:commit</code></b>. La notation <code>/dev/commit</code> est l'ancienne forme, qui ne correspond à aucune invocation. Cette page utilise la notation réelle.</p>
</div>
<p><b>Quatre faits changent la façon de concevoir un command :</b></p>
<ol class="fct">
<li><b>Le nom vient toujours du chemin.</b><span>Chaque sous-dossier devient un préfixe suivi de <code>:</code>, et un champ <code>name:</code> est ignoré.</span></li>
<li><b>Une skill du même nom gagne, sans avertissement.</b><span>Le command n'est plus exécuté.</span></li>
<li><b>Claude peut lancer un command comme une skill.</b><span>Sauf avec <code class="w">disable-model-invocation: true</code>, qui bloque aussi son exécution par une tâche planifiée (<code>/loop</code>, <code>/schedule</code>). Où le mettre et où l'éviter : <a href="#warn-007">WARN-007</a>.</span></li>
<li><b>Un seul fichier, pas de support.</b><span>Dès qu'il faut des <code>references/</code>, des scripts ou un nom libre, c'est une skill.</span></li>
</ol>
<p class="src-note">Tout le fonctionnement (équivalence avec les skills, scopes, namespaces, injection dynamique) : <a href="https://code.claude.com/docs/en/skills">documentation officielle, Skills</a> · tous les champs : <a href="https://code.claude.com/docs/en/skills#frontmatter-reference">Skills, frontmatter</a>.</p>
</div>
<h2 id="quand-utiliser-un-command-vs-un-skill">Quand utiliser un command vs un skill ?<a class="header-anchor" href="#quand-utiliser-un-command-vs-un-skill" aria-hidden="true">#</a></h2>
<div class="blk">
<div class="duel">
<div class="du" style="--fc:#475569"><div class="du-h"><span class="ico"><svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"></path><path d="M14 2v6h6"></path><path d="M8 13h8M8 17h6"></path></svg></span><div><b>Un command</b><small>ancien format, toujours valide</small></div></div><p><b>Un seul fichier</b> <code class="p">.claude/commands/&lt;dossier&gt;/&lt;nom&gt;.md</code>. Le nom vient du chemin (<code>/dev:commit</code>) ; mêmes champs qu'une skill, sauf <code>name</code> et <code>paths</code> ; pas de fichiers de support.</p></div>
<span class="du-or">ou</span>
<div class="du" style="--fc:#003CBE"><div class="du-h"><span class="ico"><svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3l1.9 5.1L19 10l-5.1 1.9L12 17l-1.9-5.1L5 10l5.1-1.9z"></path></svg></span><div><b>Une <a :href="withBase('/concepts/skills')">skill</a></b><small>format recommandé</small></div></div><p><b>Un dossier</b> <code class="p">.claude/skills/&lt;nom&gt;/SKILL.md</code>, avec ses <code>references/</code> et <code>scripts/</code>. Le nom vient du dossier ou du champ <code>name</code> ; activation possible par <code>paths</code>.</p></div>
</div>
<div class="ask"><span class="ask-k">Les questions à se poser, dans l'ordre</span><p>De quoi ce workflow a-t-il besoin ?</p></div>
<ol class="ans">
<li><span class="if">Besoin de fichiers de support (references, scripts) ?</span><span class="then">Oui : <b>skill</b> (seul format qui le supporte)</span></li>
<li><span class="if">Sinon : besoin d'un nom libre (champ <code>name</code>) ou d'un déclenchement par <code>paths</code> ?</span><span class="then">Oui : <b>skill</b></span></li>
<li><span class="if">Sinon : command existant et fonctionnel ?</span><span class="then">Oui : <b>garder le command</b> (pas de migration urgente)</span></li>
<li><span class="if">Sinon</span><span class="then">Créer une <b>skill</b> (format moderne)</span></li>
</ol>
<p class="src-note" style="border:0;padding:0">Format recommandé : <a :href="withBase('/concepts/skills')">Skills</a>.</p>
<h3 id="quand-migrer-vers-skill">Quand migrer vers skill<a class="header-anchor" href="#quand-migrer-vers-skill" aria-hidden="true">#</a></h3>
<div class="tips">
<p><b>Migrer un command vers un skill quand :</b></p>
<ul>
<li>Besoin de fichiers de référence</li>
<li>Besoin de scripts exécutables</li>
<li>Besoin de <code class="w">context: fork</code> (exécution isolée)</li>
<li>Besoin d'un nom indépendant du chemin (<code>name</code>) ou d'une activation liée à des fichiers (<code>paths</code>)</li>
<li>Création d'un nouveau workflow</li>
</ul>
</div>
<p><b>Migrer de <code>commands/</code> vers <code>skills/</code></b> : la migration est mécanique, mais le <b>nom d'invocation</b> change.</p>
<div class="cmp">
<div class="cmp-r cmp-hd"><span></span><span>Command (avant)</span><span>Skill (après)</span></div>
<div class="cmp-r"><span>Fichier</span><span><code class="p">.claude/commands/dev/commit.md</code></span><span><code class="p">.claude/skills/&lt;nom&gt;/SKILL.md</code></span></div>
<div class="cmp-r"><span>Frontmatter</span><span>Tel quel</span><span>Conservé, <b>sauf <code>name:</code> à retirer</b> : dans une skill ce champ est pris en compte, et <code class="w">name: commit</code> exposerait <code>/commit</code></span></div>
<div class="cmp-r"><span>Nom d'invocation</span><span><code>/dev:commit</code> (le chemin)</span><span>Le nom du dossier (ou du champ <code>name</code>) : <code>/dev:commit</code> deviendra <code>/dev-commit</code> (dossier <code class="p">skills/dev-commit/</code>)</span></div>
<div class="cmp-r"><span>Ensuite</span><span>–</span><span>Penser à mettre à jour <code>CLAUDE.md</code> et les rules qui le citent</span></div>
</div>
<p>Avant/après : <a href="#exemple-1-dev-commit">exemple 1</a>.</p>
</div>
<h2 id="bien-concevoir-ses-commands">Bien concevoir ses commands<a class="header-anchor" href="#bien-concevoir-ses-commands" aria-hidden="true">#</a></h2>
<div class="blk">
<h3 id="injection-dynamique">Injection dynamique <code>!`…`</code><a class="header-anchor" href="#injection-dynamique" aria-hidden="true">#</a></h3>
<p>Une ligne <code>!`commande`</code> dans le corps d'un command (ou d'une skill) est une <a :href="withBase('/reference/glossary#injection-dynamique')">injection dynamique</a> : Claude Code exécute la commande <b>avant</b> d'envoyer le texte au modèle et remplace la ligne par sa sortie. Claude reçoit donc le résultat, pas la commande.</p><pre>## Contexte
- Branche : !`git branch --show-current`
- Fichiers modifiés : !`git status --short`</pre><div class="tps">
<div class="tp"><b>Avec vos droits</b><p>La commande s'exécute avec vos droits, au moment de l'invocation.</p></div>
<div class="tp"><b>Désactivable par une politique</b><p>Le réglage <code>disableSkillShellExecution</code> (posé de préférence dans les <a :href="withBase('/reference/glossary#managed')">managed settings</a>, que l'utilisateur ne peut pas contourner) désactive cette exécution : chaque commande est alors remplacée par <code class="w">[shell command execution disabled by policy]</code>.</p></div>
</div>
</div>
<h2 id="la-configuration-reelle-du-projet">La configuration réelle du projet<a class="header-anchor" href="#la-configuration-reelle-du-projet" aria-hidden="true">#</a></h2>
<div class="blk">
<div class="home">
<p class="home-k"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="m3 10 9-7 9 7v10a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"></path><path d="M9 22V12h6v10"></path></svg>Chez nous · les commands du projet de modernisation</p>
<div class="stt">
<div><b>8</b><span>commands</span></div>
<div><b>6</b><span>dans <code>dev/</code></span></div>
<div><b>2</b><span>dans <code>review/</code></span></div>
<div><b>66–85</b><span>lignes par fichier</span></div>
<div><b>0</b><span>champ <code>name:</code></span></div>
</div>
<dl class="hm-dl">
<dt>Fichiers</dt><dd>Les 8 commands du projet sont dans <code class="p">.claude/commands/dev/</code> (6) et <code class="p">.claude/commands/review/</code> (2).</dd>
<dt>Gabarit</dt><dd>Les 8 fichiers font 66 à 85 lignes et suivent le même gabarit.</dd>
<dt>Champs</dt><dd>Seul <code>commit</code> utilise <code>allowed-tools</code> et l'injection <code>!`…`</code> ; les deux reviews sont en <code class="w">context: fork</code>.</dd>
<dt>Nom</dt><dd><b>Aucun</b> ne déclare <code>name:</code> (voir <a href="#warn-006">WARN-006</a>).</dd>
<dt>Invocation</dt><dd>Seuls <code>commit</code> et <code>install-stack</code> réservent l'invocation à l'utilisateur, les tests et les lints restant lançables par Claude (voir <a href="#warn-007">WARN-007</a>).</dd>
</dl>
<p><b>Par exemple :</b></p>
<div class="cmp">
<div class="cmp-r cmp-hd"><span>Fichier</span><span><code style="text-transform:none">dev/commit.md</code></span><span><code style="text-transform:none">dev/php-test.md</code></span></div>
<div class="cmp-r"><span>Invocation réelle</span><span><code>/dev:commit</code></span><span><code>/dev:php-test</code></span></div>
<div class="cmp-r"><span>Notation du <code>CLAUDE.md</code></span><span><code>/dev:commit</code></span><span><code>/dev:php-test</code></span></div>
<div class="cmp-r"><span><code>name:</code> (ignoré)</span><span>absent</span><span>absent</span></div>
<div class="cmp-r"><span><code>disable-model-invocation</code></span><span><code>true</code></span><span>absent</span></div>
</div>
</div>
</div>
<h2 id="pieges-a-connaitre">Pièges à connaître<a class="header-anchor" href="#pieges-a-connaitre" aria-hidden="true">#</a></h2>
<div class="blk">
<div class="pit">
<div class="pit-i"><b><code>name:</code> est ignoré dans un command</b><p>Le nom vient du chemin du fichier. Pour choisir librement le nom, passer en skill.</p></div>
<div class="pit-i"><b><code>/dossier/fichier</code> n'est pas la syntaxe d'invocation</b><p>C'est <code>/dossier:fichier</code>.</p></div>
<div class="pit-i"><b>Même nom qu'une skill = command ignoré</b><p>Sans avertissement. Même nom qu'une skill intégrée = la vôtre la remplace, mais pas ses alias (<code>/review</code> lance toujours la version intégrée).</p></div>
<div class="pit-i"><b><code>allowed-tools</code> pré-approuve, il ne restreint pas</b><p>Les autres outils restent disponibles selon vos permissions.</p></div>
<div class="pit-i"><b><code class="w">disable-model-invocation: true</code> sur une vérification</b><p>Tests, lint : voir <a href="#warn-007">WARN-007</a>.</p></div>
<div class="pit-i"><b>L'injection <code>!`…`</code> peut être coupée</b><p>Par <code>disableSkillShellExecution</code> (voir <a href="#injection-dynamique">Injection dynamique</a>) : un command qui en dépend doit fonctionner sans, ou le signaler.</p></div>
</div>
<p class="src-note">Détails et sources : <a href="https://code.claude.com/docs/en/skills">documentation officielle, Skills</a>.</p>
</div>
<h2 id="erreurs-frequentes-a-eviter">Erreurs fréquentes à éviter<a class="header-anchor" href="#erreurs-frequentes-a-eviter" aria-hidden="true">#</a></h2>
<div class="blk">
<p>Les pièges de toutes les briques, classés par gravité : <a :href="withBase('/guide/warns')">Catalogue des pièges</a>.</p>
<div class="wrn">
<h3 id="warn-001"><span class="wrn-id">WARN-001</span>Command et Skill avec le même nom<a class="header-anchor" href="#warn-001" aria-hidden="true">#</a></h3>
<p class="wrn-o">Origine : documentation officielle.</p>
<p>Avoir un command et un skill portant le même nom crée un conflit silencieux : le skill gagne toujours.</p>
<div class="wrn-ps">
<div class="wrn-p"><span class="wrn-k">Problème</span><pre># ❌ — Conflit de noms
.claude/commands/review.md
.claude/skills/review/SKILL.md
# → Le skill a priorité, le command est ignoré</pre><p>Le command est ignoré sans aucun avertissement.</p></div>
<div class="wrn-s"><span class="wrn-k">Solution</span><p>Choisir l'un ou l'autre, pas les deux. Si les deux existent, supprimer le command ou le renommer.</p></div>
</div>
</div>
<div class="wrn">
<h3 id="warn-002"><span class="wrn-id">WARN-002</span>Oubli des flags Docker (convention de ce projet)<a class="header-anchor" href="#warn-002" aria-hidden="true">#</a></h3>
<p class="wrn-o">Origine : règle du projet (CLAUDE.md : « Toutes les commandes backend via Docker Compose »).</p>
<p>Quand les commandes passent par <code class="w">docker compose exec</code>, l'absence de <code>-T</code> fait demander un TTY à Docker, ce qui bloque ou altère la sortie dans un contexte non interactif comme celui de Claude.</p>
<div class="wrn-ps">
<div class="wrn-p"><span class="wrn-k">Problème</span><pre># ❌ — Allocation d'un TTY
docker compose exec app php bin/phpunit</pre><p>Le TTY interactif bloque ou tronque la sortie.</p></div>
<div class="wrn-s"><span class="wrn-k">Solution</span><pre># ✅ — Pas de TTY, stderr visible, code de sortie conservé
docker compose exec -T app php bin/phpunit 2&gt;&amp;1</pre><p><code>-T</code> évite l'allocation d'un TTY ; <code>2&gt;&amp;1</code> renvoie stderr dans la sortie pour que Claude voie les erreurs.</p></div>
</div>
<p class="wrn-hm"><span class="hm-t">Chez nous</span>Le <code>CLAUDE.md</code> du projet impose la forme <code class="w">cd &lt;BACKEND_TARGET&gt; &amp;&amp; docker compose exec -T app &lt;commande&gt; 2&gt;&amp;1</code>, <b>sans <code class="w">| cat</code></b> : un tube renvoie le code de sortie de sa dernière commande, ici <code>cat</code> (0), ce qui <b>masquerait l'échec</b> de la commande Docker. Les commands <code>php-test</code>, <code>php-lint</code>, <code>front-test</code> et <code>front-lint</code> répètent la consigne (« Ne pas ajouter <code class="w">| cat</code> »).</p>
</div>
<div class="wrn">
<h3 id="warn-003"><span class="wrn-id">WARN-003</span>Command sans description<a class="header-anchor" href="#warn-003" aria-hidden="true">#</a></h3>
<p class="wrn-o">Origine : documentation officielle (la description sert au menu <code>/</code> et au choix par Claude).</p>
<p>Un command sans description n'apparaît pas correctement dans l'autocomplétion et Claude ne sait pas quand l'utiliser.</p>
<div class="wrn-ps">
<div class="wrn-p"><span class="wrn-k">Problème</span><pre># ❌ — L'autocomplétion ne montre rien d'utile
---
argument-hint: "[suite]"
---</pre><p>L'utilisateur ne sait pas ce que fait ce command sans ouvrir le fichier.</p></div>
<div class="wrn-s"><span class="wrn-k">Solution</span><pre># ✅ — Description claire
---
description: Lancer les tests backend via Docker Compose
argument-hint: "[unit|integration|functional]"
---</pre><p>La description guide l'autocomplétion et la délégation automatique.</p></div>
</div>
</div>
<div class="wrn">
<h3 id="warn-004"><span class="wrn-id">WARN-004</span>Logique trop complexe<a class="header-anchor" href="#warn-004" aria-hidden="true">#</a></h3>
<p class="wrn-o">Origine : bonne pratique générale.</p>
<p>Un command avec du branching, des conditions et des centaines de lignes devient ingérable et difficile à maintenir.</p>
<div class="wrn-ps">
<div class="wrn-p"><span class="wrn-k">Problème</span><pre>&lt;!-- ❌ .claude/commands/deploy.md — toutes les branches dans un seul fichier --&gt;
---
description: Déploie l'application
argument-hint: "[staging|prod|rollback]"
---
Si $0 = staging : construire l'image, la pousser sur le registre de test, redémarrer...
Sinon si $0 = prod : vérifier que la branche est main, sauvegarder la base,
  lancer les migrations ; si elles échouent, restaurer la sauvegarde, sauf si...
Sinon si $0 = rollback : retrouver l'image précédente, ...
(+ 180 lignes de cas particuliers)</pre><p>La complexité croissante rend le command fragile et difficile à déboguer.</p></div>
<div class="wrn-s"><span class="wrn-k">Solution</span><pre># ✅ — Une skill : étapes communes dans SKILL.md, détail par cas chargé à la demande
.claude/skills/deploy/
├── SKILL.md            # étapes communes + « lire references/$0.md »
├── references/
│   ├── staging.md
│   ├── prod.md         # sauvegarde, migrations, restauration
│   └── rollback.md
└── scripts/
    └── check-branch.sh</pre><p>Un command = un fichier unique. Si la logique déborde, c'est un skill.</p></div>
</div>
</div>
<div class="wrn">
<h3 id="warn-005"><span class="wrn-id">WARN-005</span>Dépendances cachées<a class="header-anchor" href="#warn-005" aria-hidden="true">#</a></h3>
<p class="wrn-o">Origine : bonne pratique générale.</p>
<p>Un command qui requiert des outils externes sans le documenter échoue silencieusement selon l'environnement.</p>
<div class="wrn-ps">
<div class="wrn-p"><span class="wrn-k">Problème</span><pre># ❌ — Nécessite gh CLI + Docker mais ne le dit pas
---
description: Déployer
---</pre><p>L'utilisateur découvre les dépendances manquantes à l'exécution.</p></div>
<div class="wrn-s"><span class="wrn-k">Solution</span><pre>&lt;!-- ✅ — Prérequis déclarés ET vérifiés dans le corps --&gt;
---
description: Déploie l'application via Docker
compatibility: Nécessite gh CLI et Docker
---
## Prérequis
- gh : !`command -v gh || echo ABSENT`
- Docker : !`docker compose version 2&gt;&amp;1 | head -1`
Si un outil est ABSENT ou en erreur : STOP, expliquer comment l'installer.</pre><p>La <code>description</code> sert au choix de la commande : on y dit ce qu'elle fait, pas ses dépendances. <code>compatibility</code> documente les prérequis, et le corps les <b>vérifie</b> avant d'agir.</p></div>
</div>
</div>
<div class="wrn">
<h3 id="warn-006"><span class="wrn-id">WARN-006</span><code>name:</code> dans un command<a class="header-anchor" href="#warn-006" aria-hidden="true">#</a></h3>
<p class="wrn-o">Origine : vécu sur ce projet (les 8 commands ont déclaré <code>name:</code> ; forme corrigée : sans <code>name:</code>).</p>
<p>Le champ laisse croire que le nom de la commande est choisi dans le frontmatter. Il ne l'est pas : seul le chemin compte.</p>
<div class="wrn-ps">
<div class="wrn-p"><span class="wrn-k">Problème</span><pre># ❌ — .claude/commands/dev/commit.md
---
name: commit          # ignoré : la commande s'appelle /dev:commit, pas /commit
description: Commit les changements en suivant Conventional Commits
---</pre></div>
<div class="wrn-s"><span class="wrn-k">Solution</span><pre># ✅ — Pas de name dans un command
---
description: Commit les changements en suivant Conventional Commits
---</pre><p>Pour un nom indépendant du chemin, migrer en skill (<code class="p">.claude/skills/dev-commit/SKILL.md</code> → <code>/dev-commit</code>, voir l'<a href="#exemple-1-dev-commit">exemple 1</a>).</p></div>
</div>
</div>
<div class="wrn">
<h3 id="warn-007"><span class="wrn-id">WARN-007</span>Vérifications réservées à l'utilisateur<a class="header-anchor" href="#warn-007" aria-hidden="true">#</a></h3>
<p class="wrn-o">Origine : vécu sur ce projet (<code>php-test</code>, <code>php-lint</code>, <code>front-test</code>, <code>front-lint</code> ont été en <code class="w">disable-model-invocation: true</code> ; forme corrigée : sans ce champ).</p>
<p>Une commande de tests ou de lint en invocation manuelle uniquement prive Claude du moyen de vérifier son propre travail, et ne peut pas être lancée par une tâche planifiée (<code>/loop</code>, <code>/schedule</code>). Anthropic recommande au contraire de donner à Claude une vérification qu'il peut lancer lui-même (« Give Claude a check it can run: tests, a build… », <a href="https://code.claude.com/docs/en/best-practices#give-claude-a-way-to-verify-its-work">Best practices</a>).</p>
<div class="wrn-ps">
<div class="wrn-p"><span class="wrn-k">Problème</span><pre># ❌ — .claude/commands/dev/php-test.md
---
description: Lancer les tests backend via Docker Compose
disable-model-invocation: true   # Claude ne peut pas lancer les tests ; /loop non plus
---</pre></div>
<div class="wrn-s"><span class="wrn-k">Solution</span><pre># ✅ — Vérification sans effet de bord : Claude peut la lancer
---
description: Lancer les tests backend via Docker Compose
argument-hint: "[unit|integration|functional|path]"
---</pre><p>Sans <code>disable-model-invocation</code>, Claude peut lancer les tests et itérer jusqu'au vert. Garder <code class="w">disable-model-invocation: true</code> pour les commandes à effet de bord (<code>commit</code>, <code>install-stack</code>).</p></div>
</div>
</div>
<div class="wrn">
<h3 id="warn-008"><span class="wrn-id">WARN-008</span>Documenter une invocation qui n'existe pas<a class="header-anchor" href="#warn-008" aria-hidden="true">#</a></h3>
<p class="wrn-o">Origine : vécu sur ce projet (CLAUDE.md, rule <code>git</code> et <code>commit.md</code> ont écrit <code>/dev/commit</code> ; forme corrigée : <code>/dev:commit</code>).</p>
<p>La consigne « TOUJOURS utiliser <code>/dev/commit</code> » renvoie à un nom que Claude Code n'expose pas : dans le menu <code>/</code> comme pour Claude, la commande s'appelle <code>/dev:commit</code>.</p>
<div class="wrn-ps">
<div class="wrn-p"><span class="wrn-k">Problème</span><pre>&lt;!-- ❌ CLAUDE.md / .claude/rules/git.md --&gt;
Pour tout commit : TOUJOURS utiliser la commande `/dev/commit`.</pre></div>
<div class="wrn-s"><span class="wrn-k">Solution</span><pre>&lt;!-- ✅ La notation réelle : dossier, deux-points, fichier --&gt;
Pour tout commit : TOUJOURS utiliser la commande `/dev:commit`.</pre><p>Après tout déplacement ou migration d'un command, chercher son ancien nom dans CLAUDE.md, les rules et les autres commands.</p></div>
</div>
</div>
</div>
<h2 id="exemples-prets-a-l-emploi">Exemples prêts à l'emploi<a class="header-anchor" href="#exemples-prets-a-l-emploi" aria-hidden="true">#</a></h2>
<div class="blk">
<p><span class="hm-t">Chez nous</span>Les exemples 2 et 3 reprennent (abrégés) les fichiers du projet, sans champ <code>name</code> : il serait <b>ignoré</b> pour un command (le nom vient du chemin). L'exemple 1 est une version améliorée de <code>/dev:commit</code>.</p>
<div class="exm" id="exemple-1-dev-commit">
<div class="exm-h"><span class="exm-n">1</span><div><b><code>/dev:commit</code></b><small>contexte injecté, commandes git pré-approuvées</small></div></div><pre>---
description: Crée un commit Conventional Commits à partir des changements en cours
disable-model-invocation: true
argument-hint: "[message]"
allowed-tools: Bash(git add *), Bash(git status *), Bash(git commit *)
---
<span></span>
## Contexte
- Statut : !`git status`
- Diff (indexé et non indexé) : !`git diff HEAD`
- Branche : !`git branch --show-current`
- Derniers commits : !`git log --oneline -10`
<span></span>
## Tâche
1. Déterminer le type (feat, fix, refactor, docs, test, chore...) et le scope
2. Rédiger `type(scope): description` (le pourquoi, pas le quoi), en tenant compte de $ARGUMENTS
3. Proposer le message et ATTENDRE la validation avant `git commit`
4. Ajouter la ligne d'attribution fournie par Claude Code (ne pas coder le nom du modèle en dur)
<span></span>
⚠️ Si un hook pre-commit échoue → corriger → NOUVEAU commit (PAS amend)</pre><div class="tp"><b>Modèle de référence : <code>commit-commands</code></b><p>Cette version suit la commande <code>commit</code> du plugin <a href="https://github.com/anthropics/claude-code/blob/main/plugins/commit-commands/commands/commit.md"><code>commit-commands</code></a> d'Anthropic : le contexte (<code class="w">git status</code>, <code class="w">git diff HEAD</code>, branche, derniers commits) est <b>injecté</b> avant l'envoi au modèle, ce qui évite à Claude des allers-retours, et <code>allowed-tools</code> pré-approuve les seules commandes git nécessaires. Un nom de modèle codé en dur (<code class="w">Claude Opus 5.5</code>) devient faux au prochain changement de modèle.</p></div>
<p><b>La même commande migrée en skill.</b> Le fichier est déplacé (<code class="w">git mv .claude/commands/dev/commit.md .claude/skills/dev-commit/SKILL.md</code>) et s'invoque désormais <code>/dev-commit</code> ; le frontmatter ci-dessus reste valable tel quel. La skill peut en plus porter des fichiers annexes, chargés à la demande :</p><pre>.claude/skills/dev-commit/
├── SKILL.md
└── types.md        # feat, fix, refactor, test, docs, chore, style, perf + exemples</pre><div class="mtx mtx-2">
<div class="mtx-r mtx-hd"><span>Changement</span><span>Raison</span></div>
<div class="mtx-r"><span>Pas de champ <code>name</code></span><span>Le dossier <code>dev-commit</code> donne déjà le nom ; <code class="w">name: commit</code> exposerait <code>/commit</code> (désormais pris en compte dans une skill)</span></div>
<div class="mtx-r"><span>Liste des types → <code>types.md</code></span><span><code>SKILL.md</code> plus court, détail chargé à la demande (« Choisir type et scope selon <code>[types.md](types.md)</code> »)</span></div>
<div class="mtx-r"><span>Exemples internes mis à jour</span><span><code>/dev:commit</code> → <code>/dev-commit</code> dans le corps du fichier</span></div>
</div>
</div>
<div class="exm" id="exemple-2-dev-php-test">
<div class="exm-h"><span class="exm-n">2</span><div><b><code>/dev:php-test</code></b><small><span class="hm-t">Chez nous</span>abrégé du fichier du projet</small></div></div><pre>---
description: Lance les tests backend PHPUnit via Docker Compose. Utiliser apres toute modification du code backend pour verifier que les tests passent.
argument-hint: "[unit|integration|functional|path]"
---
<span></span>
# Tests PHP
<span></span>
Commande : `cd &lt;BACKEND_TARGET&gt; &amp;&amp; docker compose exec -T app php bin/phpunit 2&gt;&amp;1`
<span></span>
## Arguments
- (vide) : tous les tests
- `unit` : `--testsuite=unit`
- `integration` : `--testsuite=integration`
- `functional` : `--testsuite=functional`
- chemin : fichier de test spécifique</pre><p class="wrn-hm"><span class="hm-t">Chez nous</span>Convention de ce projet : la commande suit la forme du CLAUDE.md, sans <code class="w">| cat</code> qui masquerait le code de sortie de PHPUnit (voir <a href="#warn-002">WARN-002</a>), et ne déclare pas <code>disable-model-invocation</code> : Claude peut lancer les tests lui-même (voir <a href="#warn-007">WARN-007</a>). Le réglage est réservé à <code>commit</code> et <code>install-stack</code>.</p>
</div>
<div class="exm" id="exemple-3-review-symfony-review">
<div class="exm-h"><span class="exm-n">3</span><div><b><code>/review:symfony-review</code></b><small><span class="hm-t">Chez nous</span>abrégé du fichier du projet</small></div></div><pre>---
description: Review du code backend Symfony contre les conventions sym-*. Utiliser quand l'utilisateur demande une review backend ou avant de proposer un commit backend important.
argument-hint: "[path]"
context: fork
agent: general-purpose
background: false
---
<span></span>
# Code Review Symfony
<span></span>
## Process
1. **Conventions** : charger les skills `sym-api-conventions` et `sym-testing-conventions` (elles font foi)
2. **Scope** : `$ARGUMENTS`, sinon `git diff HEAD`
3. **En plus** : sécurité (requêtes préparées, validation via DTOs, autorisations JWT), pas de logique métier dans les controllers, pas de code mort
<span></span>
## Sévérités
- CRITIQUE, ÉLEVÉ, MOYEN, BAS (en citant la convention ou le point de sécurité enfreint)
<span></span>
## Verdict
APPROUVÉ | CORRECTIONS REQUISES | REFONTE REQUISE</pre><div class="tp"><b>Pourquoi <code class="w">context: fork</code> pour une review</b><p>Un reviewer dans un contexte neuf ne voit que le code et les critères, pas le raisonnement qui a produit le changement : il juge le résultat sur pièces. Voir <a href="https://code.claude.com/docs/en/best-practices#add-an-adversarial-review-step">Add an adversarial review step</a>.</p></div>
</div>
<div class="exm" id="exemple-4-injection-dynamique">
<div class="exm-h"><span class="exm-n">4</span><div><b>Injection dynamique</b><small>mêmes champs et même injection qu'une skill</small></div></div>
<p>Un command accepte les mêmes champs qu'une skill (<code class="w">context: fork</code>, <code>agent</code>, <code>allowed-tools</code>) et la même injection <code>!`…`</code> : voir l'<a :href="withBase('/concepts/skills#exemple-3-skill-avec-injection-dynamique')">exemple 3 de la page Skills</a>, qui résume une PR à partir de <code class="w">gh pr diff</code>. Sans <code class="w">allowed-tools: Bash(gh *)</code>, les appels <code>gh</code> que Claude lance ensuite déclenchent une demande de permission.</p>
</div>
</div>
<h2 id="avant-de-mettre-en-service">Avant de mettre en service<a class="header-anchor" href="#avant-de-mettre-en-service" aria-hidden="true">#</a></h2>
<div class="blk">
<div class="chk">
<div class="chk-g"><p class="chk-h">Contenu</p><ul>
<li>Un fichier = une action (extraire la logique complexe en skill)</li>
<li><code>description</code> claire et <code>argument-hint</code> si arguments</li>
<li>Prérequis déclarés (<code>compatibility</code>) et <b>vérifiés dans le corps</b>, pas dans la description</li>
<li>Contexte utile injecté (<code class="w">!`git status`</code>…) et commandes nécessaires dans <code>allowed-tools</code></li>
<li>Pas de champ <code>name:</code> (ignoré dans un command)</li></ul></div>
<div class="chk-g"><p class="chk-h">Invocation</p><ul>
<li><code class="w">disable-model-invocation: true</code> pour les commandes à effet de bord (commit, deploy), pas pour les vérifications (tests, lint)</li>
<li>Reviews en <code class="w">context: fork</code></li>
<li>Pas de conflit de nom avec un skill existant (ni avec une skill intégrée, sauf remplacement voulu)</li>
<li>Invocation documentée avec la notation réelle (<code>/dossier:command</code>) dans CLAUDE.md, les rules et les autres commands</li></ul></div>
<div class="chk-g"><p class="chk-h">Organisation</p><ul>
<li>Sous-dossiers sémantiques (<code>dev/</code>, <code>review/</code>, <code>deploy/</code>) → namespaces <code>dev:</code>, <code>review:</code>…</li>
<li>Commands personnels dans <code class="p">~/.claude/commands/</code> si multi-projets</li>
<li>Nommage : <code>{action}.md</code> (kebab-case)</li>
<li>Nouveaux workflows créés directement en skills (<a href="#quand-migrer-vers-skill">quand migrer</a>)</li></ul></div>
<div class="chk-g"><p class="chk-h">Docker (convention de ce projet)</p><ul>
<li>Flag <code>-T</code> pour éviter l'allocation d'un TTY</li>
<li><code>2&gt;&amp;1</code> pour que les erreurs apparaissent dans la sortie</li>
<li>Pas de <code class="w">| cat</code> : le code de sortie de <code>cat</code> (0) masquerait l'échec</li>
<li><span class="hm-t">Chez nous</span>Commande lancée via <code class="w">cd &lt;BACKEND_TARGET&gt; &amp;&amp; docker compose exec -T app &lt;binaire&gt; 2&gt;&amp;1</code> (ex. <code class="w">php bin/phpunit</code>)</li></ul></div>
</div>
</div>
<h2 id="pour-aller-plus-loin">Pour aller plus loin<a class="header-anchor" href="#pour-aller-plus-loin" aria-hidden="true">#</a></h2>
<div class="blk">
<div class="rfs">
<a class="rf rf-in" :href="withBase('/concepts/skills')"><b>Skills</b><span>Le format recommandé pour les nouveaux workflows.</span></a>
<a class="rf" href="https://github.com/anthropics/claude-code/tree/main/plugins/commit-commands"><b>Plugin <code>commit-commands</code> (Anthropic)</b><span>Commandes de référence avec injection de contexte.</span></a>
<a class="rf" href="https://code.claude.com/docs/en/skills"><b>Documentation officielle, Skills</b><span>La section Commands : équivalence, scopes, namespaces, champs.</span></a>
</div>
<p class="src-note">Documentation officielle : <a href="https://code.claude.com/docs/en/interactive-mode">Interactive Mode</a> · <a href="https://code.claude.com/docs/en/best-practices">Best practices</a>. Page vérifiée avec <b>Claude Code v2.1.295</b> contre la documentation officielle le 10 octobre 2026 ; une fonctionnalité plus récente peut manquer : voir le <a href="https://code.claude.com/docs/en/changelog">journal des modifications</a>.</p>
</div>
<nav class="pn" aria-label="Pages Concepts">
<a :href="withBase('/concepts/plugins')"><span>← Précédent</span><b>Plugins</b></a>
</nav>
</main>
<aside class="otl" aria-label="Sur cette page">
<p class="otl-t">Sur cette page</p>
<nav class="otl-l">
<a class="cur" href="#en-bref">En bref</a>
<a href="#l-essentiel-en-2-minutes">L'essentiel en 2 minutes</a>
<a href="#quand-utiliser-un-command-vs-un-skill">Quand utiliser un command vs un skill ?</a>
<a href="#bien-concevoir-ses-commands">Bien concevoir ses commands</a>
<a href="#la-configuration-reelle-du-projet">La configuration réelle du projet</a>
<a href="#pieges-a-connaitre">Pièges à connaître</a>
<a href="#erreurs-frequentes-a-eviter">Erreurs fréquentes à éviter</a>
<a href="#exemples-prets-a-l-emploi">Exemples prêts à l'emploi</a>
<a href="#avant-de-mettre-en-service">Avant de mettre en service</a>
<a href="#pour-aller-plus-loin">Pour aller plus loin</a>
</nav>
</aside>
</div>
</div>
<FondaSpy />
</div>
