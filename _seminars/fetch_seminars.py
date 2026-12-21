"""
Fetch upcoming Department of Biochemistry events from Oxford Events
(events.ox.ac.uk) and save them to _data/seminars.yaml for the Seminars page.

Run by .github/workflows/update-seminars.yaml once a day.
If nothing can be fetched or parsed, the existing file is left untouched.
"""

import re
import sys
from pathlib import Path
from urllib.parse import urljoin

import requests
import yaml
from bs4 import BeautifulSoup

SEARCH_URL = (
    "https://events.ox.ac.uk/events/search?keywords=&start=&end=&venues=&series="
    "&departments=Biochemistry+%28Department%29&formats=&speakers=&audiences="
    "&statuses=&hosts=&event_types="
)
OUTPUT = Path(__file__).resolve().parent.parent / "_data" / "seminars.yaml"
MAX_PAGES = 10
HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/124.0 Safari/537.36 (Biggin Lab website seminar feed)"
    ),
    "Accept": "text/html,application/xhtml+xml",
}

# labels shown on each event, mapped to the field names we store
LABELS = {
    "speaker(s)": "speakers",
    "speaker": "speakers",
    "speakers": "speakers",
    "venue": "venue",
    "series": "series",
    "term": "term",
    "host": "host",
    "hosts": "host",
    "organiser": "organiser",
    "organisers": "organiser",
    "format": "format",
    "status": "status",
}


def clean(text):
    return re.sub(r"\s+", " ", text or "").strip()


def parse_page(html, base):
    soup = BeautifulSoup(html, "html.parser")
    events = []
    seen = set()

    for heading in soup.find_all(["h2", "h3"]):
        link = heading.find("a", href=re.compile(r"/oxford_event/"))
        if not link:
            continue
        url = urljoin(base, link["href"])
        if url in seen:
            continue
        seen.add(url)

        event = {"title": clean(link.get_text()), "url": url}
        box = heading.parent

        for p in box.find_all("p"):
            text = clean(p.get_text(" "))
            strong = p.find("strong")
            label = clean(strong.get_text()).rstrip(":").lower() if strong else ""

            if label in LABELS:
                value = clean(text[len(clean(strong.get_text())):])
                event[LABELS[label]] = value
            elif strong and "date" not in event:
                # the first un-labelled bold line is the date and time
                event["date"] = clean(strong.get_text())

            # "Audience: ...  Format: In Person  Event type: ..." line
            m = re.search(r"Format:\s*(.+?)(?:\s+Event type:|$)", text)
            if m and "format" not in event:
                event["format"] = clean(m.group(1))

        ical = box.find("a", href=re.compile(r"oxford_event_ical"))
        if ical:
            event["ical"] = urljoin(base, ical["href"])

        if "venue" in event:
            # drop the street address after the room name
            event["venue"] = re.split(r"\s+off\s+|\s*,\s*Oxford\b", event["venue"])[0].strip(" ,")

        events.append(event)

    next_link = soup.find("a", rel="next") or soup.find(
        "a", string=re.compile(r"^\s*(Next|›|»)\s*$")
    )
    next_url = urljoin(base, next_link["href"]) if next_link and next_link.get("href") else None
    return events, next_url


def main():
    url, events, pages = SEARCH_URL, [], 0
    try:
        while url and pages < MAX_PAGES:
            response = requests.get(url, headers=HEADERS, timeout=30)
            response.raise_for_status()
            page_events, url = parse_page(response.text, response.url)
            events += page_events
            pages += 1
    except Exception as error:
        print(f"Could not fetch Oxford Events: {error}")
        print("Keeping the existing _data/seminars.yaml.")
        return 1

    if not events:
        print("No events found on the page (the page layout may have changed).")
        print("Keeping the existing _data/seminars.yaml.")
        return 1

    header = (
        "# Generated automatically from Oxford Events by _seminars/fetch_seminars.py.\n"
        "# Do not edit by hand: changes are overwritten daily.\n"
    )
    OUTPUT.write_text(header + yaml.safe_dump(events, sort_keys=False, allow_unicode=True))
    print(f"Saved {len(events)} events to {OUTPUT}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
