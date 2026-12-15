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


L'intelligence artificielle est partout : modèles de langage, agents autonomes, robots. On parle d'IA comme d'une nouvelle denrée technologique, comparable à l'électricité. Mais de quoi s'agit-il vraiment ? Y a-t-il une « intelligence » dans ces systèmes, ou seulement de la statistique à très grande échelle ? Le mot « artificielle » trahit une intuition : il existerait une intelligence « naturelle », celle du cerveau, et l'IA n'en serait qu'une imitation. Ma thèse aujourd'hui est double : on ne comprend pas la nature de l'IA sans regarder ce que fait le cerveau ; et le cerveau, lui, a encore des choses à apprendre de l'IA. Regardons d'abord ce que le cerveau, lui, sait faire.
{{< /speaker_note >}}


---

## Le cerveau, une machine économe

{{% fragment %}}<iframe src="https://spikeai.github.io/MNESIS/izhikevich.html" width="100%" height="550" frameborder="0" allowfullscreen></iframe>{{% /fragment %}}


{{< speaker_note >}}
**≈ 1 min 30 s**

- le cerveau : ~20 W, pour toutes nos capacités cognitives
- il calcule avec des spikes : des événements « tout ou rien », épars dans le temps
- le neurone integrate-and-fire : le potentiel de membrane intègre, fuit, déclenche
- la fuite = la mémoire d'un seul neurone : 10 à 20 millisecondes


Le cerveau, lui, consomme une vingtaine de watts — l'équivalent d'une ampoule — pour toutes nos capacités cognitives. Comment ? Il calcule avec des spikes : des événements « tout ou rien », espacés dans le temps, si bien que l'énergie n'est dépensée que quand quelque chose se passe. Le neurone le plus simple, le neurone integrate-and-fire, intègre un courant à travers sa membrane, qui « fuit » vers le repos ; quand le potentiel dépasse un seuil, le neurone déclenche un spike, puis se réinitialise. Remarquez un détail : la fuite impose la mémoire d'un seul neurone — dix à vingt millisecondes. C'est très court. Comment le cerveau se souvient-il donc pendant des secondes, des heures, toute une vie ? L'animation à l'écran montre une réponse possible : dans un réseau de neurones à spikes, la mémoire peut vivre dans les délais, pas dans un support.
{{< /speaker_note >}}

---


## Nous, face à l'intelligence artificielle 

{{% fragment %}}{{< figure src="https://media.neuromatch.social/media_attachments/files/117/784/071/925/422/540/original/62bb155cae143286.png" title="Justifiabilité éthique de l'usage de l'IA selon la fréquence d'usage ([enquête CONECT-INT](https://conect-int.github.io/2026-12_Usage_of_Generative_AI/))" width="60%" >}}{{% /fragment %}}

Enquête « [What's your usage of Generative AI?](https://github.com/CONECT-INT/2026-12_Usage_of_Generative_AI) » · [Résultats](https://conect-int.github.io/2026-12_Usage_of_Generative_AI/)

{{< speaker_note >}}
**≈ 1 min 30 s**

- pour conclure, regardons-nous : enquête anonyme lancée à l'INT (30 nov. - 7 déc. 2026), 402 réponses
- 74 % utilisent l'IA fréquemment ou tous les jours ; 63 % paient un abonnement ; un seul modèle en médiane
- le graphique : justifiabilité éthique selon la fréquence — plus on utilise, plus on justifie ; mais des doutes persistent chez les utilisateurs quotidiens
- échantillon auto-sélectionné, anonyme, auto-déclaré : une photo d'instant, pas un recensement
- notre rapport à l'IA n'est pas neutre : usage, confiance et doute coexistent


Pour conclure, regardons-nous. À l'Institut de Neurosciences de la Timone, nous avons lancé une enquête anonyme — « What's your usage of Generative AI? » — auprès des chercheurs, doctorants et ingénieurs : du 30 novembre au 7 décembre 2026, 402 réponses. Que voit-on ? 74 % des répondants utilisent l'IA fréquemment ou tous les jours ; 63 % paient un abonnement ; la majorité se sert d'un seul modèle. Et le graphique à l'écran montre la justifiabilité éthique de l'usage, selon la fréquence : plus on utilise l'IA, plus on tend à la considérer justifiable — mais chez les utilisateurs quotidiens eux-mêmes, un nombre notable la juge injustifiable ou seulement légèrement justifiable. Autrement dit, notre rapport à l'intelligence artificielle n'est pas neutre : l'usage, la confiance et le doute cohabitent. Cette enquête est un échantillon auto-sélectionné, anonyme et auto-déclaré — une photo d'instant, pas un recensement — mais elle nous donne un premier regard sur nous-mêmes, face à l'IA.

- dépôt : https://github.com/CONECT-INT/2026-12_Usage_of_Generative_AI (notebook d'analyse, données brutes, page de résultats)
- résultats : https://conect-int.github.io/2026-12_Usage_of_Generative_AI/
- enquête : https://framaforms.org/whats-your-usage-of-generative-ai-1795446216
- chiffres clés : 402 réponses ; 74 % fréquemment ou quotidiennement ; 63 % d'abonnement payant ; 1 modèle en médiane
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
