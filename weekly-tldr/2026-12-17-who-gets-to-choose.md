# Who gets to choose?

Reading window: December 15 after approximately 9:00 a.m. through December 17 at 8:58 a.m. Eastern. I checked the current Hacker News front page and the December 15 and 16 past-page snapshots, then selected three highly discussed stories from the unchecked window. The past pages use UTC and capture rankings at a point in time, not a complete ranking for each local day. For comments, I read prominent threads near the top of each discussion. Hacker News does not show individual comment scores.

## A denied camera permission did not stop one app

**TL;DR:** A security researcher demonstrated that a sandboxed app could receive live camera frames even after the user denied its camera permission. The proof of concept opened Apple's Measure app and reused an identifier for a camera source that Measure owned. The camera service used the other app's permission without checking that the requesting app owned the source. On the researcher's test iPad, the green indicator also disappeared while frames continued. The researcher says Apple fixed the issue in October, and [Apple's security advisory](https://support.apple.com/en-us/149230) lists the vulnerability as CVE-2026-86990. The demonstration describes a specific flaw and test device, not proof that every device or camera indicator behaved the same way.

**What the discussion adds:** Commenters debated whether camera indicators are enforced by separate hardware and which devices have that protection. They did not reach a clear consensus. One reply also distinguished a time limit on the Camera app from a restriction on camera hardware, a useful distinction when interpreting examples offered in the thread.

[Read the researcher's report](https://dbg.re/posts/cve-2026-86990-cmcapture-camera-permission-bypass/) · [Hacker News discussion](https://news.ycombinator.com/item?id=50924548)

## A campaign wants more control over phones

**TL;DR:** Own Your Phone is drafting a European Citizens' Initiative that seeks the right to unlock and relock device bootloaders with custom keys, maintain software independently, and challenge closed device checks that exclude alternative operating systems. A bootloader controls what software can start on a device. The campaign argues that these restrictions can block repairs and access to banking or identity services. The proposal is still being drafted. It is not registered legislation, and the site's support form is not an official petition signature.

**What the discussion adds:** One commenter says a banking app blocked access after they installed an alternative keyboard. Another argues that banks have reasons to limit risky software because they bear fraud losses. A security engineer asks whether device checks can provide useful assurances without giving a platform owner power to exclude competitors. The thread describes possible trade-offs, not evidence that any one proposed policy would resolve them.

[Read the campaign's proposal](https://www.ownyourphone.org/) · [Hacker News discussion](https://news.ycombinator.com/item?id=50925154)

## Problem finding deserves time, even with AI

**TL;DR:** In a fast.ai essay, Rachel Thomas argues that effective work often begins by reconsidering the problem rather than rushing toward an answer. She draws on studies of artists, molecular biology, and industrial design to describe how people explore and revise both questions and possible solutions. She favors AI tools that support that back-and-forth over assuming every task should be delegated as a fixed objective. The cited studies concern human problem solving; they do not by themselves establish how today's AI tools affect every user's creativity. Thomas also discusses SolveIt, a product her organization is developing.

**What the discussion adds:** A prominent commenter says AI can help a person explore hypotheses quickly when the person supplies judgment. A reply worries that model suggestions can steer people toward conventional ideas before they have explored the problem themselves. Another commenter reports using AI to transfer ideas across fields. These are competing experiences, not a measured comparison of learning outcomes.

[Read Thomas's essay](https://www.fast.ai/posts/2026-12-09-problem-finding/) · [Hacker News discussion](https://news.ycombinator.com/item?id=50921804)

## Summary and afterthought

The camera report shows a gap between a user's choice and the system's actual behavior. The phone campaign asks who should decide what software runs on a device. Thomas asks who gets to define the problem before an AI system solves it. My view is that control needs an observable result: a permission must be enforced, an alternative must remain usable, and a suggested answer should be open to challenge. None of these stories proves there is a single design that satisfies every security and access need.

## An idea to test: a service access card

**Problem:** How might a person who uses an alternative phone operating system find a safe way to access an essential service without discovering an app restriction at the point of need?

**Recommended direction:** Start with a short, independently maintained card for a single bank. It would list the bank's stated app requirements, supported alternatives such as its website or a physical security device, the date checked, and a link to the source. A card helps people plan without claiming that a particular device is secure.

**Other directions considered:** A database of every banking app would cover more people but would become stale quickly. An automated compatibility test would be more precise for tested devices but expensive to maintain and could miss policy changes. A dated card is a smaller first test.

**Assumptions to validate:** Interview five people using alternative operating systems to learn whether access information changes their decisions. Check the first card with the bank's published documentation and ask two readers to identify an available access route. Recheck it after a month to see how much maintenance it needs.

**Minimum scope:** One bank, one country, one card, a visible last-checked date, links to official sources, and a way to report an error. Success means readers can identify a documented alternative without installing the app.

**Not doing:** No security certification, because the card cannot verify a device or bank's defenses. No automatic login or collection of customer credentials, because neither is needed to test the idea. No broad compatibility claims based on a single user's experience.
