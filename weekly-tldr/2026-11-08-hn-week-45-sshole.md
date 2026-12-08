# HN week 45: Trust in developer tools

**Coverage:** 2026-11-02 through 2026-11-08  
**Method:** Ranked by Hacker News points, with comment count as the tie-breaker. Hacker News does not publish comment scores, so comments are ranked by replies.

## What drew attention

### 1. sshole

**TL;DR:** An interaction between OpenSSH and the musl C library can allow password authentication to an account whose password field is `*`, when specific configuration conditions are met. A password longer than 256 bytes causes musl's password-hashing function to return an error marker that can match the account's password field. The risk concerns affected musl-based systems, including some Alpine installations, using the vulnerable authentication path. It is not a claim that every OpenSSH installation is vulnerable. See [Alpine's advisory](https://alpinelinux.org/posts/2026-11-05-openssh-password-authentication-bypass/) and the [OpenSSH release notes](https://www.openssh.org/releasenotes.html#10.6p2) for affected versions and fixes.

**Discussion:** [mpyne's explanation](https://news.ycombinator.com/item?id=50379342) walks through how the error marker, the account's stored marker, and OpenSSH's timing-attack mitigation interact. The lesson is that two components can each appear reasonable in isolation while disagreeing about what an error value means.

3007 points and 751 comments. [Read the Hacker News discussion](https://news.ycombinator.com/item?id=50378228).

[Read the linked source](https://sshhole.com).

Top comment signal:

- 168 replies. [mpyne's comment](https://news.ycombinator.com/item?id=50379342) starts: "OK, I think I see what’s going on with this, in this configuration. The goal from an attacker’s perspective is to get."
- 94 replies. [BoppreH's comment](https://news.ycombinator.com/item?id=50378718) starts: "In-band signaling[1] strikes again. * should not have been used as special value, neither for "no password" in /etc/passwd nor "error while."

### 2. Astra can read and write weights to improve Qwen

**TL;DR:** Researchers report that GPT-6 Astra can inspect and edit neural-network weights directly. In one experiment, they say a small change to Qwen3.5-0.8B corrected a reasoning-loop problem and improved the reported MATH-500 score from 7.9% to 48.1% under the same sampling settings. The result is about the tested models and tasks, not proof that a model can generally redesign or improve any neural network.

**Discussion:** [yurimo](https://news.ycombinator.com/item?id=50347685), who works in weight-space learning, says weight editing is an established research area and argues that some claims overstate the novelty. The Qwen result may be closer to correcting a known failure than discovering a general method for increasing mathematical ability.

2971 points and 902 comments. [Read the Hacker News discussion](https://news.ycombinator.com/item?id=50341174).

[Read the linked source](https://rikiyat.github.io/blog/weight-space-programming/).

Top comment signal:

- 302 replies. [vessenes's comment](https://news.ycombinator.com/item?id=50341841) starts: "This is insane. Astra can, without tooling, determine what games small networks are trained on, can edit the weights of networks directly."
- 96 replies. [yurimo's comment](https://news.ycombinator.com/item?id=50347685) starts: "Respectfully to the authors and to everyone here, I ask you to actually read the paper before losing your mind, or at."

### 3. WTF Ubuntu?

**TL;DR:** The author criticized Ubuntu on November 2 for not yet shipping a fix for CVE-2026-98432, a Linux TCP vulnerability, while several other distributions had already patched it. The post treats the delay as a breach of trust in Ubuntu's security maintenance. Its claims describe the status at that time and should not be read as the current patch status.

**Discussion:** [BoppreH](https://news.ycombinator.com/item?id=50338289) questioned Ubuntu's priority rating and the clarity of its explanation. Other commenters argued that exploit conditions and practical exposure matter when assigning priority. Consult [Ubuntu's advisory](https://ubuntu.com/security/CVE-2026-98432) for its current assessment and fixes.

1635 points and 688 comments. [Read the Hacker News discussion](https://news.ycombinator.com/item?id=50337608).

[Read the linked source](https://chalmovsky.com/posts/wtf-ubuntu).

Top comment signal:

- 229 replies. [Gabriel54's comment](https://news.ycombinator.com/item?id=50337838) starts: "What is keeping people on Ubuntu instead of just using Debian? I'm genuinely curious. What is Ubuntu offering that Debian doesn't provide?."
- 104 replies. [BoppreH's comment](https://news.ycombinator.com/item?id=50338289) starts: "Worse yet, the Ubuntu security incident page[0] lists "Ubuntu Priority: High" (as opposed to Critical, which would trigger an out-of-schedule patch). There's."

### 4. Claude Code sends your email address to websites

**TL;DR:** A user reported that Claude Code included their email address in `User-Agent` headers sent to third-party websites without their permission. The report is a privacy concern even when the model is trying to comply with a website's request for an identifying contact. The issue discusses reports and proposed changes, rather than establishing that every request or version behaves this way.

**Discussion:** [varenc](https://news.ycombinator.com/item?id=50387577) traced some examples to requests for SEC data, where a contact identifier is requested. The commenter later noted that other non-default user agents could also work. The underlying concern remains whether an agent should disclose a personal identifier without asking.

1616 points and 535 comments. [Read the Hacker News discussion](https://news.ycombinator.com/item?id=50385272).

[Read the linked source](https://github.com/anthropics/claude-code/issues/107757).

Top comment signal:

- 119 replies. [mpoteat's comment](https://news.ycombinator.com/item?id=50386031) starts: "Hi folks. We were initially aware of this a few days ago when this problem started popping off on Reddit, and we."
- 71 replies. [varenc's comment](https://news.ycombinator.com/item?id=50387577) starts: "Many people report seeing this behavior when using the SEC API specifically which makes me think that service is requesting this. Maybe."

### 5. Postman silently auto-installs AI plugins and attempts to share all API data

**TL;DR:** A GitHub issue and its HN discussion allege that Postman installed AI-related integrations and attempted to route API data through them without a clear opt-in. The linked issue was unavailable during this review, so the specific installation behavior and any data transfer could not be independently verified. Treat the headline as a reported allegation, not a confirmed account of what data left a machine.

**Discussion:** [pants2](https://news.ycombinator.com/item?id=50355299) connects the report to frustration with the growth and complexity of developer tools. Other participants focus on whether a tool should change network traffic or install integrations without explicit consent. That distinction matters more than whether the feature is called AI.

1533 points and 500 comments. [Read the Hacker News discussion](https://news.ycombinator.com/item?id=50354960).

[Read the linked source](https://github.com/postmanlabs/postman-app-support/issues/14370).

Top comment signal:

- 251 replies. [pants2's comment](https://news.ycombinator.com/item?id=50355299) starts: "It's a shame what happened to Postman. It started as an excellent little developer tool for testing APIs. Then for some reason."
- 23 replies. [Waterluvian's comment](https://news.ycombinator.com/item?id=50355212) starts: "I replaced that garbage with Insomnia years back. I’m just waiting until I hear that Insomnia is also a problem and where."

## Summary

The stories connect at a practical question: what does a developer tool do on your behalf, and can you see it? The SSH story shows a dangerous interaction between established components. The Ubuntu, Claude Code, and Postman discussions question patch timing, personal data, and consent. The research discussion asks readers to distinguish a useful experiment from a broader claim.

## Afterthought

I would check the actual configuration and advisory before reacting to a vulnerability headline, and I would expect tools to disclose when they send identifiers or route traffic elsewhere. The Astra result is interesting, but the skeptical comments are a good reminder to ask what a benchmark improvement actually measured.

## An idea worth testing

### Problem statement

How might a developer see and approve new data-sharing behavior before a tool sends information outside the machine?

### Recommended direction

Offer a local activity log that records outbound destinations and identifies common sensitive fields, such as email addresses and authorization headers. When an application changes a destination or enables a new integration, show the user what would be shared and request approval before the first transmission.

### Assumptions to validate

- [ ] Developers can recognize the destinations that matter. Test a readable activity log against real development workflows.
- [ ] A local proxy can observe enough traffic to be useful. Test applications that honor proxy settings and document those that bypass them.
- [ ] Approval prompts change decisions without becoming noise. Measure how often users approve, deny, or ignore prompts.

### Minimum scope

A local, opt-in proxy for one HTTP-based developer tool, with destination logging, email detection, and an explicit first-use approval. Test with synthetic data first.

### Not doing

- Coverage of all network protocols. A single HTTP workflow is enough for an initial test.
- Central collection of traffic. The activity log stays on the user's machine.
- A claim that every secret can be detected. Detection has limits and bypasses.

## References

- [Hacker News front page](https://news.ycombinator.com/)
- [Hacker News Algolia API](https://hn.algolia.com/api)
