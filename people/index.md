---
title: People
nav:
  order: 2
  tooltip: Members of the lab
redirect_from:
  - /team
---

# {% include icon.html icon="fa-solid fa-users" %}People

{% include section.html %}

{% include list.html data="members" component="portrait" filter="role == 'principal-investigator'" %}

## Postdoctoral researchers

{% include list.html data="members" component="portrait" filter="role == 'postdoc'" %}

## Graduate students

{% include list.html data="members" component="portrait" filter="role == 'dphil' or role == 'graduate'" %}

{% include section.html %}

Interested in working with us? See [Join us]({{ "join-us" | relative_url }}).

<!-- TODO: the old People page had a second page of members, and no alumni list. Add anyone missing as a file in _members/ -->
