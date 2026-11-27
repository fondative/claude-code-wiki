---
layout: page
title: "L'essentiel : quelle brique ?"
description: "Les huit hésitations les plus courantes quand on configure Claude Code, et la question qui tranche chacune : consigne ou blocage, CLAUDE.md, rule ou skill, hook, MCP, workflow, mode de permission, /rewind ou git."
---

<script setup>
import { withBase } from 'vitepress'
</script>

<!-- Page générée depuis la planche validée (artifact « Planches menu Fonda-Code ») ; le texte reste ici, donc cherchable. -->
<div class="fcx">
<div class="fc th-light">
<div class="body doc cx3">
<main class="ct">
<div class="crow"><p class="crumb"><a :href="withBase('/introduction/')">Concepts</a><span aria-hidden="true">›</span><span>Démarrer</span><span aria-hidden="true">›</span><span>L&#x27;essentiel : quelle brique ?</span></p><span class="pg"><a class="pg-a" :href="withBase('/introduction/architecture')" aria-label="Page précédente : Architecture .claude/">‹</a><b>3 / 12</b><a class="pg-a" :href="withBase('/concepts/claude-md')" aria-label="Page suivante : CLAUDE.md">›</a></span></div>
<header class="dh">
<span class="chip"><i aria-hidden="true"></i>Démarrer · 10 minutes · aide à la décision</span>
<h1 id="top">L'essentiel : quelle brique pour quel besoin ?<a class="header-anchor" href="#top" aria-hidden="true">#</a></h1>
<p class="lead">Les <b>huit hésitations les plus courantes</b> quand on configure Claude Code. Pour chacune : ce que font les deux options, <b>la question à se poser</b>, la réponse, et le choix fait dans notre projet de modernisation. Le détail de chaque brique est dans sa page.</p>
<div class="retain">
<p class="retain-h">À retenir</p>
<ol>
<li><b>Si un seul oubli est grave, bloquez</b> : une consigne se discute, un <code>deny</code> ou un hook s'applique toujours.</li>
<li><b>Rangez l'information là où elle sert</b> : à chaque session, sur certains fichiers, ou de temps en temps.</li>
<li><b>Le vrai filet de sécurité, c'est git</b> : <code>/rewind</code> n'annule que les éditions de Claude dans la session.</li>
</ol>
</div>
</header>
<h2 id="apercu">Les huit hésitations en un coup d'œil<a class="header-anchor" href="#apercu" aria-hidden="true">#</a></h2>
<div class="blk">
<p>Chaque carte renvoie à sa section : l'hésitation, puis la question qui la tranche.</p>
<div class="dlm">
<a class="dl" href="#consigne-ou-blocage" style="--fc:#C81E5B"><span class="dl-n">1</span><b>Consigne ou blocage ?</b><span>Un seul écart est-il grave ?</span></a>
<a class="dl" href="#claude-md-rule-ou-skill" style="--fc:#003CBE"><span class="dl-n">2</span><b>CLAUDE.md, rule ou skill ?</b><span>Quand l'information est-elle utile ?</span></a>
<a class="dl" href="#skill-ou-agent" style="--fc:#00287F"><span class="dl-n">3</span><b>Skill ou agent ?</b><span>La tâche lit-elle ou produit-elle beaucoup ?</span></a>
<a class="dl" href="#hook-ou-skill" style="--fc:#C81E5B"><span class="dl-n">4</span><b>Hook ou skill ?</b><span>Toujours la même commande, ou faut-il réfléchir ?</span></a>
<a class="dl" href="#mcp-ou-ligne-de-commande" style="--fc:#00287F"><span class="dl-n">5</span><b>MCP ou ligne de commande ?</b><span>Un outil en ligne de commande existe-t-il ?</span></a>
<a class="dl" href="#agent-ou-workflow" style="--fc:#00287F"><span class="dl-n">6</span><b>Agent ou workflow ?</b><span>Combien d'agents, et un humain doit-il trancher ?</span></a>
<a class="dl" href="#quel-mode-de-permission-a-quelle-etape" style="--fc:#C81E5B"><span class="dl-n">7</span><b>Quel mode de permission ?</b><span>À cette étape, Claude doit-il écrire, et où ?</span></a>
<a class="dl" href="#annuler-une-erreur-rewind-ou-git" style="--fc:#475569"><span class="dl-n">8</span><b><code>/rewind</code> ou git ?</b><span>Qui a fait la modification ?</span></a>
</div>
</div>
<h2 id="consigne-ou-blocage">1 · Consigne ou blocage ?<a class="header-anchor" href="#consigne-ou-blocage" aria-hidden="true">#</a></h2>
<div class="blk">
<div class="duel">
<div class="du" style="--fc:#003CBE"><div class="du-h"><span class="ico"><svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"></path></svg></span><div><b>Une consigne</b><small>CLAUDE.md, <a :href="withBase('/reference/glossary#rule')">rule</a>, <a :href="withBase('/reference/glossary#skill')">skill</a></small></div></div><p><b>Demande</b> à Claude de faire ou d'éviter quelque chose. Il obéit presque toujours, mais rien ne l'y oblige.</p></div>
<span class="du-or">ou</span>
<div class="du" style="--fc:#C81E5B"><div class="du-h"><span class="ico"><svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="11" width="18" height="11" rx="2"></rect><path d="M7 11V7a5 5 0 0 1 10 0v4"></path></svg></span><div><b>Un blocage</b><small><a :href="withBase('/reference/glossary#regles-de-permission')">règle <code>deny</code></a>, <a :href="withBase('/reference/glossary#hook')">hook</a></small></div></div><p>Appliqué par <b>Claude Code lui-même</b> : l'action est refusée avant d'avoir lieu, quoi que Claude décide.</p></div>
</div>
<div class="ask"><span class="ask-k">La question à se poser</span><p>Si Claude ne respecte pas la règle une seule fois, est-ce grave ?</p></div>
<ol class="ans">
<li><span class="if">Non</span><span class="then">une <b>consigne</b> suffit</span></li>
<li><span class="if">Oui, et c'est toujours le même dossier ou la même commande</span><span class="then">règle <b><code>deny</code></b> dans <code>settings.json</code></span></li>
<li><span class="if">Oui, et la décision dépend du contenu (une commande qui contient un mot de passe…)</span><span class="then"><b>hook <code>PreToolUse</code></b></span></li>
</ol>
<div class="home">
<p class="home-k"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="m3 10 9-7 9 7v10a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"></path><path d="M9 22V12h6v10"></path></svg>Chez nous</p>
<p>Le dossier <code>php-legacy/</code> ne doit <b>jamais</b> être modifié. Le projet utilise donc les deux :</p>
<ul>
<li>la rule <code>legacy-readonly</code> <b>explique</b> à Claude pourquoi ce code est en lecture seule (consigne) ;</li>
<li>la règle <code class="w">deny Edit(/php-legacy/**)</code> de <code>settings.json</code> l'<b>empêche</b> réellement de le modifier (blocage).</li>
</ul>
<p>Une rule seule ne suffirait pas : voir <a :href="withBase('/concepts/rules#warn-002')">Rules, WARN-002</a>.</p>
</div>
</div>
<h2 id="claude-md-rule-ou-skill">2 · CLAUDE.md, rule ou skill ?<a class="header-anchor" href="#claude-md-rule-ou-skill" aria-hidden="true">#</a></h2>
<div class="blk">
<p>Les trois contiennent des instructions ; ce qui change, c'est <b>quand</b> Claude les lit.</p>
<div class="duel duel-3">
<div class="du" style="--fc:#003CBE"><div class="du-h"><span class="ico"><svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"></path><path d="M14 2v6h6"></path><path d="M8 13h8M8 17h6"></path></svg></span><div><b>CLAUDE.md</b><small>chargé à chaque session</small></div></div><p>Ce qui sert <b>à chaque session</b>, en moins de 200 lignes.</p></div>
<div class="du" style="--fc:#003CBE"><div class="du-h"><span class="ico"><svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="m3 7 2 2 4-4"></path><path d="m3 17 2 2 4-4"></path><path d="M13 6h8M13 12h8M13 18h8"></path></svg></span><div><b>Rule</b><small>avec <code>paths</code></small></div></div><p>Ce qui ne sert que quand Claude touche <b>certains fichiers</b>.</p></div>
<div class="du" style="--fc:#003CBE"><div class="du-h"><span class="ico"><svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3l1.9 5.1L19 10l-5.1 1.9L12 17l-1.9-5.1L5 10l5.1-1.9z"></path></svg></span><div><b>Skill</b><small>lue à la demande</small></div></div><p>Ce qui sert <b>de temps en temps</b>, ou une procédure à suivre.</p></div>
</div>
<div class="ask"><span class="ask-k">La question à se poser</span><p>Quand cette information est-elle utile ?</p></div>
<ol class="ans">
<li><span class="if">À chaque session</span><span class="then"><b>CLAUDE.md</b></span></li>
<li><span class="if">Seulement quand Claude touche certains fichiers</span><span class="then"><b>rule</b> avec <code>paths</code></span></li>
<li><span class="if">De temps en temps, ou c'est une procédure</span><span class="then"><b>skill</b></span></li>
</ol>
<div class="home">
<p class="home-k"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="m3 10 9-7 9 7v10a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"></path><path d="M9 22V12h6v10"></path></svg>Chez nous</p>
<ul>
<li>Les <b>chemins du projet</b> sont dans CLAUDE.md : tous les agents en ont besoin.</li>
<li>Le rappel <b>« TDD obligatoire (tests avant le code) »</b> est dans la rule <code>symfony-api</code> : il ne sert que quand Claude travaille dans <code>api-rest-symfony-target/</code>.</li>
<li>Les <b>15 fichiers de conventions Symfony</b> sont dans la skill <code>sym-api-conventions</code> : ils ne sont lus que quand on écrit du code backend.</li>
</ul>
</div>
</div>
<h2 id="skill-ou-agent">3 · Skill ou agent ?<a class="header-anchor" href="#skill-ou-agent" aria-hidden="true">#</a></h2>
<div class="blk">
<div class="duel">
<div class="du" style="--fc:#003CBE"><div class="du-h"><span class="ico"><svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3l1.9 5.1L19 10l-5.1 1.9L12 17l-1.9-5.1L5 10l5.1-1.9z"></path></svg></span><div><b>Une skill</b><small>dans la conversation</small></div></div><p>Ajoute des instructions <b>dans la conversation en cours</b>.</p></div>
<span class="du-or">ou</span>
<div class="du" style="--fc:#00287F"><div class="du-h"><span class="ico"><svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="8" width="18" height="12" rx="2"></rect><path d="M12 8V4"></path><circle cx="12" cy="3" r="1"></circle><path d="M9 13v2M15 13v2"></path></svg></span><div><b>Un <a :href="withBase('/reference/glossary#agent')">agent</a></b><small>dans son propre contexte</small></div></div><p>Travaille <b>à part</b>, dans son propre contexte, et ne renvoie qu'un résumé.</p></div>
</div>
<div class="ask"><span class="ask-k">La question à se poser</span><p>La tâche va-t-elle lire beaucoup de fichiers ou produire beaucoup de résultats ?</p></div>
<ol class="ans">
<li><span class="if">Oui</span><span class="then"><b>agent</b> : la conversation principale reste lisible</span></li>
<li><span class="if">Non</span><span class="then"><b>skill</b></span></li>
</ol>
<div class="home">
<p class="home-k"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="m3 10 9-7 9 7v10a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"></path><path d="M9 22V12h6v10"></path></svg>Chez nous</p>
<p>Les deux se combinent. Les conventions sont des <b>skills</b>, <b>préchargées</b> dans les <b>agents</b> qui en ont besoin (champ <code>skills:</code> de l'agent). Par exemple, l'agent <code>backend-tasks-executor</code> démarre avec <code>sym-api-conventions</code> et <code>sym-testing-conventions</code> déjà chargées.</p>
</div>
</div>
<h2 id="hook-ou-skill">4 · Hook ou skill ?<a class="header-anchor" href="#hook-ou-skill" aria-hidden="true">#</a></h2>
<div class="blk">
<div class="duel">
<div class="du" style="--fc:#C81E5B"><div class="du-h"><span class="ico"><svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M13 2 3 14h9l-1 8 10-12h-9z"></path></svg></span><div><b>Un hook</b><small>comme un détecteur de fumée</small></div></div><p>Un script que <b>Claude Code lance lui-même</b>, automatiquement, à un moment précis (par exemple juste après chaque modification de fichier). Claude n'a pas à y penser et ne peut pas l'oublier.</p></div>
<span class="du-or">ou</span>
<div class="du" style="--fc:#003CBE"><div class="du-h"><span class="ico"><svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3l1.9 5.1L19 10l-5.1 1.9L12 17l-1.9-5.1L5 10l5.1-1.9z"></path></svg></span><div><b>Une skill</b><small>comme une fiche de procédure</small></div></div><p>Claude la lit puis l'applique. Il peut l'adapter à la situation, mais aussi sauter une étape ou l'oublier.</p></div>
</div>
<p><b>Même besoin, traité des deux façons</b> : « après chaque modification d'un fichier PHP, le reformater selon la norme PSR-12 ».</p>
<div class="cmp">
<div class="cmp-r cmp-hd"><span></span><span>Avec un hook</span><span>Avec une skill</span></div>
<div class="cmp-r"><span>Comment</span><span>Claude Code lance <code>phpcbf</code> juste après chaque modification d'un <code>.php</code></span><span>La skill dit à Claude : « après avoir modifié du PHP, lance <code>phpcbf</code> »</span></div>
<div class="cmp-r"><span>Si Claude oublie ?</span><span>Impossible : ce n'est pas Claude qui le lance</span><span>Possible : le fichier reste mal formaté</span></div>
<div class="cmp-r"><span>Bon choix ?</span><span class="ok"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M20 6 9 17l-5-5"></path></svg>Oui : c'est toujours la même commande</span><span class="ko"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M18 6 6 18M6 6l12 12"></path></svg>Non</span></div>
</div>
<p>À l'inverse, « corriger un test qui échoue » demande de lire l'erreur, d'en comprendre la cause et de choisir quoi modifier : un script ne peut pas le faire, c'est une <b>skill</b>.</p>
<div class="ask"><span class="ask-k">La question à se poser</span><p>La tâche est-elle toujours identique (une commande fixe), ou faut-il réfléchir selon la situation ?</p></div>
<ol class="ans">
<li><span class="if">Toujours identique : formater, bloquer une commande, écrire dans un journal</span><span class="then"><b>hook</b></span></li>
<li><span class="if">Il faut réfléchir ou s'adapter</span><span class="then"><b>skill</b></span></li>
</ol>
<div class="home">
<p class="home-k"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="m3 10 9-7 9 7v10a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"></path><path d="M9 22V12h6v10"></path></svg>Chez nous</p>
<p>Le projet n'a <b>qu'un hook</b> : <code>block-rm.sh</code> (<code>PreToolUse</code> sur <code>Bash</code>), qui refuse les suppressions récursives. Le candidat suivant est justement l'exemple ci-dessus : le formatage PSR-12, lancé <b>à la main</b> avec <code>/dev:php-lint</code>. Avec un hook, il serait fait à chaque modification, sans y penser. Exemple prêt à l'emploi : <a :href="withBase('/concepts/hooks#exemples-prets-a-l-emploi')">Hooks, exemples</a>.</p>
</div>
</div>
<h2 id="mcp-ou-ligne-de-commande">5 · MCP ou ligne de commande ?<a class="header-anchor" href="#mcp-ou-ligne-de-commande" aria-hidden="true">#</a></h2>
<div class="blk">
<div class="duel">
<div class="du" style="--fc:#00287F"><div class="du-h"><span class="ico"><svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 22v-5"></path><path d="M9 8V2"></path><path d="M15 8V2"></path><path d="M18 8v5a4 4 0 0 1-4 4h-4a4 4 0 0 1-4-4V8z"></path></svg></span><div><b>Un serveur <a :href="withBase('/reference/glossary#mcp')">MCP</a></b><small>de nouveaux outils</small></div></div><p>Ajoute à Claude des outils pour un service externe : base de données, GitHub, Slack…</p></div>
<span class="du-or">ou</span>
<div class="du" style="--fc:#475569"><div class="du-h"><span class="ico"><svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="m4 17 6-6-6-6"></path><path d="M12 19h8"></path></svg></span><div><b>La ligne de commande</b><small>déjà là, via l'outil Bash</small></div></div><p><code>git</code>, <code>docker</code>, <code>psql</code>, <code>kubectl</code>… sont déjà utilisables par Claude.</p></div>
</div>
<div class="ask"><span class="ask-k">La question à se poser</span><p>Existe-t-il déjà un outil en ligne de commande pour ce service ?</p></div>
<ol class="ans">
<li><span class="if">Oui</span><span class="then"><b>ligne de commande</b> : elle coûte moins de contexte</span></li>
<li><span class="if">Non, ou le service demande une authentification <a :href="withBase('/reference/glossary#oauth')">OAuth</a> que la ligne de commande ne gère pas</span><span class="then"><b>MCP</b></span></li>
</ol>
<div class="home">
<p class="home-k"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="m3 10 9-7 9 7v10a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"></path><path d="M9 22V12h6v10"></path></svg>Chez nous</p>
<p>Aucun serveur MCP. Tout passe par la ligne de commande, en particulier <code class="w">docker compose exec -T app …</code> pour le backend.</p>
</div>
</div>
<h2 id="agent-ou-workflow">6 · Agent ou workflow ?<a class="header-anchor" href="#agent-ou-workflow" aria-hidden="true">#</a></h2>
<div class="blk">
<div class="duel">
<div class="du" style="--fc:#00287F"><div class="du-h"><span class="ico"><svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="8" width="18" height="12" rx="2"></rect><path d="M12 8V4"></path><circle cx="12" cy="3" r="1"></circle><path d="M9 13v2M15 13v2"></path></svg></span><div><b>Des agents</b><small>pilotés par Claude</small></div></div><p>Claude décide lui-même, étape par étape, quel agent lancer ensuite.</p></div>
<span class="du-or">ou</span>
<div class="du" style="--fc:#00287F"><div class="du-h"><span class="ico"><svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><circle cx="6" cy="6" r="3"></circle><circle cx="18" cy="6" r="3"></circle><circle cx="12" cy="18" r="3"></circle><path d="M6 9v1a2 2 0 0 0 2 2h8a2 2 0 0 0 2-2V9"></path><path d="M12 12v3"></path></svg></span><div><b>Un <a href="https://code.claude.com/docs/en/workflows">workflow</a></b><small>un script qui coordonne</small></div></div><p>Lance et coordonne de nombreux agents de façon prévisible.</p></div>
</div>
<div class="cmp">
<div class="cmp-r cmp-hd"><span></span><span>Agents pilotés par Claude (<a :href="withBase('/reference/glossary#skill-launcher')">skill de lancement</a>)</span><span>Workflow</span></div>
<div class="cmp-r"><span>Qui décide de l'étape suivante</span><span>Claude, tour par tour</span><span>Le script</span></div>
<div class="cmp-r"><span>Échelle visée</span><span>Quelques agents par tour</span><span>Des dizaines à des centaines d'agents</span></div>
<div class="cmp-r"><span>Intervention humaine en cours de route</span><span>Possible</span><span><b>Impossible</b> pendant une exécution</span></div>
<div class="cmp-r"><span>Reprise après interruption</span><span>Relancer (checkpoints à prévoir)</span><span>Les agents terminés renvoient leur résultat en cache</span></div>
</div>
<div class="ask"><span class="ask-k">La question à se poser</span><p>Combien d'agents, faut-il recouper leurs résultats, et un humain doit-il trancher en cours de route ?</p></div>
<ol class="ans">
<li><span class="if">Quelques agents, ou un humain doit pouvoir trancher entre deux étapes</span><span class="then">Claude les pilote, depuis une <b>skill</b></span></li>
<li><span class="if">Des dizaines d'agents, ou des résultats à recouper, sans décision humaine pendant l'exécution</span><span class="then"><b>workflow</b></span></li>
</ol>
<div class="tips">
<p><b>Avant de lancer un workflow</b></p>
<ul>
<li>Il coûte nettement plus de tokens qu'une conversation : l'essayer d'abord sur une tranche (deux ou trois éléments) avant tout le périmètre.</li>
<li>À la relance d'une exécution arrêtée, un agent en échec est relancé avec tous ceux démarrés après lui : chaque agent doit être rejouable (il écrit ou réécrit son propre fichier, jamais d'ajout).</li>
</ul>
</div>
<div class="home">
<p class="home-k"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="m3 10 9-7 9 7v10a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"></path><path d="M9 22V12h6v10"></path></svg>Chez nous</p>
<p>L'analyse des features du legacy en parallèle (13 agents <code>legacy-feature-analyzer</code> simultanés, d'après le retour d'expérience consigné dans la skill <code>claude-code-parallel-agents</code>) tient en agents lancés par une skill. Au-delà, un workflow deviendrait utile. <code>/mod-migrate-feature</code> reste une skill, car elle s'arrête plusieurs fois pour une décision humaine. Le piège à éviter quand on lance des agents en parallèle : <a :href="withBase('/concepts/agents#warn-005')">Agents, WARN-005</a>.</p>
</div>
</div>
<h2 id="quel-mode-de-permission-a-quelle-etape">7 · Quel mode de permission, à quelle étape ?<a class="header-anchor" href="#quel-mode-de-permission-a-quelle-etape" aria-hidden="true">#</a></h2>
<div class="blk">
<p>Le <a :href="withBase('/reference/glossary#modes-de-permission')">mode de permission</a> règle ce que Claude peut faire sans vous demander : tout demander (<code>default</code>), accepter les modifications de fichiers (<code>acceptEdits</code>), seulement lire et proposer (<code>plan</code>), laisser un classifieur juger (<code>auto</code>), refuser tout ce qui n'est pas autorisé (<code>dontAsk</code>)… Les modes sont présentés côte à côte dans <a :href="withBase('/introduction/#modes')">Philosophie &amp; Vision</a> ; le détail est dans la <a href="https://code.claude.com/docs/en/permission-modes">documentation officielle</a>.</p>
<div class="ask"><span class="ask-k">La question à se poser</span><p>À cette étape, Claude doit-il écrire, et où ?</p></div>
<ol class="ans">
<li><span class="if">Il ne doit rien écrire</span><span class="then"><code>plan</code> (<a :href="withBase('/reference/glossary#plan-mode')">plan mode</a>)</span></li>
<li><span class="if">Il écrit seulement dans des dossiers prévus (par exemple <code>output/</code>)</span><span class="then"><code>default</code>, avec une règle <code>allow</code> sur ces dossiers</span></li>
<li><span class="if">Il modifie beaucoup de code que vous relirez ensuite</span><span class="then"><code>acceptEdits</code></span></li>
<li><span class="if">Personne n'est là pour répondre (CI, tâche planifiée)</span><span class="then"><code>dontAsk</code>, avec une liste <code>allow</code> précise</span></li>
</ol>
<div class="tips">
<p><b>Deux réflexes en cours de session</b></p>
<ul>
<li>Un agent <b>en arrière-plan</b> demande une permission : l'accorder « pour le reste de la session » l'accorde à <b>toute la session</b>, conversation principale comprise (<a href="https://code.claude.com/docs/en/sub-agents#run-subagents-in-foreground-or-background">documentation officielle</a>).</li>
<li>Pour refuser sans tout arrêter : <kbd>Esc</kbd> refuse cet appel sans arrêter l'agent. Ne donnez une autorisation durable que si vous l'auriez mise dans <code>settings.json</code>.</li>
</ul>
</div>
<div class="home">
<p class="home-k"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="m3 10 9-7 9 7v10a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"></path><path d="M9 22V12h6v10"></path></svg>Chez nous</p>
<p>Le choix est inscrit dans le <a :href="withBase('/reference/glossary#frontmatter')">frontmatter</a> de chaque agent (<code>permissionMode</code>), étape par étape :</p>
<ol class="stg">
<li><span class="stg-s">Analyse, spécification, planification</span><code class="stg-m">default</code><span class="stg-a"><code>legacy-*</code>, <code>*-planner</code></span><span class="stg-w">Ils n'écrivent que dans <code>output/</code>, déjà autorisé.</span></li>
<li><span class="stg-s">Implémentation</span><code class="stg-m stg-hot">acceptEdits</code><span class="stg-a"><code>backend-tasks-executor</code>, <code>frontend-tasks-executor</code></span><span class="stg-w">Beaucoup de modifications, relues ensuite par la revue et la conformité.</span></li>
<li><span class="stg-s">Conformité</span><code class="stg-m">default</code><span class="stg-a"><code>conformity-reporter</code></span><span class="stg-w">Un seul rapport dans <code>output/reports/</code>.</span></li>
<li><span class="stg-s">Diagnostic</span><code class="stg-m stg-ro">plan</code><span class="stg-a"><code>health-check</code></span><span class="stg-w">Il vérifie, il ne corrige pas.</span></li>
</ol>
<div class="warnx">
<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M10.3 3.9 1.8 18a2 2 0 0 0 1.7 3h17a2 2 0 0 0 1.7-3L13.7 3.9a2 2 0 0 0-3.4 0z"></path><path d="M12 9v4M12 17h.01"></path></svg>
<p><b>Attention</b> : si la session principale tourne en <code>auto</code>, <code>acceptEdits</code> ou <code>bypassPermissions</code> (mode qui saute toutes les demandes de permission), <b>tous</b> les agents prennent ce mode et leur <code>permissionMode</code> est ignoré. Le risque reste limité ici : le legacy et les <code>.env</code> sont protégés par des <code>deny</code>, valables quel que soit le mode. Le <code class="w">deny Bash(rm -rf *)</code>, lui, ne bloque que cette forme exacte : <code class="w">rm -fr</code> ou <code class="w">rm -r -f</code> sont arrêtés par le hook <code>block-rm.sh</code>, garde-fou qui ne voit pas tout (un script Python, par exemple). Voir <a :href="withBase('/concepts/hooks#couches-de-securite')">Hooks, couches de sécurité</a>.</p>
</div>
</div>
</div>
<h2 id="annuler-une-erreur-rewind-ou-git">8 · Annuler une erreur : <code>/rewind</code> ou git ?<a class="header-anchor" href="#annuler-une-erreur-rewind-ou-git" aria-hidden="true">#</a></h2>
<div class="blk">
<div class="duel">
<div class="du" style="--fc:#475569"><div class="du-h"><span class="ico"><svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M3 7v6h6"></path><path d="M21 17a9 9 0 0 0-15-6.7L3 13"></path></svg></span><div><b><code>/rewind</code></b><small>ou <kbd>Esc</kbd> <kbd>Esc</kbd></small></div></div><p>Revient à l'état d'avant un de vos messages, en un geste. Mais n'annule que ce que Claude a modifié <b>avec ses outils d'édition</b>, dans <b>cette</b> session.</p></div>
<span class="du-or">ou</span>
<div class="du" style="--fc:#00287F"><div class="du-h"><span class="ico"><svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="3"></circle><path d="M3 12h6M15 12h6"></path></svg></span><div><b>git</b><small>le vrai filet de sécurité</small></div></div><p>Annule <b>tout</b>, quelle que soit l'origine de la modification, et dure au-delà de la session.</p></div>
</div>
<div class="ask"><span class="ask-k">La question à se poser</span><p>Qui a fait la modification ?</p></div>
<ol class="ans">
<li><span class="if">Claude, avec ses outils d'édition, directement dans la conversation</span><span class="then"><b><code>/rewind</code></b> suffit</span></li>
<li><span class="if">Une commande (Docker, npm, un générateur) ou un agent</span><span class="then"><b>git</b> : <code>/rewind</code> ne la voit pas</span></li>
<li><span class="if">Un état qui fonctionne, que vous voulez garder</span><span class="then"><b>commit</b></span></li>
</ol>
<div class="home">
<p class="home-k"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="m3 10 9-7 9 7v10a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"></path><path d="M9 22V12h6v10"></path></svg>Chez nous</p>
<p>L'essentiel du code de la migration est écrit par les agents <a :href="withBase('/reference/glossary#executor')">executors</a> et par des commandes <code class="w">docker compose exec</code> (générateurs Symfony, <code>phpcbf</code>). <b>Ni l'un ni l'autre n'est annulé par <code>/rewind</code>.</b> Exemple : Claude lance <code>make:migration</code> via Docker, puis vous faites <kbd>Esc</kbd> <kbd>Esc</kbd> : la migration générée est toujours là. Dans ce projet, <b>le vrai filet de sécurité est git</b> : commitez chaque état qui fonctionne.</p>
</div>
<p class="src-note">Pour aller plus loin : les trois familles (contexte, contrôle, extension) et les règles de priorité dans <a :href="withBase('/introduction/')">Philosophie &amp; Vision</a> ; les erreurs fréquentes de toutes les briques, par gravité, dans le <a :href="withBase('/guide/warns')">Catalogue des pièges</a>. Page vérifiée avec <b>Claude Code v2.1.295</b> contre la documentation officielle le 10 octobre 2026 ; une fonctionnalité plus récente peut manquer : voir le <a href="https://code.claude.com/docs/en/changelog">journal des modifications</a>.</p>
</div>
<nav class="pn" aria-label="Pages Concepts">
<a :href="withBase('/introduction/architecture')"><span>← Précédent</span><b>Architecture .claude/</b></a>
<a class="nx" :href="withBase('/concepts/claude-md')"><span>Suivant →</span><b>CLAUDE.md</b></a>
</nav>
</main>
<aside class="otl" aria-label="Sur cette page">
<p class="otl-t">Sur cette page</p>
<nav class="otl-l">
<a class="cur" href="#apercu">Les huit hésitations en un coup d'œil</a>
<a href="#consigne-ou-blocage">1 · Consigne ou blocage ?</a>
<a href="#claude-md-rule-ou-skill">2 · CLAUDE.md, rule ou skill ?</a>
<a href="#skill-ou-agent">3 · Skill ou agent ?</a>
<a href="#hook-ou-skill">4 · Hook ou skill ?</a>
<a href="#mcp-ou-ligne-de-commande">5 · MCP ou ligne de commande ?</a>
<a href="#agent-ou-workflow">6 · Agent ou workflow ?</a>
<a href="#quel-mode-de-permission-a-quelle-etape">7 · Quel mode de permission, à quelle étape ?</a>
<a href="#annuler-une-erreur-rewind-ou-git">8 · Annuler une erreur : /rewind ou git ?</a>
</nav>
</aside>
</div>
</div>
<FondaSpy />
</div>
