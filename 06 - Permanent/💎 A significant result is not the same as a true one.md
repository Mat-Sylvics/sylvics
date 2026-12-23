---
AreaType:
  - Personal Growth
Cluster:
  - Science
  - Knowledge
Topics:
- Logic
Status: 🌱 Developing
sylvics-up: "[[💎 0. Permanent Masterpage]]"
sylvics-fullscreen: true
cssclasses:
  - dashboard
  - cards
  - sylvics-dashboard
  - preserve-scroll
Dashboard_Theme: Permanent
Header_Schema:
- color: '#06b6d4'
  icon: 🚦
  label: Status
  key: Status
  type: select
  options:
  - 🌰 Seed
  - 🌱 Developing
  - 🌳 Mature
  formula: ''
  folder: ''
  hideZero: false
- color: '#e5e7eb'
  icon: 🪐
  label: Cluster
  key: Cluster
  type: multi_select
  options:
  - Law
  - Politics
  - Economics
  - Business
  - Technology
  - Science
  - Philosophy
  - Religion
  - Psychology
  - Sociology
  - History
  - Education
  - Personal Development
  - Health
  - Relationships
  - Communication
  - Strategy
  - Systems
  - Culture
  - Knowledge
  formula: ''
  folder: ''
  hideZero: false
- color: '#a78bfa'
  icon: 🧭
  label: Life areas
  key: AreaType
  type: multi_select
  options:
  - Health
  - Relationships & Social
  - Business & Career
  - Finances
  - Home & Environment
  - Personal Growth
  - Recreation
  - Spirituality & Meaning
  formula: ''
  folder: ''
  hideZero: false
- color: '#e5e7eb'
  icon: 🏷️
  label: Topics
  key: Topics
  type: multi_select
  options:
  - Productivity
  - Art
  - Literature
  - Society
  - Logic
  - Design
  formula: ''
  folder: ''
  hideZero: false
- color: '#e5e7eb'
  icon: 🔗
  label: Connections
  key: Gravity
  type: formula
  options: []
  formula: "let inlinks = p.file?.inlinks?.length || 0;\nlet outlinks = p.file?.outlinks?.length || 0;\nlet score = inlinks + outlinks;\nlet color = \"#e5e7eb\";\nlet label = \"linked\";\nif (score < 2) { color = \"#ef4444\"; label = \"orphan\"; }\nelse if (score < 5) { color = \"#f59e0b\"; label = \"few links\"; }\nelse if (score >= 15) { label = \"hub\"; }\nelse if (score >= 10) { label = \"well linked\"; }\nlet html = `<div style=\"display: flex; flex-direction: column; align-items: center; justify-content: center; width: 100%; text-align: center; line-height: 1.1; margin-top: 4px;\">\n  <span style=\"font-size: 2.8em; font-weight: 900; color: ${color};\">${score}</span>\n  <span style=\"font-size: 0.55em; color: ${color}; opacity: 0.8; text-transform: uppercase; letter-spacing: 1px;\">${label}</span>\n</div>`;\nreturn { html, color };\n"
  folder: ''
  hideZero: false
- color: '#e5e7eb'
  icon: 📅
  label: Reviewed
  key: Last Opened
  type: date
  options: []
  formula: ''
  folder: ''
  hideZero: false
Dashboard_Layout:
  - color: "#06b6d4"
    icon: 💎
    label: CORE ARGUMENT
    key: Synthesis
    type: canvas_break
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#06b6d4"
    icon: 🧱
    label: BUILT FROM
    key: Source
    type: vault_links
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#06b6d4"
    icon: 🌍
    label: WHY IT MATTERS
    key: Implications
    type: textarea
    folder: ""
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: "#06b6d4"
    icon: ☑️
    label: NEXT STEPS
    key: Action_Items
    type: action_items
    folder: ""
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: "#06b6d4"
    icon: 🧭
    label: COMPASS
    key: ""
    type: compass
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#06b6d4"
    icon: 🕸️
    label: CONNECTIONS
    key: ""
    type: neural_network
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
North_Upstream_Files:
  - "[[📖 Ioannidis on false findings]]"
  - "[[📖 Wasserstein and Lazar on p-values]]"
West_Similar_Files:
  - "[[💎 A number without its base rate is a story]]"
  - "[[💎 An interval is more honest than a point]]"
Center_Mechanism: A significance test controls how often a true null is rejected. The share of rejections that are real depends also on power and on the proportion of tested ideas that are true. When that proportion is low, false positives outnumber true ones even with a strict threshold.
East_Opposite_Files: []
South_Downstream_Files:
  - "[[📝 Issue 43 - Significant is not the same as true]]"
  - "[[📌 Present the triage test readout]]"
Last Opened: 2025-11-02
Implications: |-
  - I write down **how likely I think an idea is before the test runs**, in a sentence, where I cannot edit it afterwards.
  - A surprising win gets a rerun before it gets a roadmap slot.
  - I do not say *significant* in a readout without the effect size next to it.
Source:
  - "[[📖 Ioannidis on false findings]]"
  - "[[📖 Wasserstein and Lazar on p-values]]"
North_Upstream: A paper on why low prior odds and small studies make most positive findings unreliable, and a statisticians' statement on what a p-value does and does not mean.
West_Similar: "The prior is a base rate, as in [[💎 A number without its base rate is a story]]. What to report in place of a verdict is in [[💎 An interval is more honest than a point]]."
East_Opposite: A team has to decide on Thursday. A threshold, crude as it is, gives a rule that nobody can bend towards the answer they wanted, and a rule applied consistently may beat judgment applied hopefully.
South_Downstream: An issue a reader corrected before it went out, and a readout given as a range and not as a win.
Action_Items:
  - text: Add a prior-belief line to the experiment template at work
    completed: true
  - text: Redo the hundred-ideas sum with our real hit rate, if Bao can find one
    completed: false
  - text: Ask Hale how he would explain this without the word prior
    completed: true
syl-icon: 🔬
Dashboard_Prefix: PERMANENT NOTE
created: 2025-05-11
updated: 2025-07-06
demo: true
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> A significant result tells me one narrow thing: if there were no real effect, data this extreme would be unusual. It does not tell me the effect is real, how big it is, or whether I should care. The step from *unusual under no effect* to *therefore true* needs an ingredient the test does not contain: **how likely the idea was before I ran it.**
>
> The arithmetic is short enough to do on a tram. Suppose I test a hundred product ideas and ten of them really work. With decent power I detect eight of the ten. Of the ninety that do nothing, the usual threshold lets four or five through by chance. So I hold twelve or thirteen *wins*, and about a third of them are noise. If only two in a hundred of my ideas are any good, most of my wins are noise. Nothing about the test changed. The prior did.
>
> This reorders what I worry about. Long shots need more evidence than safe bets, not the same amount. A surprising result from a small test deserves less belief than a boring one, which is the opposite of how a meeting treats them. And running many comparisons and reporting the one that crossed the line is the same lottery with more tickets.
>
> In May I presented the auto-triage test. It would have been easy to say *significant, ship it*. I gave the estimated effect with its range, and said how plausible I had found the idea beforehand.
>
> The rule I keep: **a p-value answers a question nobody in the meeting asked.** They asked whether it is true, and that needs the prior, the size of the effect and a second look.
>
> **Where I might be wrong.** I almost never know the prior. I am guessing it, and a guessed prior is a tidy way to dismiss any result I dislike while sounding rigorous.
>
> I also stated the definition loosely in the first draft of the issue, and a reader who is a biostatistician put it right before sending. That is a fair measure of how well I hold this: well enough to use, not well enough to teach unsupervised.

```sylvics-view
EntityDashboardHero | {section: 1}
```
