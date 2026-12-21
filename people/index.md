---
title: People
nav:
  order: 2
  tooltip: Members of the lab
redirect_from:
  - /team
---

# Biggin Lab Members

{% comment %}
  Members are shown in the order set by `order:` in each file in _members/
  (PI first, then postdocs, then everyone else). Lower numbers come first.
{% endcomment %}
{% assign people = site.members | sort: "order" %}

<div class="people-grid">
{% for member in people %}
{% include portrait.html lookup=member.slug %}
{% endfor %}
</div>

Interested in working with us? See [Join us]({{ "join-us" | relative_url }}).
