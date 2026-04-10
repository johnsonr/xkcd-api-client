#!/usr/bin/env python3
"""XKCD API client — fetches comic metadata from xkcd.com/info.0.json"""

import json
import urllib.request


XKCD_LATEST_URL = "https://xkcd.com/info.0.json"
XKCD_COMIC_URL  = "https://xkcd.com/{num}/info.0.json"


def fetch_latest() -> dict:
    with urllib.request.urlopen(XKCD_LATEST_URL) as resp:
        return json.loads(resp.read())


def fetch_comic(num: int) -> dict:
    url = XKCD_COMIC_URL.format(num=num)
    with urllib.request.urlopen(url) as resp:
        return json.loads(resp.read())


def print_comic(comic: dict) -> None:
    print(f"#{comic['num']} — {comic['title']}  ({comic['year']}-{comic['month']:>02}-{comic['day']:>02})")
    print(f"Image : {comic['img']}")
    print(f"Alt   : {comic['alt']}")
    if comic.get("transcript"):
        print(f"Transcript:\n{comic['transcript']}")


if __name__ == "__main__":
    comic = fetch_latest()
    print_comic(comic)
