---
title: 2026-12-16-nature-intelligence-artificielle
date: '2026-12-16T12:00:00+01:00'
publishDate: '2026-12-15T21:40:00Z'
authors:
- Laurent U Perrinet
categories:
- NeuroAI & Machine Learning
tags:
- deep-learning
- spiking-neural-networks
- predictive-coding
slides:
  theme: white
  reveal_options:
    transition: fade
    controls: true
    progress: true
    slide_number: true
    hash: true
  branding:
    logo:
      show: true
      filename: favicon.svg
      position: top-right
      width: 50px
    title:
      show: true
      position: bottom-left
    footer:
      show: true
      text: © 2026 Laurent U Perrinet
      position: bottom-center
summary: La nature de l'intelligence artificielle
type: slides
---

<section>

# [La nature de l'intelligence artificielle](https://laurentperrinet.github.io/slides/2026-12-16-nature-intelligence-artificielle/?transition=fade)
## *[Laurent U Perrinet](https://laurentperrinet.github.io/talk/2026-12-16-nature-intelligence-artificielle/)*
### <u>[Séminaire Dualsun, Le LICA & son Tiers-Lab des Transitions, Marseille](https://www.lica-europe.org/tiers-lab-des-transitions-marseille)</u>
### [2026-12-16]

![logo](https://github.com/laurentperrinet/perrinet_curriculum-vitae.tex/raw/master/logotypes/troislogos.jpg)

Contact me @ [laurent.perrinet@univ-amu.fr](mailto:laurent.perrinet@univ-amu.fr)

[DualSun](https://dualsun.com) · [LinkedIn](https://www.linkedin.com/company/dualsun)

{{< speaker_note >}}
**≈ 45 s**

- remercier les organisateurs du séminaire Dualsun et le LICA ; me présenter (INT, Marseille ; CNRS / Aix-Marseille Université)
- sujet : ce qu'est vraiment l'intelligence artificielle, et ce que le cerveau peut nous apprendre à ce sujet
-annonce : les slides et les références sont sur mon site
- commencer par une question simple : « qu'appelle-t-on intelligence ? »


Bonjour à toutes et à tous, et merci aux organisateurs du séminaire Dualsun et au LICA pour l'invitation. Je suis Laurent Perrinet, chercheur au Institut de Neurosciences de la Timone, à Marseille. Aujourd'hui, je voudrais parler d'une question qui nous concerne tous : la nature de l'intelligence artificielle. Qu'est-ce que l'IA est vraiment capable de faire, et qu'est-ce que le cerveau, lui, sait faire ? Les slides et les références sont sur mon site web. Mais avant tout : qu'appelle-t-on intelligence ?
{{< /speaker_note >}}

</section>

---

<section>

## Pourquoi parler d'intelligence artificielle, aujourd'hui ?

{{< figure src="https://jalammar.github.io/images/t/transformer_resideual_layer_norm_2.png" title="The (Illustrated) Transformer ([Jay Alammar](https://jalammar.github.io/illustrated-transformer/))" width="60%" >}}

{{< speaker_note >}}
**≈ 1 min 30 s**

- partout : modèles de langage, agents, robots ; on parle d'IA comme d'une nouvelle denrée technologique
- mais de quoi s'agit-il vraiment ? de « intelligence » ou de statistique à grande échelle ?
- le mot « artificielle » trahit une idée : il existerait une intelligence « naturelle », celle du cerveau
- ma thèse : on ne comprend pas la nature de l'IA sans regarder le cerveau, et inversement


L'intelligence artificielle est partout : modèles de langage, agents autonomes, robots. On parle d'IA comme d'une nouvelle denrée technologique, comparable à l'électricité. Mais de quoi s'agit-il vraiment ? Y a-t-il une « intelligence » dans ces systèmes, ou seulement de la statistique à très grande échelle ? Le mot « artificielle » trahit une intuition : il existerait une intelligence « naturelle », celle du cerveau, et l'IA n'en serait qu'une imitation. Ma thèse aujourd'hui est double : on ne comprend pas la nature de l'IA sans regarder ce que fait le cerveau ; et le cerveau, lui, a encore des choses à apprendre de l'IA. Regardons d'abord ce que sait faire nos systèmes actuels.
{{< /speaker_note >}}


---

## Le cerveau, une machine économe

{{< figure src="https://github.com/SpikeAI/2022_polychronies-review/raw/c509f781ac0d6d874c92e54080d6f96a520c32a7/figures/LIF.gif" title="Review on Precise Spiking Motifs ([Grimaldi *et al*, 2023](https://laurentperrinet.github.io/publication/grimaldi-22-polychronies/))" width="80%" >}}

{{< speaker_note >}}
**≈ 1 min 30 s**

- le cerveau : ~20 W, pour toutes nos capacités cognitives
- il calcule avec des spikes : des événements « tout ou rien », épars dans le temps
- le neurone integrate-and-fire : le potentiel de membrane intègre, fuit, déclenche
- la fuite = la mémoire d'un seul neurone : 10 à 20 millisecondes


Le cerveau, lui, consomme une vingtaine de watts — l'équivalent d'une ampoule — pour toutes nos capacités cognitives. Comment ? Il calcule avec des spikes : des événements « tout ou rien », espacés dans le temps, si bien que l'énergie n'est dépensée que quand quelque chose se passe. Le neurone le plus simple, le neurone integrate-and-fire, intègre un courant à travers sa membrane, qui « fuit » vers le repos ; quand le potentiel dépasse un seuil, le neurone déclenche un spike, puis se réinitialise. Remarquez un détail : la fuite impose la mémoire d'un seul neurone — dix à vingt millisecondes. C'est très court. Comment le cerveau se souvient-il donc pendant des secondes, des heures, toute une vie ? C'est la question suivante.
{{< /speaker_note >}}

---

## Se souvenir : la mémoire du cerveau n'est pas un disque dur

{{< speaker_note >}}
**≈ 1 min 30 s**

- la mémoire de travail : quelques secondes, quelques éléments — mais sans disque dur
- le cerveau n'écrit pas dans un fichier : l'information vit dans la dynamique du réseau
- les chaînes de groups polychrones : des motifs de spikes qui s'enchaînent par leurs délais
- nos travaux (MNESIS) : des réseaux de neurones à spikes avec une mémoire de plusieurs secondes


Le cerveau n'a pas de disque dur. Sa mémoire de travail — retenir un numéro de téléphone le temps de le composer — dure quelques secondes et se sature vite. Et pourtant le cerveau y parvient. Comment ? L'information n'est pas écrite dans un fichier : elle vit dans la dynamique du réseau lui-même, dans la façon dont les neurones s'enchaînent. Des travaux sur les « groupes polychrones » — des motifs de spikes qui se réactivent les uns les autres avec des délais précis — montrent comment un réseau de neurones à spikes peut retenir des motifs pendant des secondes, deux ordres de magnitude plus longtemps que la fuite membranaire. C'est ce que nous explorons dans nos modèles MNESIS : mettre la mémoire dans les délais, pas dans un support.
{{< /speaker_note >}}

---

## Une IA qui aurait un corps ?

{{< speaker_note >}}
**≈ 1 min**

- l'IA « incarnée » : robots, robotique, interaction avec le monde
- l'intelligence naît de la boucle perception-action, pas de la seule prédiction
- l'économie du vivant : chaque geste calcule moins cher qu'un calcul abstrait
- question ouverte : l'IA aura-t-elle un corps, ou vivra-t-elle sans ?


Une troisième piste : l'intelligence artificielle incarnée. Des robots apprennent à interagir avec le monde physique — marcher, attraper, éviter. L'hypothèse forte est que l'intelligence naît de la boucle perception-action, et non de la seule prédiction de texte. Le vivant, lui, a résolu ce problème il y a des millions d'années : chaque geste est un calcul économique, ancré dans des contraintes physiques. La question ouverte de cette causerie : l'IA de demain aura-t-elle un corps, ou vivra-t-elle sans — dans le cloud, sans faim, sans mort ? Je n'ai pas de réponse, mais le cerveau suggère que la première option a des avantages.
{{< /speaker_note >}}

---


## La nature de l'intelligence artificielle : ce qu'on peut en dire

<ol class="outline">
  <li class="fragment"><strong>Une IA statistique</strong><span>Elle prédit, elle génère : c'est déjà beaucoup</span></li>
  <li class="fragment"><strong>Une IA sans corps ni biographie</strong><span>Elle oublie, elle ne vit pas le monde</span></li>
  <li class="fragment"><strong>Une intelligence naturelle à réinventer</strong><span>Économie, mémoire, incarnation : les leçons du vivant</span></li>
</ol>

{{< speaker_note >}}
**≈ 1 min 30 s**

- l'IA actuelle est une intelligence statistique : puissante, mais limitée
- elle n'a ni corps, ni biographie, ni mémoire cumulative
- le vivant offre trois leçons : économie, mémoire dynamique, incarnation
- l'avenir de l'IA passera peut-être par ces leçons


Pour conclure : qu'est-ce que l'intelligence artificielle, vraiment ? C'est d'abord une intelligence statistique — elle prédit et génère, et c'est déjà une chose remarquable. Mais c'est une intelligence sans corps et sans biographie : elle oublie, elle ne traverse pas le monde. Le vivant, lui, nous enseigne trois leçons pour la suite : l'économie — calculer avec le moins d'énergie possible ; la mémoire — la faire vivre dans la dynamique, pas dans un support ; et l'incarnation — ancrer l'intelligence dans une boucle perception-action. L'avenir de l'intelligence artificielle passera peut-être par ces leçons. Merci de votre attention.
{{< /speaker_note >}}

---

# [La nature de l'intelligence artificielle](https://laurentperrinet.github.io/slides/2026-12-16-nature-intelligence-artificielle/?transition=fade)
## *[Laurent U Perrinet](https://laurentperrinet.github.io/talk/2026-12-16-nature-intelligence-artificielle/)*
### <u>[Séminaire Dualsun, Le LICA & son Tiers-Lab des Transitions, Marseille](https://www.lica-europe.org/tiers-lab-des-transitions-marseille)</u>
### [2026-12-16]

![logo](https://github.com/laurentperrinet/perrinet_curriculum-vitae.tex/raw/master/logotypes/troislogos.jpg)

Contact me @ [laurent.perrinet@univ-amu.fr](mailto:laurent.perrinet@univ-amu.fr)

[DualSun](https://dualsun.com) · [LinkedIn](https://www.linkedin.com/company/dualsun)

{{< speaker_note >}}
**≈ 15 s, puis questions**

- remercier l'audience et les organisateurs du séminaire Dualsun
- les liens DualSun et le LICA sont sur la slide
- ouvert à la discussion : qu'attendez-vous de l'IA ? que peut-elle vous apprendre ?


Merci de votre attention ! Les slides et les références sont sur mon site, et je suis tout à fait disponible pour vos questions.
{{< /speaker_note >}}

</section>