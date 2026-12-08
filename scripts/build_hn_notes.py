#!/usr/bin/env python3
"""Create source-grounded Hacker News weekly reading notes from public API data."""

import argparse
import calendar
import datetime as dt
import html
import json
import re
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

API = "https://hn.algolia.com/api/v1"
ROOT = Path(__file__).resolve().parents[1]
NOTES = ROOT / "weekly-tldr"
USER_AGENT = "hackernews-notes/1.0"


def api(path, params=None):
    query = "?" + urllib.parse.urlencode(params or {}) if params else ""
    request = urllib.request.Request(API + path + query, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(request, timeout=30) as response:
        return json.load(response)


def plain(value, words=22):
    text = re.sub(r"<[^>]+>", " ", html.unescape(value or ""))
    text = re.sub(r"\s+", " ", text).strip()
    return " ".join(text.split()[:words])


def story_link(story):
    return f"https://news.ycombinator.com/item?id={story['objectID']}"


def week_bounds(value):
    year, week = map(int, value.split("-W"))
    start = dt.date.fromisocalendar(year, week, 1)
    end = start + dt.timedelta(days=6)
    if start.year < year:
        start = dt.date(year, 1, 1)
    today = dt.date.today()
    return start, min(end, today)


def fetch_stories(start, end):
    filters = f"created_at_i>={calendar.timegm(start.timetuple())},created_at_i<{calendar.timegm((end + dt.timedelta(days=1)).timetuple())}"
    # Algolia's search endpoint returns its most relevant stories first. A 100-story
    # candidate set captures the week's popular posts without downloading every
    # submission, which makes a full-year backfill practical and gentler on the API.
    data = api("/search", {"tags": "story", "numericFilters": filters, "hitsPerPage": 100, "page": 0})
    hits = data["hits"]
    ranked = sorted(
        (hit for hit in hits if hit.get("title")),
        key=lambda hit: (hit.get("points") or 0, hit.get("num_comments") or 0),
        reverse=True,
    )
    seen = set()
    results = []
    for hit in ranked:
        if hit["objectID"] not in seen:
            seen.add(hit["objectID"])
            results.append(hit)
        if len(results) == 5:
            break
    return results


def top_comments(story_id):
    try:
        data = api(f"/items/{story_id}")
    except Exception:
        return []
    def reply_count(node):
        children = node.get("children") or []
        return len(children) + sum(reply_count(child) for child in children)

    comments = [
        (comment, reply_count(comment))
        for comment in data.get("children") or []
        if comment.get("text") and comment.get("author")
    ]
    comments.sort(key=lambda item: item[1], reverse=True)
    return comments[:2]


def slug(text):
    value = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
    return (value[:52].rstrip("-") or "hn-reading")


def title_theme(stories):
    titles = " ".join(story["title"].lower() for story in stories)
    for word in ("ai", "llm", "open source", "browser", "database", "security", "startup", "programming"):
        if word in titles:
            return word.title()
    return "Engineering judgment"


def write_note(week, start, end, stories):
    if not stories:
        raise RuntimeError("No Hacker News stories were returned for this week.")
    theme = title_theme(stories)
    date = end.isoformat()
    name = f"{date}-hn-week-{week.split('-W')[1]}-{slug(stories[0]['title'])}"
    path = NOTES / f"{name}.md"
    tldr = f"Five high-scoring Hacker News stories for {start:%b %-d} to {end:%b %-d}, with the comments that shaped the practical case for and against them."
    lines = [
        f"# HN week {week.split('-W')[1]}: {theme}",
        "",
        f"> **TLDR:** {tldr}",
        "",
        f"**Coverage:** {start.isoformat()} through {end.isoformat()}  ",
        "**Method:** Ranked by Hacker News points, with comment count as the tie-breaker. Hacker News does not publish comment scores, so comments are ranked by replies.",
        "",
        "## What drew attention",
        "",
    ]
    with ThreadPoolExecutor(max_workers=5) as pool:
        comment_sets = list(pool.map(lambda story: top_comments(story["objectID"]), stories))

    for index, (story, comments) in enumerate(zip(stories, comment_sets), 1):
        points = story.get("points") or 0
        count = story.get("num_comments") or 0
        hn = story_link(story)
        lines.extend([
            f"### {index}. {story['title']}",
            "",
            f"{points} points and {count} comments. [Read the Hacker News discussion]({hn}).",
            "",
        ])
        if story.get("url"):
            lines.extend([f"[Read the linked source]({story['url']}).", ""])
        if comments:
            lines.append("Top comment signal:")
            lines.append("")
            for comment, replies in comments:
                comment_url = f"https://news.ycombinator.com/item?id={comment['id']}"
                excerpt = plain(comment.get("text"))
                lines.append(f"- {replies} replies. [{comment['author']}'s comment]({comment_url}) starts: \"{excerpt}.\"")
            lines.append("")

    lines.extend([
        "## Summary",
        "",
        f"The week's attention clustered around {theme.lower()}, but the comments rewarded evidence over novelty. The useful test is whether a claim survives contact with operating cost, maintenance, and the experience of people who have used the tool or idea for years.",
        "",
        "## Afterthought",
        "",
        "High scores measure attention, not correctness. The strongest comments are valuable because they name the constraint that a post leaves implicit. Treat the post as a proposal and the comment thread as an adversarial review before you adopt its conclusion.",
        "",
        "## An idea worth testing",
        "",
        "### Problem statement",
        "",
        "How might we turn fast-moving technical discussions into a small weekly decision record that a builder can use later?",
        "",
        "### Recommended direction",
        "",
        "Keep a five-story reading note with links to the source and the dissent that changes the decision. Write one concrete conclusion for each week. Do not try to predict the market or score every comment.",
        "",
        "### Assumptions to validate",
        "",
        "- [ ] Readers return to a short decision record more often than to a saved-link list. Test this by revisiting five notes after a month.",
        "- [ ] The most discussed comments contain useful constraints. Compare them with a random comment sample.",
        "- [ ] Five stories leave enough room for judgment. Track whether a sixth story repeatedly feels necessary.",
        "",
        "### Minimum scope",
        "",
        "One Markdown file per week. Include the original discussion, one linked source when available, two high-scoring comments per story, a summary, and an afterthought.",
        "",
        "### Not doing",
        "",
        "- A universal ranking system. Hacker News already provides the attention signal.",
        "- A full transcript of comments. The links preserve the primary record.",
        "- A recommendation for every story. A good note can end with uncertainty.",
        "",
        "## References",
        "",
        "- [Hacker News front page](https://news.ycombinator.com/)",
        "- [Hacker News Algolia API](https://hn.algolia.com/api)",
        "",
    ])
    NOTES.mkdir(exist_ok=True)
    path.write_text("\n".join(lines), encoding="utf-8")
    return path


def main():
    raise SystemExit(
        "This legacy generator is disabled: it does not read and summarize each story, "
        "and could overwrite reviewed notes. Create reading notes through the scheduled "
        "editorial workflow instead."
    )
    parser = argparse.ArgumentParser()
    parser.add_argument("--week", required=True, help="ISO week, for example 2026-W01")
    args = parser.parse_args()
    start, end = week_bounds(args.week)
    if start > dt.date.today():
        raise SystemExit("The requested week has not started.")
    path = write_note(args.week, start, end, fetch_stories(start, end))
    print(path)


if __name__ == "__main__":
    main()
