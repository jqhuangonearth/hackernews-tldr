# HN week 20: Ai

> **TLDR:** Five high-scoring Hacker News stories for May 11 to May 17, with the comments that shaped the practical case for and against them.

**Coverage:** 2026-05-11 through 2026-05-17  
**Method:** Ranked by Hacker News points, with comment count as the tie-breaker. Hacker News does not publish comment scores, so comments are ranked by replies.

## What drew attention

### 1. I believe there are entire companies right now under AI psychosis

2105 points and 1272 comments. [Read the Hacker News discussion](https://news.ycombinator.com/item?id=48153379).

[Read the linked source](https://twitter.com/mitchellh/status/2055380239711457578).

Top comment signal:

- 205 replies. [zmmmmm's comment](https://news.ycombinator.com/item?id=48154496) starts: "I think AI rescue consulting is going to be come a significant mode of high value consulting, similar to specialists who come."
- 187 replies. [impulser_'s comment](https://news.ycombinator.com/item?id=48154116) starts: "I'm pretty sure he's talking about companies and people outsourcing their decision making and thinking to AI and not really about using."

### 2. Bambu Lab is abusing the open source social contract

1404 points and 428 comments. [Read the Hacker News discussion](https://news.ycombinator.com/item?id=48109224).

[Read the linked source](https://www.jeffgeerling.com/blog/2026/bambu-lab-abusing-open-source-social-contract/).

Top comment signal:

- 108 replies. [kn100's comment](https://news.ycombinator.com/item?id=48109711) starts: "Full disclosure: I've never owned a Bambu because I've never loved the idea of a "closed" ecosystem 3D printer, however I have."
- 39 replies. [danielrmay's comment](https://news.ycombinator.com/item?id=48109674) starts: ""It pretended to be the official client" is not a security argument if the mechanism was client-supplied metadata. That’s not impersonation. That’s."

### 3. Project Gutenberg – keeps getting better

1239 points and 286 comments. [Read the Hacker News discussion](https://news.ycombinator.com/item?id=48150431).

[Read the linked source](https://www.gutenberg.org/).

Top comment signal:

- 119 replies. [JSeiko's comment](https://news.ycombinator.com/item?id=48150432) starts: "Hi! I'm one of the programmers at Gutenberg. We've been improving the site a lot over the past few months (and more."
- 29 replies. [Someone1234's comment](https://news.ycombinator.com/item?id=48150878) starts: "I'm surprised no eBook Reader vendor has a Project Gutenberg "Store." Where you can just browse Gutenberg, find a book, and just."

### 4. Postmortem: TanStack NPM supply-chain compromise

1097 points and 465 comments. [Read the Hacker News discussion](https://news.ycombinator.com/item?id=48100706).

[Read the linked source](https://tanstack.com/blog/npm-supply-chain-compromise-postmortem).

Top comment signal:

- 130 replies. [cube00's comment](https://news.ycombinator.com/item?id=48101454) starts: "Please be careful when revoking tokens. It looks like the payload installs a dead-man's switch at ~/.local/bin/gh-token-monitor.sh as a systemd user service."
- 35 replies. [slopinthebag's comment](https://news.ycombinator.com/item?id=48101074) starts: "My decision to abandon the JS ecosystem and language entirely continues to pay off. What a mess... I am, however, concerned that."

### 5. Removing the modem and GPS from my 2024 RAV4 hybrid

1091 points and 585 comments. [Read the Hacker News discussion](https://news.ycombinator.com/item?id=48138136).

[Read the linked source](https://arkadiyt.com/2026/05/13/removing-the-modem-and-gps-from-my-rav4/).

Top comment signal:

- 142 replies. [nurple's comment](https://news.ycombinator.com/item?id=48138500) starts: "> Even after the modem is removed, if you connect your phone to the car via Bluetooth then the car will use."
- 34 replies. [everdrive's comment](https://news.ycombinator.com/item?id=48139073) starts: "The 2024 Ford Maverick has a single fuse for the telematics unit that you can remove without throwing a code or an."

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
