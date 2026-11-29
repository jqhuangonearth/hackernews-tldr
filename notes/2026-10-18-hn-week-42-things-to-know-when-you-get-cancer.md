# HN week 42: Engineering judgment

> **TLDR:** Five high-scoring Hacker News stories for Oct 12 to Oct 18, with the comments that shaped the practical case for and against them.

**Coverage:** 2026-10-12 through 2026-10-18  
**Method:** Ranked by Hacker News points, with comment count as the tie-breaker. Hacker News does not publish comment scores, so comments are ranked by replies.

## What drew attention

### 1. Things to know when you get cancer

1978 points and 479 comments. [Read the Hacker News discussion](https://news.ycombinator.com/item?id=50093568).

[Read the linked source](https://jjmaxwell4.com/writing/things-to-know-when-you-get-cancer/).

Top comment signal:

- 98 replies. [stochastician's comment](https://news.ycombinator.com/item?id=50094930) starts: "The second opinion advice is great, and what I tell everyone I know who gets cancer. My mom was diagnosed with stage."
- 63 replies. [keithwarren's comment](https://news.ycombinator.com/item?id=50099106) starts: "My wife was diagnosed in February with stage 4 invasive lobular breast cancer, peritoneal carcinomatosis with complete bowel obstruction. Surgeons gave her."

### 2. Tesla Roadster

1645 points and 3162 comments. [Read the Hacker News discussion](https://news.ycombinator.com/item?id=50112657).

[Read the linked source](https://www.tesla.com/roadster).

Top comment signal:

- 611 replies. [synapsomorphy's comment](https://news.ycombinator.com/item?id=50112892) starts: "Ok, so it actually flies. That was unexpected. It's an incredible engineering achievement to build in massive fans and rocket engines into."
- 210 replies. [nunez's comment](https://news.ycombinator.com/item?id=50121486) starts: "I definitely have my issues with Tesla and Elon but this was one of the coolest demos I have ever seen in."

### 3. Gemini 4 Argon

1467 points and 1047 comments. [Read the Hacker News discussion](https://news.ycombinator.com/item?id=50073879).

[Read the linked source](https://deepmind.google/models/gemini/).

Top comment signal:

- 145 replies. [simonw's comment](https://news.ycombinator.com/item?id=50074156) starts: "Unsurprisingly, the pelicans are excellent. Google are the only lab who have publicly shared that they have specifically trained for SVG output."
- 117 replies. [svara's comment](https://news.ycombinator.com/item?id=50077620) starts: "I haven't tried it for coding yet, but I ran a couple of my recent curiosity driven queries from Claude (mostly used."

### 4. Claude reveals ECDSA curve origins

1066 points and 391 comments. [Read the Hacker News discussion](https://news.ycombinator.com/item?id=50122800).

[Read the linked source](https://www.anthropic.com/research/ecdsa-curve-origins).

Top comment signal:

- 109 replies. [slowin's comment](https://news.ycombinator.com/item?id=50123075) starts: "This neat and all but I think there's a bigger issue here. Anthropic (and whoever Anthropic wants) can do this kind of."
- 48 replies. [fidotron's comment](https://news.ycombinator.com/item?id=50123213) starts: "While this confirms the method of production it doesn't say anything about their selection, especially since they were, apparently, generated over a."

### 5. Do dentists know what they're doing?

990 points and 707 comments. [Read the Hacker News discussion](https://news.ycombinator.com/item?id=50050553).

[Read the linked source](https://mapwriting.substack.com/p/dentists).

Top comment signal:

- 169 replies. [donatj's comment](https://news.ycombinator.com/item?id=50094114) starts: "Like 15 years ago now I had broken a filling. Went in to a new dentist because my insurance had changed. They."
- 100 replies. [tkdb's comment](https://news.ycombinator.com/item?id=50092426) starts: "I'm surprised that there isn't more attention being paid to this question: How does dental (or medical) care differ when the person."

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
