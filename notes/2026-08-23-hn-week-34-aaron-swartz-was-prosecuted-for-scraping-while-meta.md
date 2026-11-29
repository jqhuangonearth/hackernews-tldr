# HN week 34: Engineering judgment

> **TLDR:** Five high-scoring Hacker News stories for Aug 17 to Aug 23, with the comments that shaped the practical case for and against them.

**Coverage:** 2026-08-17 through 2026-08-23  
**Method:** Ranked by Hacker News points, with comment count as the tie-breaker. Hacker News does not publish comment scores, so comments are ranked by replies.

## What drew attention

### 1. Aaron Swartz was prosecuted for scraping, while Meta does it without consequence

1704 points and 404 comments. [Read the Hacker News discussion](https://news.ycombinator.com/item?id=49379550).

[Read the linked source](https://blog.curiousquail.com/im-upset-again-about-a-co-creator-of-rss-being-prosecuted-for-something-meta-is-doing-with-little-consequence/).

Top comment signal:

- 149 replies. [milkytron's comment](https://news.ycombinator.com/item?id=49379781) starts: "The part that still bothers me so much about the US vs Swartz case is that JSTOR didn't pursue civil litigation against."
- 62 replies. [sillysaurusx's comment](https://news.ycombinator.com/item?id=49380882) starts: "He wasn’t prosecuted for scraping. He trespassed into a room with a router, plugged his laptop into it, downloaded papers as quickly."

### 2. OpenLogi

1635 points and 430 comments. [Read the Hacker News discussion](https://news.ycombinator.com/item?id=49355606).

[Read the linked source](https://openlogi.org/en).

Top comment signal:

- 118 replies. [asdfsa32's comment](https://news.ycombinator.com/item?id=49356516) starts: "For Linux, there is https://github.com/pwr-Solaar/Solaar But on another note, the genai content on the website is just so distracting and such a."
- 58 replies. [frevib's comment](https://news.ycombinator.com/item?id=49358009) starts: "Great effort, thanks for that. But do we still trust the open source software that is created now everything is vibe coded?."

### 3. Everything I own, owned

1453 points and 351 comments. [Read the Hacker News discussion](https://news.ycombinator.com/item?id=49413320).

[Read the linked source](https://schlarp.com/posts/everything-i-own-owned/).

Top comment signal:

- 37 replies. [ndiddy's comment](https://news.ycombinator.com/item?id=49413879) starts: "> My ASUS ROG Swift PG42UQ monitor was actually where I started, because I got annoyed at the pop-up overlay that comes."
- 13 replies. [SillyUsername's comment](https://news.ycombinator.com/item?id=49415282) starts: "I did this but with a dedicated machine for the Silicon Motion sm750 GPU. A budget single HDMI output GPU card for."

### 4. The Amazon tax

1415 points and 705 comments. [Read the Hacker News discussion](https://news.ycombinator.com/item?id=49345263).

[Read the linked source](https://seths.blog/2026/08/the-amazon-tax/).

Top comment signal:

- 134 replies. [delegate's comment](https://news.ycombinator.com/item?id=49347367) starts: "This has been true for years on Amazon and is true for most big services now. Over time the concept of search."
- 96 replies. [abixb's comment](https://news.ycombinator.com/item?id=49346150) starts: "I've slowly shifted all my consumer purchases from Amazon to local shops and other online platforms, including Etsy. I'm now seriously contemplating."

### 5. Kagi added a setting for removing paywalled links from search results

1275 points and 394 comments. [Read the Hacker News discussion](https://news.ycombinator.com/item?id=49388154).

[Read the linked source](https://kagi.com/changelog#11296).

Top comment signal:

- 83 replies. [delis-thumbs-7e's comment](https://news.ycombinator.com/item?id=49388910) starts: "I think this is amazing. Love Kagi. I’m happy to pay for a good search. Nobody speaks about their AI Assistant, but."
- 50 replies. [tempest_'s comment](https://news.ycombinator.com/item?id=49388398) starts: "I've been enjoying Kagi for the last couple years. Even as LLMs slurp up most of the internet and replace search I."

## Summary

The week's attention clustered around engineering judgment, but the comments rewarded evidence over novelty. The useful test is whether a claim survives contact with operating cost, maintenance, and the experience of people who have used the tool or idea for years.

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
