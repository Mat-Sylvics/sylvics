---
Title: Information Distortion in a Supply Chain - The Bullwhip Effect
Authors: Hau L. Lee, V. Padmanabhan and Seungjin Whang
Publisher: Management Science, volume 43
Date_Published: "1997-04"
Web_Links:
  - title: DOI
    url: https://doi.org/10.1287/mnsc.43.4.546
DOI: 10.1287/mnsc.43.4.546
PDF_Attachment: ""
Related_Areas_Projects:
  - "[[📂 Carrier Scorecards discovery]]"
  - "[[📂 Slack in the System - 2025 issues]]"
Linked_Course: []
Quotes_list: []
Concepts_list:
  - "[[🧩 Bullwhip effect]]"
  - "[[🧩 Delays in feedback]]"
Annotations:
  - highlight: The opening example
    note: Nappies. The babies are consistent and the orders are not.
  - highlight: The rationing game
    note: Order more than you need because you expect to be cut back. I have watched sales do this with engineering time.
  - highlight: The table of causes and remedies
    note: Each cause paired with its remedies. Copied the structure, not the content, for the prototype sessions.
Research_Status: 🗂️ Library
tags:
  - research
  - operations
  - economics
  - logistics
Favorite: true
Rating: ⭐⭐⭐⭐
Quick_Jots: |-
  - The paper that named the thing. Read on Saturday 1 November, a week after Forrester, with rain on the window at Lantern Coffee and a project waiting on the wall.
  - [[Yusuf Demir]] sent both in September, after a year of e-mails, and talked me through them on [[📞 Call with Yusuf about the bullwhip papers]]. I then wrote [[📝 Issue 48 - Notes from a freight conference]] on the strength of his summary, from a hotel desk in Hamburg. **Three weeks later I read the paper to see what I had put my name to.**
  - I had it nearly right. I had called it a failure of judgement along the chain. The whole point of the paper is that it is not.
  - Thirteen pages, half of them proofs. The introduction and the last section carry the argument, and the proofs are there to show it is not hand-waving.
  - The name comes from the trade. People in a consumer-goods company looked at their orders for a product whose users consume it at a perfectly steady rate, saw wild swings, and reached for a whip.
Core_Thesis: |-
  Orders placed on a supplier vary more than the sales that prompted them, and the distortion grows at each step back up the chain. This does not require anyone to be irrational or badly informed about their own business. It follows from **four ordinary, locally sensible practices**: updating forecasts from the orders you receive, over-ordering when supply is rationed, ordering in batches, and buying ahead when prices dip. Because the causes are structural, so are the cures.

  **The four causes, kept where I can find them.**

  1. *Demand signal processing.* Each stage forecasts from the orders it sees, not from final sales, and adds safety stock on top.
  2. *The rationing game.* When supply is short and shared out by order size, everyone orders more than they need, then cancels.
  3. *Order batching.* Weekly or monthly ordering, full-truck minimums and quarter-end pushes turn steady use into lumps.
  4. *Price variation.* Promotions make buyers stock up, then go quiet.

  *Still open:* find which of the four is visible in the Baltrans lane data before the next prototype session.

  **The limits, as I read them.**

  - **The models are deliberately simple.** One retailer, one supplier, tidy demand. Each cause is isolated and proved on its own. Real chains have all four at once, and the paper does not say how they combine.
  - **It explains variance, not lateness.** I work on exceptions: the load that did not arrive. The bullwhip is about how much was ordered. The two are linked, since swings upstream create the crowded weeks in which things go wrong, but the link is my inference and not their result.
  - **The cures assume trust.** Sharing sell-through data and letting the supplier manage the stock both require a retailer to show a supplier its hand. The paper notes this and moves on. In freight that sentence is the whole problem, and it is [[📞 Gideon's objection]] seen from the other side.
  - **It is from 1997.** Nearly thirty years of better data links later, the effect is still measured in most industries that look for it. Either the cures are harder than they sound or, as Forrester found, faster information on its own was never the cure.
Linked_Skill: "[[♦️ Systems thinking]]"
Cover: "[[99 - Meta/4. Attachments/2. My Files/04 - Resources/5. 📚 Sources/10. 🔬 Research & Studies/Information Distortion in a Supply Chain - The Bullwhip Effect.jpg]]"
Dashboard_Theme: Paper
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Cozy Night Study PC.png
Strip_Emojis: true
Minimal_Setup: false
Centered_Title: true
Immersive_Header: Standard
Cover_Alignment: Right
Inherit_Blueprint: ""
sylvics-fullscreen: true
sylvics-up: "[[00. Research & Studies Masterpage]]"
cssclasses:
  - preserve-scroll
  - sylvics-fullscreen
  - sylvics-up
  - sylvics-dashboard
Header_Schema:
- color: '#94a3b8'
  icon: 🚦
  label: Status
  key: Research_Status
  type: select
  options:
  - 📥 Inbox
  - ⏳ Consuming
  - 🗂️ Library
  formula: ''
  folder: ''
  hideZero: false
- color: '#e5e7eb'
  icon: ✍️
  label: Authors
  key: Authors
  type: text
  options: []
  formula: ''
  folder: ''
  hideZero: false
- color: '#e5e7eb'
  icon: 🏢
  label: Publisher
  key: Publisher
  type: text
  options: []
  formula: ''
  folder: ''
  hideZero: false
- color: '#f59e0b'
  icon: ⭐
  label: Rating
  key: Rating
  type: stars
  options: []
  formula: ''
  folder: ''
  hideZero: false
- color: '#e5e7eb'
  icon: 🏷️
  label: Topics
  key: tags
  type: multi_select
  options:
  - research
  - machine-learning
  - ai
  - transformers
  - neuroscience
  - psychology
  - health
  - habits
  - productivity
  - economics
  - biology
  - physics
  - mathematics
  - computer-science
  - career
  - decisions
  - history
  - logistics
  - memory
  - operations
  - product
  - sociology
  - statistics
  - systems
  formula: ''
  folder: ''
  hideZero: false
- color: '#e5e7eb'
  icon: 📅
  label: Published
  key: Date_Published
  type: date
  options: []
  formula: ''
  folder: ''
  hideZero: false
- color: '#e5e7eb'
  icon: 🎓
  label: Skill
  key: Linked_Skill
  type: folder_select
  options: []
  formula: ''
  folder: 02 - Planning/2. ♟️ Strategy/3. ♦️ Skills
  hideZero: true
- color: '#e5e7eb'
  icon: ❤️
  label: Favorite
  key: Favorite
  type: favorite
  options: []
  formula: ''
  folder: ''
  hideZero: false
Dashboard_Layout:
- color: '#94a3b8'
  icon: 📋
  label: Overview
  key: ''
  type: tab_marker
  folder: ''
  options: []
  options2: []
  width: 100%
  hideZero: false
  allowCreate: true
- color: '#94a3b8'
  icon: 🛠️
  label: USED IN
  key: Related_Areas_Projects
  type: vault_links
  folder: ''
  options: []
  options2: []
  width: 50%
  hideZero: false
  allowCreate: true
- color: '#94a3b8'
  icon: 🎓
  label: COURSES
  key: Linked_Course
  type: link_list
  folder: 04 - Resources/5. 📚 Sources/9. 🎓 Courses & Lectures
  options: []
  options2: []
  width: 50%
  hideZero: false
  allowCreate: false
  addLabel: + Link a course
- color: '#94a3b8'
  icon: 🎯
  label: CORE THESIS
  key: Core_Thesis
  type: textarea
  folder: ''
  options: []
  options2: []
  width: 100%
  hideZero: false
  allowCreate: true
  autoHeight: true
- color: '#94a3b8'
  icon: ⚡
  label: QUICK JOTS
  key: Quick_Jots
  type: textarea
  folder: ''
  options: []
  options2: []
  width: 100%
  hideZero: false
  allowCreate: true
  autoHeight: true
- color: '#94a3b8'
  icon: 🧾
  label: Details
  key: ''
  type: tab_marker
  folder: ''
  options: []
  options2: []
  width: 100%
  hideZero: false
  allowCreate: true
- color: '#94a3b8'
  icon: 🖍️
  label: ANNOTATIONS
  key: Annotations
  type: annotation_clipboard
  folder: ''
  options: []
  options2: []
  width: 100%
  hideZero: false
  allowCreate: true
- color: '#94a3b8'
  icon: 📄
  label: PAPER
  key: PDF_Attachment
  type: pdf_viewer
  folder: ''
  options: []
  options2: []
  width: 100%
  hideZero: false
  allowCreate: false
- color: '#94a3b8'
  icon: 🔗
  label: Links
  key: ''
  type: tab_marker
  folder: ''
  options: []
  options2: []
  width: 100%
  hideZero: false
  allowCreate: true
- color: '#94a3b8'
  icon: 💬
  label: QUOTES
  key: Quotes_list
  type: link_list
  folder: 04 - Resources/4. 🧠 Micro-Knowledge/1. 💬 Quotes
  options: []
  options2: []
  width: 50%
  hideZero: true
  allowCreate: true
  addLabel: + Link a quote
- color: '#94a3b8'
  icon: 🧩
  label: KEY CONCEPTS
  key: Concepts_list
  type: link_list
  folder: 04 - Resources/4. 🧠 Micro-Knowledge/5. 🧩 Concepts
  options: []
  options2: []
  width: 50%
  hideZero: true
  allowCreate: true
  addLabel: + Link a concept
- color: '#94a3b8'
  icon: 📖
  label: LITERATURE NOTES
  key: Lit_Notes_list
  type: link_list
  folder: 05 - Literature
  options: []
  options2: []
  width: 50%
  hideZero: true
  allowCreate: true
  addLabel: + Link a literature note
- color: '#94a3b8'
  icon: 💎
  label: PERMANENT NOTES
  key: Perm_Notes_list
  type: link_list
  folder: 06 - Permanent
  options: []
  options2: []
  width: 50%
  hideZero: true
  allowCreate: true
  addLabel: + Link a permanent note
- color: '#94a3b8'
  icon: 🏛️
  label: RELATED FIGURES
  key: Related_Figures_list
  type: link_list
  folder: 04 - Resources/3. 🌐 Entities/1. 👥 People/🏛️ Figures
  options: []
  options2: []
  width: 50%
  hideZero: false
  allowCreate: true
  addLabel: + Link a figure
- color: '#94a3b8'
  icon: 🌐
  label: WEB LINKS
  key: Web_Links
  type: sylvics_web_links
  folder: ''
  options: []
  options2: []
  width: 50%
  hideZero: false
  allowCreate: true
- color: '#94a3b8'
  icon: 🔗
  label: LINKED FROM
  key: ''
  type: linked_from
  folder: ''
  options: []
  options2: []
  width: 100%
  hideZero: false
  allowCreate: true
  notInText: true
- color: '#94a3b8'
  icon: ⏹️
  label: END OF TABS
  key: ''
  type: end_tabs
  folder: ''
  options: []
  options2: []
  width: 100%
  hideZero: false
  allowCreate: true
- color: '#94a3b8'
  icon: 💡
  label: TAKEAWAYS
  key: canvas_break_1
  type: canvas_break
  folder: ''
  options: []
  options2: []
  width: 100%
  hideZero: false
  allowCreate: true
- color: '#94a3b8'
  icon: 🧠
  label: ANALYSIS
  key: analysis_notes_sec
  type: canvas_break
  folder: ''
  options: []
  options2: []
  width: 100%
  hideZero: false
  allowCreate: true
Pages_Read: 13
Total_Pages: 13
Lit_Notes_list:
  - "[[📖 Lee, Padmanabhan and Whang on the bullwhip effect]]"
Perm_Notes_list:
  - "[[💎 Demand swings grow as they travel away from the customer]]"
  - "[[💎 Local efficiency can lower the output of the whole]]"
  - "[[💎 Pull beats push when the downstream step knows more]]"
Related_Figures_list:
  - "[[🏛️ Taiichi Ohno]]"
  - "[[🏛️ Donella Meadows]]"
syl-icon: 🪢
Dashboard_Prefix: PAPER
created: 2025-11-01
updated: 2025-11-23
demo: true
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> ## 🎯 Abstract / Summary
> A formal analysis of why the variance of orders exceeds the variance of sales and grows upstream, identifying four causes and, for each, what a supplier and its customers could do about it.
>
> ## 🔑 Key Findings
> - **Rational actors are enough.** Each cause is derived from a buyer doing the best thing for itself given what it can see. This is the break with the earlier explanation, drawn from classroom supply-chain games, that people simply misread the delays.
> - **Signal processing.** A bump in orders is read as news about future demand, so the next order is raised by more than the bump. Longer lead times make this worse.
> - **Rationing.** Shortage teaches buyers to inflate. The supplier then sees orders that say nothing about real demand.
> - **Batching.** Even with perfectly steady use, periodic ordering makes the supplier's inflow lumpy, and worse when everyone's cycles line up.
> - **Prices.** Deals move purchases in time without changing consumption.
>
> ## 🧠 Methodology & Arguments
> A small mathematical model for each cause, with a proof that order variance exceeds demand variance, followed by a discussion of remedies: share point-of-sale data, shorten lead times, allocate scarce supply by past sales and not by current orders, break up batches, and hold prices steady.

```sylvics-view
EntityDashboardHero | {section: 1}
```

> [!syl-hidden]
> **What I had wrong in issue 48.** I wrote that each handover *adds a safety margin out of caution*. That is one of the four, and I had made it a matter of temperament. The correction is in the permanent note now: [[💎 Demand swings grow as they travel away from the customer]].
>
> **Yusuf's better example.** He plans supply for a living in Izmir, and the example in his reply of 2024, the one that started the correspondence, was better than mine because he had lived it. I did not know then that what he described had a name and a proof.
>
> **For the scorecards.** Batching is the cause a transport platform can actually see. Quarter-end pushes are in our data as a wall of loads in the last week of March, June, September and December, and those are the weeks carriers look worst. A score that does not know about the wall will blame the carrier for the shipper's calendar. This went into the weighting analysis in November.
>
> **The line through the year.** Meadows gave me the vocabulary in January, Forrester the simulation, and this paper the causes. All three say that the people are not the problem. I find I believe it of supply chains more easily than of meetings.
>
> Notes: [[📖 Lee, Padmanabhan and Whang on the bullwhip effect]]. The concept: [[🧩 Bullwhip effect]]. Its 1958 ancestor: [[🔬 Industrial Dynamics - A Major Breakthrough for Decision Makers]].
