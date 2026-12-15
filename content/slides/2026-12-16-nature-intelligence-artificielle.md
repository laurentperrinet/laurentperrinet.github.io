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
**≈ 1 min**

- remercier les organisateurs du séminaire Dualsun et le LICA ; me présenter (INT, Marseille ; CNRS / Aix-Marseille Université)
- sujet : la nature de l'intelligence artificielle — ce qu'elle est, vraiment
- méthode : la mettre en regard du cerveau, la seule autre intelligence que nous connaissions
- les slides et les références sont sur mon site ; une vingtaine de minutes, puis discussion

Bonjour à toutes et à tous, et merci aux organisateurs du séminaire Dualsun et au LICA pour l'invitation. Je suis Laurent Perrinet, chercheur au Institut de Neurosciences de la Timone, à Marseille. Aujourd'hui, je voudrais parler d'intelligence artificielle — mais pas de la manière de l'utiliser : de sa nature. Ce qu'est ces machines, vraiment. Pour y répondre, je vais la mettre en regard d'une seule autre intelligence que nous connaissions : le cerveau. Les slides et les références sont sur mon site web. J'en ai pour une vingtaine de minutes, puis je serai tout à fait disponible pour vos questions. Commençons par le commencement : pourquoi l'intelligence est-elle même une question ?
{{< /speaker_note >}}

</section>

---

<section>

## Pourquoi l'intelligence ?

{{% fragment %}}{{< figure src="https://laurentperrinet.github.io/talk/2026-11-09-forum-numerica/featured.png" width="60%" >}}{{% /fragment %}}

{{< speaker_note >}}
**≈ 5 min** (sans digression ; l'histoire est la partie la plus longue de l'introduction)

- les systèmes vivants sont formidables : de la naissance à la mort, ils ne s'effondrent pas dans le désordre
- 2e principe : dans un système isolé, l'entropie augmente ; le temps newtonien a une flèche
- Shannon : l'ordre se mesure en bits (entropie, information mutuelle)
- le démon de Maxwell : un trieur qui utilise l'information pour annuler localement le désordre = il lui faut une mémoire
- le bébé qui empile des cubes est un démon — et contrairement au démon, il paie l'addition : il mange
- Crick : l'esprit est le comportement de cellules nerveuses → modélisons-les

Les systèmes vivants sont formidables : de la naissance à la mort, ils ne s'effondrent pas dans le désordre, ils maintiennent leur structure et leur fonction. Pourtant, quantifier cet ordre est étonnamment simple : grâce à Claude Shannon, un système se décrit par l'information qu'il porte, en bits, par son entropie ou par l'information mutuelle entre ses parties. Or le deuxième principe de la thermodynamique dit que, dans un système isolé, l'entropie ne diminue jamais : les parties interagissent au hasard, et c'est ce qui donne au temps sa flèche. Imaginez une boîte divisée en deux compartiments, l'un plein de gaz, l'autre vide. Ouvrez un petit trou : par collisions aléatoires, le gaz se répartit, l'entropie augmente. Peut-on revenir en arrière ? James Clerk Maxwell imagina en 1867 un petit démon assis au trou, qui ne laisse passer une molécule que si elle va vers la gauche : l'ordre renaît, l'entropie diminue localement ! Le tour est que le démon utilise l'information : il doit observer chaque molécule et se souvenir de ce qu'il a vu. Connaître les dépendances dans l'espace et dans le temps, c'est ce qui permet à un système de résister localement au désordre ; et retenir cette information dans le temps, c'est ce que nous appelons la mémoire. Voilà à quoi ressemble un démon de Maxwell : ce bébé qui empile des cubes. Il sait — et c'est pour cela qu'il est heureux — que si lui n'agit pas, le deuxième principe gagnera et la tour s'écroulera. Et contrairement au démon de Maxwell, lui, paie son addition thermodynamique : il mange. Les vivants ne violent pas le deuxième principe : ce sont des systèmes ouverts, qui exportent l'entropie — la chaleur — vers leur environnement. Et le démon ne le viole pas non plus : mesurer coûte de l'entropie, et effacer la mémoire du démon coûte au moins k T ln 2 par bit. L'information n'est donc pas un accessoire du vivant : c'est ce qui lui permet de tenir sa forme. Francis Crick l'a résumé : nous ne sommes « no more than the behavior of a vast assembly of nerve cells and their associated molecules ». Alors modélisons-les — et c'est là que naît l'intelligence artificielle : les premières machines « intelligentes » ont été imaginées en écoutant le cerveau. Mais l'IA d'aujourd'hui a suivi une autre route. Regardons-la.

- le deuxième principe concerne les systèmes isolés ; les systèmes vivants sont ouverts et exportent l'entropie (chaleur) vers leur environnement (Schrödinger, 1944, *What is Life?*) : ils ne le violent pas
- Shannon (1948), *A Mathematical Theory of Communication*, Bell System Technical Journal 27:379-423
- le démon ne le viole pas non plus : Szilard (1929) et Brillouin (1951) ont montré que mesurer coûte de l'entropie ; Landauer (1961) et Bennett (1982) ont montré que le prix se paie quand la mémoire du démon est effacée, au moins k T ln 2 par bit. La mémoire du démon est la clé
- Maxwell (1867, lettre à Tait) ; le démon original trie les molécules rapides des lentes, la porte à sens unique est la simplification de style Szilard
- démon expérimental : Toyabe et al. (2010), Nature Physics 6:988-992
- Crick (1994), *The Astonishing Hypothesis* : « You, your joys and your sorrows, your memories and your ambition, your sense of personal identity and free will, are in fact no more than the behavior of a vast assembly of nerve cells and their associated molecules. » La formulation précédente était une paraphrase, pas une citation verbatim
{{< /speaker_note >}}

</section>

---

<section>

## Pourquoi parler d'intelligence artificielle, aujourd'hui ?

{{< figure src="https://jalammar.github.io/images/t/transformer_resideual_layer_norm_2.png" title="The (Illustrated) Transformer ([Jay Alammar](https://jalammar.github.io/illustrated-transformer/))" width="60%" >}}

{{< speaker_note >}}
**≈ 4 min 30 s**

- l'IA est partout : modèles de langage, agents, robots ; on en parle comme d'une nouvelle denrée technologique
- d'où vient cette puissance ? de l'architecture du transformeur — le T de ChatGPT
- pas de récurrence : l'attention compare le jeton courant à tout le contexte ; sa mémoire, c'est la fenêtre de contexte, relue à chaque étape
- prédire seul produit déjà un comportement qui *ressemble* à de l'intelligence : première leçon
- mais elle oublie, elle n'a pas de corps, et elle consomme beaucoup : l'entraînement de GPT-3 ≈ 1300 MWh, contre ~20 W pour le cerveau

Aujourd'hui, l'intelligence artificielle est partout : modèles de langage, agents autonomes, robots. On en parle comme d'une nouvelle denrée technologique, comparable à l'électricité. D'où vient cette puissance ? D'une architecture appelée le transformeur — le T de ChatGPT. Regardez le schéma : il n'y a plus de récurrence. L'attention compare le jeton courant à tous les jetons de la fenêtre de contexte, et elle utilise cette comparaison pour prédire le suivant. Le système retient donc des relations à longue portée — mais sa mémoire, c'est la fenêtre de contexte entière, relue à chaque étape. C'est une mémoire de transcription, pas une mémoire de biographie. Et pourtant, la seule prédiction produit déjà un comportement qui ressemble à de l'intelligence : voilà la première leçon du transformeur — en machine, l'intelligence peut émerger de la statistique à grande échelle. Cette intelligence a pourtant des manques. Elle oublie : chaque conversation repart de zéro. Elle n'a pas de corps : elle ne boit pas, ne marche pas, ne traverse pas le monde. Et elle consomme beaucoup : entraîner GPT-3 a demandé environ mille trois cents megawatt-hours. Le cerveau, lui, tourne avec une vingtaine de watts. Cet écart n'est pas un accident de génération : il vient d'une différence de nature. Regardons-la.

- Vaswani et al. (2017), *Attention is all you need*, NeurIPS
- le coût de l'auto-attention croît quadratiquement avec la longueur du contexte (n x n comparaisons)
- version illustrée d'Alammar : https://jalammar.github.io/illustrated-transformer/
- coût d'entraînement : Patterson et al. (2021) estiment ~1300 MWh pour GPT-3 (à vérifier avant de citer)
- contraste pour la causerie : le cerveau garde l'information dans la *dynamique* de son réseau, pas en relisant un buffer
{{< /speaker_note >}}

---

<section>

## Le cerveau, une machine économe

{{% fragment %}}<iframe src="https://spikeai.github.io/MNESIS/izhikevich.html" width="100%" height="550" frameborder="0" allowfullscreen></iframe>{{% /fragment %}}


{{< speaker_note >}}
**≈ 4 min**

- le cerveau : ~20 W pour toutes nos capacités cognitives — voir, bouger, se souvenir
- il calcule avec des spikes : des événements « tout ou rien », épars dans le temps → l'énergie n'est dépensée que quand quelque chose se passe
- le neurone integrate-and-fire : il intègre, il fuit, il déclenche ; la fuite = la mémoire d'un seul neurone : 10 à 20 ms
- comment se souvenir plus longtemps ? dans les délais : chaînes de groupes polychrones (MNESIS)
- l'animation : un réseau de neurones à spikes qui retient un motif pendant des secondes — la mémoire vit dans la dynamique, pas dans un support

Le cerveau, lui, consomme une vingtaine de watts — l'équivalent d'une ampoule — pour toutes nos capacités cognitives : voir, bouger, se souvenir, aimer. Comment s'y prend-il ? Il calcule avec des spikes : des événements « tout ou rien », espacés dans le temps, si bien que l'énergie n'est dépensée que quand quelque chose se passe. Le neurone le plus simple, le neurone integrate-and-fire, intègre un courant à travers sa membrane, qui « fuit » vers le repos ; quand le potentiel dépasse un seuil, le neurone déclenche un spike, puis se réinitialise. Remarquez un détail : la fuite impose la mémoire d'un seul neurone — dix à vingt millisecondes. C'est très court. Comment le cerveau se souvient-il donc pendant des secondes, des heures, toute une vie ? L'animation à l'écran montre une réponse possible : dans un réseau de neurones à spikes, la mémoire peut vivre dans les délais. Des chaînes de groupes polychrones — des motifs de spikes qui se réactivent les uns les autres avec des délais précis — permettent à un réseau de retenir un motif pendant plusieurs secondes, deux ordres de magnitude plus longtemps que la fuite membranaire. La mémoire n'est pas écrite dans un support : elle vit dans la dynamique du réseau. Voilà où le cerveau et l'IA d'aujourd'hui diffèrent de nature : l'une tient ses formes dans le flux des événements, l'autre relit un buffer. Et cette différence a des conséquences — sur l'énergie, mais aussi sur ce que nous pouvons attendre de ces machines. Ce qui nous ramène à nous.

- Lapicque (1907) a introduit le neurone integrate-and-fire ; manuel : Gerstner, Kistler, Naud & Paninski (2014), *Neuronal Dynamics*
- activité corticale éparse : les neurones tirent en dessous de 1 Hz en moyenne (Lennie)
- polychronisation : Izhikevich (2006), *Polychronization: computation with spikes*, Neural Computation 18(2):245-282
- nos travaux : MNESIS, arXiv:2604.14096, code github.com/SpikeAI/MNESIS — la mémoire dans les délais, pas dans la fuite
{{< /speaker_note >}}

---

<section>

## Nous, face à l'intelligence artificielle 

{{% fragment %}}{{< figure src="https://media.neuromatch.social/media_attachments/files/117/784/071/925/422/540/original/62bb155cae143286.png" title="Justifiabilité éthique de l'usage de l'IA selon la fréquence d'usage ([enquête CONECT-INT](https://conect-int.github.io/2026-12_Usage_of_Generative_AI/))" width="60%" >}}{{% /fragment %}}

Enquête « [What's your usage of Generative AI?](https://github.com/CONECT-INT/2026-12_Usage_of_Generative_AI) » · [Résultats](https://conect-int.github.io/2026-12_Usage_of_Generative_AI/)

{{< speaker_note >}}
**≈ 4 min 30 s**

- et nous, face à ces machines ? pour répondre, je n'ai pas cité d'experts : je vous ai demandé
- enquête anonyme lancée à l'INT (30 nov. - 7 déc. 2026), 402 réponses : chercheurs, doctorants, ingénieurs
- 74 % utilisent l'IA fréquemment ou tous les jours ; 63 % paient un abonnement ; un seul modèle en médiane
- le graphique : justifiabilité éthique selon la fréquence — plus on utilise, plus on justifie ; mais des doutes persistent chez les utilisateurs quotidiens
- notre rapport à l'IA n'est pas neutre : usage, confiance et doute cohabitent ; les leçons du vivant restent nos critères de jugement

Et nous, face à ces machines ? Pour répondre, je n'ai pas cité d'experts : je vous ai demandé. À l'Institut de Neurosciences de la Timone, nous avons lancé une enquête anonyme — « What's your usage of Generative AI? » — auprès des chercheurs, doctorants et ingénieurs : du 30 novembre au 7 décembre 2026, 402 réponses. Que voit-on ? 74 % des répondants utilisent l'IA fréquemment ou tous les jours ; 63 % paient un abonnement ; la majorité se sert d'un seul modèle. Et le graphique à l'écran montre la justifiabilité éthique de l'usage, selon la fréquence : plus on utilise l'IA, plus on tend à la considérer justifiable — mais chez les utilisateurs quotidiens eux-mêmes, un nombre notable la juge injustifiable ou seulement légèrement justifiable. Autrement dit, notre rapport à l'intelligence artificielle n'est pas neutre : l'usage, la confiance et le doute cohabitent. Cette enquête est un échantillon auto-sélectionné, anonyme et auto-déclaré — une photo d'instant, pas un recensement — mais elle nous donne un premier regard sur nous-mêmes, face à l'IA. Et elle confirme ce que le cerveau nous avait déjà appris : notre jugement sur l'IA n'est pas seulement technique, il est éthique et écologique — économie d'énergie, coût pour le monde. Les leçons du vivant — économie, mémoire dynamique, incarnation — restent les critères par lesquels nous mesurons ces machines.

- dépôt : https://github.com/CONECT-INT/2026-12_Usage_of_Generative_AI (notebook d'analyse, données brutes, page de résultats)
- résultats : https://conect-int.github.io/2026-12_Usage_of_Generative_AI/
- enquête : https://framaforms.org/whats-your-usage-of-generative-ai-1795446216
- chiffres clés : 402 réponses ; 74 % fréquemment ou quotidiennement ; 63 % d'abonnement payant ; 1 modèle en médiane
{{< /speaker_note >}}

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
**≈ 30 s, puis questions**

- remercier l'audience et les organisateurs du séminaire Dualsun
- les liens DualSun et le LICA sont sur la slide ; slides et références sur mon site
- ouvert à la discussion : qu'attendez-vous de l'IA ? que peut-elle vous apprendre ?

Merci de votre attention ! Les slides et les références sont sur mon site, et je suis tout à fait disponible pour vos questions.
{{< /speaker_note >}}

</section>