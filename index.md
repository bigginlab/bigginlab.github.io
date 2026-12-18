---
title: Welcome
---

# Welcome

<img class="bl-banner" src="{{ "images/lab/group-photo.jpg" | relative_url }}" alt="The Biggin Lab group">

We are a computational biochemistry group in the [Department of Biochemistry, University of Oxford](https://www.bioch.ox.ac.uk/).
We use molecular simulation, docking and free-energy methods to understand how proteins move and how small molecules bind to them.

<!-- TODO: add the current group photo as images/lab/group-photo.jpg (wide, roughly 10:3). For the rotating glutamate logo in the header, add images/logo.gif -->

{% include section.html %}

{% capture text %}

Synaptic receptors, transporters, and computational methods for drug design.

{%
  include button.html
  link="research"
  text="Our research"
  icon="fa-solid fa-arrow-right"
  flip=true
  style="bare"
%}

{% endcapture %}

{%
  include feature.html
  image="images/research/feature-research.jpg"
  link="research"
  title="Research"
  text=text
%}

{% capture text %}

WaterDock, Poreanalyser, Noise Estimator, mutationmapper and more.

{%
  include button.html
  link="software"
  text="Software and services"
  icon="fa-solid fa-arrow-right"
  flip=true
  style="bare"
%}

{% endcapture %}

{%
  include feature.html
  image="images/research/feature-software.jpg"
  link="software"
  title="Software"
  flip=true
  text=text
%}

{% capture text %}

Meet the people in the lab, and find out how to join us.

{%
  include button.html
  link="people"
  text="Meet the team"
  icon="fa-solid fa-arrow-right"
  flip=true
  style="bare"
%}

{% endcapture %}

{%
  include feature.html
  image="images/lab/group-photo.jpg"
  link="people"
  title="People"
  text=text
%}

{% include section.html %}

## Latest news

{% include list.html data="posts" component="post-excerpt" filter="" %}
