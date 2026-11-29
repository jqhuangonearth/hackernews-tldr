# HN week 26: Engineering judgment

> **TLDR:** Five high-scoring Hacker News stories for Jun 22 to Jun 28, with the comments that shaped the practical case for and against them.

**Coverage:** 2026-06-22 through 2026-06-28  
**Method:** Ranked by Hacker News points, with comment count as the tie-breaker. Hacker News does not publish comment scores, so comments are ranked by replies.

## What drew attention

### 1. Steam Machine launches today

1922 points and 1736 comments. [Read the Hacker News discussion](https://news.ycombinator.com/item?id=48632884).

[Read the linked source](https://store.steampowered.com/news/group/45479024/view/685257114654870245).

Top comment signal:

- 373 replies. [sailingparrot's comment](https://news.ycombinator.com/item?id=48633271) starts: "> Why a randomized reservation order? [...] we wanted to create a system that would be less frustrating and more fair for."
- 144 replies. [radium3d's comment](https://news.ycombinator.com/item?id=48633316) starts: "I imagine Valve Software wanted to release the Steam Machine for $549-$699. The great RAM hoarding of 2025-2026 killed this product on."

### 2. An entire Herculaneum scroll has been read for the first time

1714 points and 369 comments. [Read the Hacker News discussion](https://news.ycombinator.com/item?id=48675179).

[Read the linked source](https://scrollprize.org/firstscroll).

Top comment signal:

- 141 replies. [verditelabs's comment](https://news.ycombinator.com/item?id=48675184) starts: "I am on the vesuvius challenge team that did the segmentation, unwrapping, and ink detection, so feel free to ask any questions.."
- 66 replies. [codeulike's comment](https://news.ycombinator.com/item?id=48679532) starts: "Lets reflect on Aristocreon, in about 200 BC, putting their thoughts down on a scroll. They would be aware that the scroll."

### 3. Om Malik has died

1353 points and 171 comments. [Read the Hacker News discussion](https://news.ycombinator.com/item?id=48678852).

[Read the linked source](https://om.co/2026/06/24/1966-2026/).

Top comment signal:

- 31 replies. [cobbzilla's comment](https://news.ycombinator.com/item?id=48679995) starts: "GigaOM was truly awesome at its best. Om was a special guy, I met him a few times during my years in."
- 8 replies. [jmsflknr's comment](https://news.ycombinator.com/item?id=48682399) starts: "About 11 years ago, I cold-emailed Om for his guidance. I was an absolute nobody, living thousands of miles away. Not only."

### 4. U.S. government will decide who gets to use GPT-5.6

1184 points and 1240 comments. [Read the Hacker News discussion](https://news.ycombinator.com/item?id=48690101).

[Read the linked source](https://www.washingtonpost.com/technology/2026/06/26/openai-says-us-government-will-vet-users-its-latest-ai-model/).

Top comment signal:

- 287 replies. [razighter777's comment](https://news.ycombinator.com/item?id=48689189) starts: "I hope this doesn't become the new norm where government becomes the bottleneck for innovation in the AI space. It's worrying that."
- 203 replies. [jmward01's comment](https://news.ycombinator.com/item?id=48692227) starts: "This is regulatory capture in action. This will make it hard/impossible for new vendors to come into the market and only established."

### 5. The 'papers, please' era of the internet will decimate your privacy

1152 points and 623 comments. [Read the Hacker News discussion](https://news.ycombinator.com/item?id=48679608).

[Read the linked source](https://expression.fire.org/p/the-papers-please-era-of-the-internet).

Top comment signal:

- 224 replies. [j2kun's comment](https://news.ycombinator.com/item?id=48680202) starts: "There are at least some technological solutions here, such as anonymous credentials. [1] Modern versions of this technique allow one to associate."
- 35 replies. [kulahan's comment](https://news.ycombinator.com/item?id=48680215) starts: "I can’t think of a better solution to the issue of children being so aggressively harmed by the internet. That doesn’t remove."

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
