# HN week 01: Engineering judgment

> **TLDR:** Five high-scoring Hacker News stories for Jan 1 to Jan 4, with the comments that shaped the practical case for and against them.

**Coverage:** 2026-01-01 through 2026-01-04  
**Method:** Ranked by Hacker News points, with comment count as the tie-breaker. Hacker News does not publish comment scores, so comments are ranked by replies.

## What drew attention

### 1. Trump says Venezuela’s Maduro captured after strikes

1771 points and 4689 comments. [Read the Hacker News discussion](https://news.ycombinator.com/item?id=46473348).

[Read the linked source](https://www.reuters.com/world/americas/loud-noises-heard-venezuela-capital-southern-area-without-electricity-2026-01-03/).

Top comment signal:

- 716 replies. [jacquesm's comment](https://news.ycombinator.com/item?id=46476197) starts: "It's funny how many people already see this as a book that is opened and closed on the same day. That's not."
- 632 replies. [guax's comment](https://news.ycombinator.com/item?id=46478426) starts: "A lot of Venezuelans are happy about it. Maduro is not good for Venezuela. The US should not be the decider of."

### 2. Lessons from 14 years at Google

1678 points and 687 comments. [Read the Hacker News discussion](https://news.ycombinator.com/item?id=46488819).

[Read the linked source](https://addyosmani.com/blog/21-lessons/).

Top comment signal:

- 178 replies. [trescenzi's comment](https://news.ycombinator.com/item?id=46489702) starts: "> At scale, even your bugs have users. First place I worked right out of college had a big training seminar for."
- 137 replies. [hansmayer's comment](https://news.ycombinator.com/item?id=46490497) starts: "Not looking to dismiss the authors long tenure at a major tech company like Google, but the first point kind of stuck."

### 3. Total monthly number of StackOverflow questions over time

1550 points and 999 comments. [Read the Hacker News discussion](https://news.ycombinator.com/item?id=46482345).

[Read the linked source](https://data.stackexchange.com/stackoverflow/query/1926661#graph).

Top comment signal:

- 279 replies. [johnfn's comment](https://news.ycombinator.com/item?id=46483491) starts: "Some comments: - This is a really remarkable graph. I just didn't realize how thoroughly it was over for SO. It stuns."
- 157 replies. [porcoda's comment](https://news.ycombinator.com/item?id=46482640) starts: "Not a big surprise once LLMs came along: stack overflow developed some pretty unpleasant traits over time. Everything from legitimate questions being."

### 4. Linux is good now

1194 points and 1000 comments. [Read the Hacker News discussion](https://news.ycombinator.com/item?id=46457770).

[Read the linked source](https://www.pcgamer.com/software/linux/im-brave-enough-to-say-it-linux-is-good-now-and-if-you-want-to-feel-like-you-actually-own-your-pc-make-2026-the-year-of-linux-on-your-desktop/).

Top comment signal:

- 238 replies. [PaulKeeble's comment](https://news.ycombinator.com/item?id=46457940) starts: "I think its interesting that mainstream PC gaming press is now talking about Linux. We have the benchmark Youtube channels doing some."
- 135 replies. [kentonv's comment](https://news.ycombinator.com/item?id=46459091) starts: "I switched all the machines at https://lanparty.house over to Linux a couple months ago. So far, we've experienced noticeably fewer problems on."

### 5. Publish on your own site, syndicate elsewhere

1078 points and 248 comments. [Read the Hacker News discussion](https://news.ycombinator.com/item?id=46468600).

[Read the linked source](https://indieweb.org/POSSE#).

Top comment signal:

- 59 replies. [susam's comment](https://news.ycombinator.com/item?id=46469710) starts: "Also, don't forget to set up an RSS or Atom feed for your website. Contrary to the recurring claim that RSS is."
- 21 replies. [hoherd's comment](https://news.ycombinator.com/item?id=46470528) starts: "One of the biggest steps down in Facebook history was their removal of RSS syndication. There was a time in the past."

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
