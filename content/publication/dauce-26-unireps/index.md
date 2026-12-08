---
title: Sparse Scene Encoding with Foveated View Set Transformers
date: 2026-12-06
authors:
- Emmanuel Daucé
- Laurent U Perrinet
abstract: 'Standard self-supervised visual encoders produce global feature vectors
  that are rich in semantics but largely devoid of spatial content: shifted views
  of the same scene are trained to yield near-identical representations, erasing the
  very information needed to recover their relative position. This paper studies self-supervised
  representations learned from foveated visual inputs, where high resolution is restricted
  to the center of each view. We show that combining a forward model, predicting the
  representation of a target view from the current view and a motor command, with
  an inverse model, recovering that command from a pair of representations, is enough
  to force latent representations to re-integrate spatial content. The resulting description
  is equivariant rather than invariant, without requiring any explicit geometric constraint
  on the embedding space. Crucially, this spatial content can be inserted into a pretrained
  encoder through fine-tuning alone, while label information is largely preserved
  throughout the procedure. This spatial content supports powerful predictive mechanisms:
  a target feature vector, or "query", can be used to direct attention toward specific
  regions of a scene, effectively building a predictive, content-addressable map from
  a single view. We further propose representing a scene not as a dense grid of descriptors,
  but as a sparse set of view vectors: the [CLS] tokens of the views visited by successive
  saccades. This view set is cheap to store, requiring only a handful of vectors per
  scene, which makes it a natural candidate both for embedded systems operating under
  tight memory constraints and for the compressed encoding of past saccades presumably
  maintained by biological visual systems.'
categories:
- Computer Vision
- NeuroAI & Machine Learning
- Visual Neuroscience
tags:
- deep-learning
- eye-movements
- foveated-vision
- log-polar-mapping
- retinotopy
publication: '*UNIREPS 2026 Workshop*'
publication_types:
- paper-conference
doi: 10.48550/arXiv.2612.09752
links:
- name: Openreview
  url: https://openreview.net/forum?id=jxsC1v8mui
- name: URL
  url: https://laurentperrinet.github.io/publication/dauce-26-unireps
- name: arXiv
  url: http://arxiv.org/abs/2612.09752
---
* This work builds on the dual foveal-peripheral model of saccade selection: {{< cite page="/publication/dauce-20" view="4" >}}
* See also how foveated retinotopy improves classification and localization in CNNs: {{< cite page="/publication/jeremie-25" view="4" >}}
