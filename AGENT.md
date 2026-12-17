# Guide for reading Hacker News with an agent

This guide describes how to reproduce the reading notes in this repository. The audience is people who want to follow Hacker News without reading every story and comment thread themselves. Write short, useful explanations that stand on their own and link to the evidence.

## Choose a reading window

Use the reader's local time zone. The usual schedule is Tuesday, Thursday, and Saturday:

- Tuesday: Sunday through Tuesday.
- Thursday: Wednesday and Thursday.
- Saturday: Friday and Saturday.

Inspect the coverage dates and cutoff times in existing notes first. Pick up any unchecked time since the last successful run, including the rest of a day after an earlier run. Record the precise cutoff and time zone so a later run can cover the remainder. Avoid repeating a story already summarized, unless a material update warrants a follow-up.

Select one to five popular stories across the unchecked window. Check the [Hacker News front page](https://news.ycombinator.com/) and its past pages, or query the [Hacker News Algolia API](https://hn.algolia.com/api). Use points, discussion activity, and editorial judgment. Record the method and cutoff. Popularity changes over time and does not establish accuracy. Past front-page rankings are snapshots, not necessarily a definitive ranking of every story submitted that day.

If backfilling a calendar week, select five popular stories submitted during that week when enough are available. State the dates, time zone, selection method, and any limitations. The existing historical source lists need editorial review; do not treat them as finished summaries.

## Read and evaluate each story

1. Read the linked work and the Hacker News discussion. For an Ask HN or text post, read the post itself.
2. Read several prominent comments, including relevant criticism or a different perspective. Hacker News does not expose individual comment vote totals through its public API. Thread order and reply counts are imperfect indicators of prominence; identify the method rather than presenting replies as votes.
3. Check important factual claims against the primary source when possible. Distinguish reporting, allegations, forecasts, and personal opinions. If a source is inaccessible, say what you could and could not verify.
4. Note relevant context, trade-offs, unanswered questions, and your own conclusion. Do not assume that the most popular comment is correct.

Do not fabricate having read a source, imply that a headline is verified, or present clipped comment excerpts as a discussion summary. Avoid long quotations. Link directly to the original source, the Hacker News thread, and any other material actually consulted.

## Write the note

Create one Markdown file per reading window in `weekly-tldr/`, named `YYYY-MM-DD-unique-name.md`, where the date is the end of the window. Use a descriptive, unique slug and do not overwrite an existing file. Write in plain, friendly language for readers short on time. Avoid jargon where a familiar word works; explain technical terms when needed.

Give the file one title and state the window, time zone, cutoff, and selection method. For every selected story, include:

- A descriptive heading.
- Its own **TL;DR** explaining what happened or what the source argues, why it matters, and important limitations.
- A link to the Hacker News discussion and to the original work when available.
- A short account of useful comment perspectives, attributed when relevant.

Do not add an overall weekly TL;DR. After the stories, write a concise summary and afterthought grounded in the evidence, clearly identifying your own opinion. Then develop one idea prompted by the reading: state the problem, recommend a direction, identify assumptions and how to test them, define a minimum scope, and list what you would not do and why. The idea should address the actual stories rather than repeat a generic template.

The requested local idea-refine and technical-writing skills may be used when installed. They are not dependencies of this project. Apply their core practices here: explore alternatives, challenge assumptions, make trade-offs explicit, and write clear sentences with specific claims. Do not require another contributor to have the original author's filesystem paths or tools.

## Review and publish

Before finishing, verify that every story has a substantive TL;DR and working, relevant links. Check that claims match the sources, comments are fairly characterized, the cutoff is accurate, and the file does not duplicate or overwrite an existing note. Mark uncertainty and inaccessible sources explicitly. Review for sensitive information before any publication.

Commit and push only when the repository owner has authorized it. For the original routine, the weekly push follows the Saturday run. Other users can set their own schedule and Git remote. After each run, provide a clickable link to the new note: use its local file path before publication and the verified repository link after a successful push. Report failures instead of claiming completion.
