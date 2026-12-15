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

---

## Pourquoi l'intelligence ?

{{% fragment %}}{{< figure src="https://laurentperrinet.github.io/talk/2026-11-09-forum-numerica/featured.png" width="60%" >}}{{% /fragment %}}

{{< speaker_note >}}
**≈ 2 min 30 s** (without digressions; the story is the longest part of the intro)

- living systems are amazing, they keep their order from birth to death, without collapsing
- 2nd law: random collisions -> entropy grows (gas in two boxes with a hole distribute pressure)
- Shannon: order/disorder is measurable in bits (entropy, mutual information)
- Maxwell's demon: a sorter that uses information to undo it = needs a memory
- the baby piling up blocks is a demon (and he pays the bill: he eats)
- Crick: the mind is the behaviour of nerve cells -> let's model them


Living systems are amazing: from birth to death, they do not collapse into disorder, they maintain their structure and function over time. Yet quantifying this order is surprisingly simple: thanks to Claude Shannon, a system can be described by the information it holds, in bits, through its entropy or the mutual information between its parts, which are immensely useful in neuroscience. Now, the second law of thermodynamics says that the entropy of an isolated system never decreases, because its parts interact randomly, and this gives absolute, newtonian time its arrow. Imagine a box with two compartments, one full of gas, one empty. Open a small hole between them: by random collisions the gas spreads into both compartments, and entropy increases. Can we go back? Maxwell imagined a little demon sitting at the hole, who lets a molecule through only when it is heading to the left. Order emerges again, and the entropy of the gas decreases! The trick is that the demon uses information: it must observe each molecule and remember what it saw. Knowing dependencies across space and time is what lets a system locally resist disorder, and holding such information over time is what we call memory. Here is a picture of such a Maxwell demon: this baby is piling up blocks. He knows, and that is why he is happy, that if he does not act, the second law will win and the tower will collapse. And unlike Maxwell's demon, he pays his thermodynamic bill: he eats. As Francis Crick put it, we are "no more than the behavior of a vast assembly of nerve cells and their associated molecules". So let's model them, and see how memory is modelled today.


- the second law concerns isolated systems; living systems are open and export entropy (heat) to their environment (Schrödinger, 1944, *What is Life?*): they do not violate it
- Shannon (1948), *A Mathematical Theory of Communication*, Bell System Technical Journal 27:379-423
- the demon does not violate it either: Szilard (1929) and Brillouin (1951) showed that measuring costs entropy; Landauer (1961) and Bennett (1982) showed that the cost is paid when the demon's memory is erased, at least k T ln 2 per bit. The demon's memory is the key
- Maxwell (1867, letter to Tait); the original demon sorts fast from slow molecules, the one-way door is the Szilard-style simplification
- experimental demon: Toyabe et al. (2010), Nature Physics 6:988-992
- Crick (1994), *The Astonishing Hypothesis*: "You, your joys and your sorrows, your memories and your ambition, your sense of personal identity and free will, are in fact no more than the behavior of a vast assembly of nerve cells and their associated molecules." The previous wording was a paraphrase, not a verbatim quote
{{< /speaker_note >}}

---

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
