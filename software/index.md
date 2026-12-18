---
title: Software
nav:
  order: 4
  tooltip: Software and services
redirect_from:
  - /projects
  - /software-and-services
---

# {% include icon.html icon="fa-solid fa-wrench" %}Software and Services

Tools and web services developed in the lab. Most of our code is on [GitHub](https://github.com/bigginlab).

{%
  include button.html
  type="github"
  text="bigginlab on GitHub"
  link="bigginlab"
%}

{% include section.html %}

## Web services

{% include list.html component="card" data="projects" filter="group == 'featured'" %}

{% include section.html %}

## Software

{% include list.html component="card" data="projects" filter="!group" style="small" %}
