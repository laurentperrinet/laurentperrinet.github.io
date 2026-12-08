---
title: A hierarchical, multi-layer convolutional sparse coding algorithm based on
  predictive coding
date: 2019-01-01
authors:
- Angelo Franciosini
- Victor Boutin
- Laurent U Perrinet
abstract: 'Sparse coding holds the idea that signals can be concisely described as
  a linear mixture of few components (called atoms) picked from a bigger set of primary
  kernels (called dictionary). This framework has long been used to model the strategy
  employed by mammals´ primary visual cortex (V1) to detect low-level features, in
  particular, oriented edges in natural scenes. Differently, predictive coding is
  a prominent tool used to model hierarchical neural dynamics: high-level cortical
  layers predict at best the activity of lower-level ones and this prediction is sent
  back through of a feedback connection between the layers. This defines a recursive
  loop in which prediction error is integrated to the sensory input and fed forward
  to refine the quality of the prediction. We propose a Sparse Deep Predictive Coding
  algorithm (SDPC) that exploits convolutional dictionaries and a feedback information
  flow for meaningful, hierarchical feature learning in static images. The proposed
  architecture allows us to add arbitrary non-linear spatial transformation stages
  between each layer of the hierarchical sparse representations, such as Max-Pooling
  or Spatial Transformer layers. SPDC consists of a dynamical system in the form of
  a convolutional neural network, analogous to the model proposed by Rao and Ballard,
  1999. The state variables are sparse feature maps encoding the input and the feedback
  signals while the parameters of the system are convolutional dictionaries optimized
  through Hebbian learning. We observed that varying the strength of the feedback
  modulates the overall sparsity of low-level representations (lower feedback scales
  correspond to a less sparse activity), but without changing the exponential shape
  of the distribution of the sparse prior. This model could shed light on the role
  of sparsity and feedback modulation in hierarchical feature learning with important
  applications in signal processing (data compression), computer vision (by extending
  it to dynamic scenes) and computational neuroscience, notably by using more complex
  priors like group sparsity to model topological organization in the brain cortex.'
featured: false
categories:
- Computational Neuroscience
- Computer Vision
- NeuroAI & Machine Learning
- Theoretical Neuroscience
- Visual Neuroscience
tags:
- bayesian-modelling
- predictive-coding
- primary-visual-cortex
- sparse-coding
projects:
- doc-2-amu
- mesocentre
- phd-icn
publication: '*NeuroFrance 2019, International Conference from the Société des Neurosciences,
  Marseille, France*'
publication_types:
- paper-conference
links:
- name: URL
  url: https://www.professionalabstracts.com/nf2019/iplanner/#/presentation/790
grants:
- doc-2-amu
- mesocentre
- phd-icn
---
* see a follow-up in: {{< cite page="/publication/boutin-franciosini-chavane-ruffier-perrinet-20" view="4" >}}
* more about the role of top-down connections: {{< cite page="/publication/boutin-franciosini-ruffier-perrinet-20-feedback" view="4" >}}
