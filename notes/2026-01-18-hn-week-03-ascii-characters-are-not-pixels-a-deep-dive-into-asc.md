# HN week 03: Engineering judgment

> **TLDR:** Five high-scoring Hacker News stories for Jan 12 to Jan 18, with the comments that shaped the practical case for and against them.

**Coverage:** 2026-01-12 through 2026-01-18  
**Method:** Ranked by Hacker News points, with comment count as the tie-breaker. Hacker News does not publish comment scores, so comments are ranked by replies.

## What drew attention

### 1. ASCII characters are not pixels: a deep dive into ASCII rendering

1353 points and 149 comments. [Read the Hacker News discussion](https://news.ycombinator.com/item?id=46657122).

[Read the linked source](https://alexharri.com/blog/ascii-rendering).

Top comment signal:

- 13 replies. [monitron's comment](https://news.ycombinator.com/item?id=46661398) starts: "> The image of Saturn was generated with ChatGPT. Wait...wh...why?!? Of all the things, actual pictures of the planet Saturn are readily."
- 11 replies. [stephantul's comment](https://news.ycombinator.com/item?id=46659438) starts: "Amazing post, I didn’t think this through a lot, but since you are normalizing the vectors and calculating the euclidean distance, you."

### 2. Cowork: Claude Code for the rest of your work

1298 points and 565 comments. [Read the Hacker News discussion](https://news.ycombinator.com/item?id=46593022).

[Read the linked source](https://claude.com/blog/cowork-research-preview).

Top comment signal:

- 135 replies. [simonw's comment](https://news.ycombinator.com/item?id=46593563) starts: "I was hoping for a moment that this meant they had come up with a design that was safe against lethal trifecta."
- 101 replies. [jryio's comment](https://news.ycombinator.com/item?id=46593628) starts: "It's so important to remember that unlike code which can be reverted - most file system and application operations cannot. There's no."

### 3. Scott Adams has died

1069 points and 1794 comments. [Read the Hacker News discussion](https://news.ycombinator.com/item?id=46602102).

[Read the linked source](https://www.youtube.com/watch?v=Rs_JrOIo3SE).

Top comment signal:

- 530 replies. [jchallis's comment](https://news.ycombinator.com/item?id=46603652) starts: "Scott Adams died today. I want to acknowledge something complicated. He always felt culturally like family to me. His peaks—the biting humor."
- 232 replies. [mrweasel's comment](https://news.ycombinator.com/item?id=46603593) starts: "I loved Dilbert, having worked for more than one Dilbert-like company the humor frequently resonated with me. How or why Scott Adams."

### 4. STFU

1043 points and 601 comments. [Read the Hacker News discussion](https://news.ycombinator.com/item?id=46649142).

[Read the linked source](https://github.com/Pankajtanwarbanna/stfu).

Top comment signal:

- 183 replies. [tra3's comment](https://news.ycombinator.com/item?id=46650144) starts: "In the style of cheap tiktoks: "There are two types of people...". My wife loves listening to her phone on max volume,."
- 104 replies. [dekhn's comment](https://news.ycombinator.com/item?id=46650510) starts: "Here's one I don't know how to solve: at work some folks take meetings in the bathroom. They're on their phone, they."

### 5. Apple picks Gemini to power Siri

1038 points and 651 comments. [Read the Hacker News discussion](https://news.ycombinator.com/item?id=46589675).

[Read the linked source](https://www.cnbc.com/2026/01/12/apple-google-ai-siri-gemini.html).

Top comment signal:

- 197 replies. [Fiveplus's comment](https://news.ycombinator.com/item?id=46590419) starts: "The writing was on the wall the moment Apple stopped trying to buy their way into the server-side training game like what."
- 152 replies. [Workaccount2's comment](https://news.ycombinator.com/item?id=46590612) starts: "If nothing else, this was likely driven by Google being the most stable of the AI labs. Gemini is objectively a good."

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
