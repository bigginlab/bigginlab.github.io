---
title: Seminars
nav:
  order: 6
  tooltip: Upcoming Biochemistry seminars
---

# Seminars

Upcoming events in the Department of Biochemistry, from [Oxford Events](https://events.ox.ac.uk/events/search?keywords=&start=&end=&venues=&series=&departments=Biochemistry+%28Department%29&formats=&speakers=&audiences=&statuses=&hosts=&event_types=). This list updates automatically every day.

{% assign seminars = site.data.seminars %}
{% if seminars and seminars.size > 0 %}
<div class="bl-seminars">
{% for event in seminars %}
  <div class="bl-seminar">
    <h3><a href="{{ event.url }}" target="_blank" rel="noopener">{{ event.title }}</a></h3>
    {% if event.date %}<p class="bl-seminar-date">{{ event.date }}</p>{% endif %}
    {% if event.speakers %}<p><strong>Speaker:</strong> {{ event.speakers }}</p>{% endif %}
    {% if event.venue %}<p><strong>Venue:</strong> {{ event.venue }}</p>{% endif %}
    <p class="bl-seminar-meta">
      {% if event.series %}{{ event.series }}{% endif %}
      {% if event.series and event.format %} · {% endif %}
      {% if event.format %}{{ event.format }}{% endif %}
      {% if event.ical %} · <a href="{{ event.ical }}">Add to calendar</a>{% endif %}
    </p>
  </div>
{% endfor %}
</div>
{% else %}
The seminar list hasn't loaded yet. See the [full list on Oxford Events](https://events.ox.ac.uk/events/search?keywords=&start=&end=&venues=&series=&departments=Biochemistry+%28Department%29&formats=&speakers=&audiences=&statuses=&hosts=&event_types=).
{% endif %}
