# HN week 46: Ai

> **TLDR:** Five high-scoring Hacker News stories for Nov 9 to Nov 15, with the comments that shaped the practical case for and against them.

**Coverage:** 2026-11-09 through 2026-11-15  
**Method:** Ranked by Hacker News points, with comment count as the tie-breaker. Hacker News does not publish comment scores, so comments are ranked by replies.

## What drew attention

### 1. Jensen Huang resigns

4060 points and 3493 comments. [Read the Hacker News discussion](https://news.ycombinator.com/item?id=50467087).

[Read the linked source](https://apnews.com/article/nvidia-megaspeed-china-singapore-huang-5403f152a601cf82ce939f1d24fffa0f).

Top comment signal:

- 929 replies. [duplessitous's comment](https://news.ycombinator.com/item?id=50467199) starts: "I hope people understand that the affairs are not the reason he is being fired - NVIDIA has supposedly been skirting the."
- 241 replies. [kphorn's comment](https://news.ycombinator.com/item?id=50467672) starts: "Jensen has created more shareholder value than nearly any human on earth. Significantly more than Elon, with the key distinction that Jensen."

### 2. SpaceX catches the Starship to end Flight 15

1767 points and 1500 comments. [Read the Hacker News discussion](https://news.ycombinator.com/item?id=50500963).

[Read the linked source](https://www.spacex.com/launches/starship-flight-15).

Top comment signal:

- 402 replies. [GMoromisato's comment](https://news.ycombinator.com/item?id=50502268) starts: "Starship is, essentially, Space Shuttle done right: fully reusable booster without solid boosters (avoids Challenger disaster) and orbiter stacked on top instead."
- 214 replies. [small_model's comment](https://news.ycombinator.com/item?id=50501743) starts: "If the heat shield holds up then this changes everything. Next step is double catch and re-flying the same ships and catching."

### 3. FAA issues national ground stop – lifted 4.5 hours later

1657 points and 1284 comments. [Read the Hacker News discussion](https://news.ycombinator.com/item?id=50489641).

[Read the linked source](https://www.nbcnews.com/news/us-news/faa-orders-nationwide-ground-stop-departing-flights-reasons-safety-rcna609247).

Top comment signal:

- 197 replies. [fooey's comment](https://news.ycombinator.com/item?id=50491855) starts: "starting to see some explanations for what's going on https://www.wsj.com/us-news/faa-temporarily-halts-flights-ac... > The outage appears to be affecting a telecommunications network overseen by."
- 86 replies. [isatty's comment](https://news.ycombinator.com/item?id=50492746) starts: "Do we have any indication of what went wrong? The incident report will be very interesting.."

### 4. Tim Peters has died

1446 points and 208 comments. [Read the Hacker News discussion](https://news.ycombinator.com/item?id=50450488).

[Read the linked source](https://discuss.python.org/t/in-memoriam-tim-peters-1952-2026/110028).

Top comment signal:

- 74 replies. [w-m's comment](https://news.ycombinator.com/item?id=50451437) starts: "$ python -c "import this" The Zen of Python, by Tim Peters Beautiful is better than ugly. Explicit is better than implicit.."
- 29 replies. [bonoboTP's comment](https://news.ycombinator.com/item?id=50456800) starts: "Nice obituary, would have been cool if Guido had stood up for him when he was witch hunted by Python leadership...."

### 5. Foldable Flight: The Best Paper Airplanes

1301 points and 169 comments. [Read the Hacker News discussion](https://news.ycombinator.com/item?id=50424581).

[Read the linked source](https://www.foldableflight.com).

Top comment signal:

- 31 replies. [literallyanythi's comment](https://news.ycombinator.com/item?id=50426720) starts: "Scrolled down the page, saw this "Very Easy" 1 minute plane https://www.foldableflight.com/planes/mystic Started watching the video not planning on actually making it,."
- 17 replies. [intrasight's comment](https://news.ycombinator.com/item?id=50425493) starts: "I have a story to share. In 1978 as a preteen, my mother made me take piano lessons. God bless her for."

## Summary

The week's attention clustered around ai, but the comments rewarded evidence over novelty. The useful test is whether a claim survives contact with operating cost, maintenance, and the experience of people who have used the tool or idea for years.

## Afterthought

High scores measure attention, not correctness. The strongest comments are valuable because they name the constraint that a post leaves implicit. Treat the post as a proposal and the comment thread as an adversarial review before you adopt its conclusion.

## An idea worth testing

### Problem statement

How might we turn fast-moving technical discussions into a small weekly decision record that a builder can use later?

### Recommended direction

Keep a five-story reading note with links to the source and the dissent that changes the decision. Write one concrete conclusion for each week. Do not try to predict the market or score every comment.

### Assumptions to validate

- [ ] Readers return to a short decision record more often than to a saved-link list. Test this by revisiting five notes after a month.
- [ ] The most discussed comments contain useful constraints. Compare them with a random comment sample.
- [ ] Five stories leave enough room for judgment. Track whether a sixth story repeatedly feels necessary.

### Minimum scope

One Markdown file per week. Include the original discussion, one linked source when available, two high-scoring comments per story, a summary, and an afterthought.

### Not doing

- A universal ranking system. Hacker News already provides the attention signal.
- A full transcript of comments. The links preserve the primary record.
- A recommendation for every story. A good note can end with uncertainty.

## References

- [Hacker News front page](https://news.ycombinator.com/)
- [Hacker News Algolia API](https://hn.algolia.com/api)
