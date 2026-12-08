---
title: 'Coding static natural images using spiking event times: do neurons cooperate?'
date: 2004-09-01
authors:
- Laurent U Perrinet
- Manuel Samuelides
- Simon J Thorpe
abstract: To understand possible strategies of temporal spike coding in the central
  nervous system, we study functional neuromimetic models of visual processing for
  static images. We will first present the retinal model which was introduced by Van
  Rullen and Thorpe [1] and which represents the multiscale contrast values of the
  image using an orthonormal wavelet transform. These analog values activate a set
  of spiking neurons which each fire once to produce an asynchronous wave of spikes.
  According to this model, the image may be progressively reconstructed from this
  spike wave thanks to regularities in the statistics of the coefficients determined
  with natural images. Here, we study mathematically how the quality of information
  transmission carried by this temporal representation varies over time. In particular,
  we study how these regularities can be used to optimize information transmission
  by using a form of temporal cooperation of neurons to code analog values. The original
  model used wavelet transforms that are close to orthogonal. However, the selectivity
  of realistic neurons overlap, and we propose an extension of the previous model
  by adding a spatial cooperation between filters. This model extends the previous
  scheme for arbitrary -and possibly non-orthogonal representations of features in
  the images. In particular, we compared the performance of increasingly over-complete
  representations in the retina. Results show that this algorithm provides an efficient
  spike coding strategy for low-level visual processing which may adapt to the complexity
  of the visual input.
featured: false
categories:
- NeuroAI & Machine Learning
- Theoretical Neuroscience
tags:
- primary-visual-cortex
- sparse-coding
- spiking-neural-networks
publication: '*IEEE Transactions on Neural Networks*'
publication_types:
- article-journal
doi: 10.1109/TNN.2004.833303
links:
- name: HAL
  url: https://hal.science/hal-00110803
- name: URL
  url: https://ieeexplore.ieee.org/document/1333080
- name: arXiv
  url: https://arxiv.org/abs/q-bio/0611002
---
![Header image](perrinet-03-ieee.png)
{{< figure src="v1_tiger.gif" title="*Progressive reconstruction of a static image using spikes in a multi-scale oriented representation.*" alt="Progressive reconstruction of a static image using spikes in a multi-scale oriented representation." >}}
