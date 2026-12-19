---
title: People
nav:
  order: 2
  tooltip: Members of the lab
redirect_from:
  - /team
---

# Biggin Lab Members

<div class="people-grid">
{% include list.html data="members" component="portrait" filter="role == 'principal-investigator'" %}
{% include list.html data="members" component="portrait" filter="role == 'postdoc' or role == 'dphil' or role == 'graduate' or role == 'undergrad' or role == 'programmer'" %}
</div>

Interested in working with us? See [Join us]({{ "join-us" | relative_url }}).

<!-- TODO: the old People page had a second page of members, and no alumni list. Add anyone missing as a file in _members/ -->
