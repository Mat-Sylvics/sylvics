---
Cover: ""
Hook: Every team has a pile labelled *exceptions* that it is trying to make smaller. **What if the pile is the most honest report you will ever get about how the process really works?**
Draft: |-
  In every operation I have worked near, there is a list called exceptions. Late pickups, missing documents, a pallet that arrived as two pallets. And in every one of those operations, the goal on the wall is the same: make the list shorter.

  I have come to think that goal is slightly wrong, or at least incomplete.

  An exception is the moment where what actually happened parts company with what the process assumed would happen. That is not noise. That is the process telling you, in the only language it has, where its picture of the world is out of date.

  A reader of this letter, a supply planner, wrote to me with an example better than any of mine, and has let me retell it. In a warehouse he once ran, anything that did not fit the normal flow got a red tag and went to a corner. Management's measure was how fast the corner was cleared. He started doing something else: once a week he sorted the tags by cause before anyone cleared them. Within a month, he says, three causes accounted for most of the corner, and all three were upstream decisions that nobody in the warehouse had made.

  The corner was not a mess to be tidied. It was a weekly report on the rest of the company, written in pallets.

  So here is the shift I am trying to make in my own work. To clear an exception is service. To count exceptions by cause is learning. A team that only does the first will be busy for ever.

  Which of your exception piles has never been sorted by cause?
Notes: |-
  Built from [[💎 An exception is information about the process and not a nuisance in it]]. This is the claim my whole product rests on, and I had never written it down for readers because it felt too close to work. Two weeks after a launch it felt less close.

  Upstream of the note: [[📖 Ohno on waste and pull]] and [[📖 Levinson on the container]] were added to it later in the year. In March it stood on [[🔤 Exception, in freight]] and five years of watching dispatchers.

  **The reply.** [[Yusuf Demir]], a supply-chain planner in Izmir who has been writing to me since last year, answered the draft idea when I floated it in issue 33's replies. He gave me permission to use his example. It is in the issue **in paraphrase**, not in his words, and he read the paragraph before it went out.

  Noor: cut the definition, asked who decides what counts as an exception, liked the red tags.

  **Built from**

  - [[💎 An exception is information about the process and not a nuisance in it]]
  - [[🔤 Exception, in freight]]
  - [[🧩 Common and special causes]]

  **What came back**

  - **Yusuf**, on seeing his example in print: that I had made his warehouse sound tidier than it was, and that the corner also contained a bicycle.
  - A support lead: her team has a *misc* tag that is a fifth of all tickets. She is going to sort it.
  - Someone who simply wrote *edge cases are just cases*. Stealing that.
  - Seventeen replies in all. Two new subscribers said a colleague forwarded it.
Type: content
Content_Type: 📧 Newsletter
Platform: 📰 Newsletter
Content_Pillar: 💡 Industry Insight
Target_Audience: People who build software for operations and are tired of the word edge case
Repurposed_From: ""
Related_Projects:
  - "[[📂 Slack in the System - 2025 issues]]"
Related_Goals:
  - "[[🎯 Publish 24 issues of Slack in the System]]"
Status: ✅ Published
Publish_Date: 2025-03-27
Views: 640
Likes: 52
Comments: 17
URL: ""
Action_Items:
  - text: Ask Yusuf for permission, in writing
    completed: true
  - text: Paraphrase his example and send him the paragraph
    completed: true
  - text: Draft
    completed: true
  - text: To Noor
    completed: true
  - text: Schedule 07:30
    completed: true
  - text: Thank Yusuf with the final text
    completed: true
tags:
  - content
  - creator
Header_Schema:
  - color: '#0aaef5'
    icon: 🚦
    label: Status
    key: Status
    type: select
    options:
      - 💡 Idea
      - ✍️ Drafting
      - 🔍 Editing
      - 📅 Scheduled
      - ✅ Published
    formula: ''
  - color: '#e5e7eb'
    icon: 📍
    label: Where
    key: Platform
    type: select
    options:
      - 📰 Newsletter
      - 🖋️ Guest essay
      - 🎤 Talk
      - 📝 Blog
      - 💼 LinkedIn
      - 🐦 Twitter/X
      - 🧵 Threads
      - 🎥 YouTube
      - 📷 Instagram
      - 🎵 TikTok
      - 📘 Facebook
    formula: ''
  - color: '#e5e7eb'
    icon: 🏛️
    label: Pillar
    key: Content_Pillar
    type: select
    options:
      - 🎓 Education
      - 🚀 Personal Brand
      - 💡 Industry Insight
      - 🎭 Entertainment
      - 📢 Promotion
      - 🗣️ Opinion
    formula: ''
  - color: '#e5e7eb'
    icon: 📅
    label: Date
    key: ''
    type: formula
    options: []
    formula: 'const s = String(p.Publish_Date && p.Publish_Date.toISODate ? p.Publish_Date.toISODate() : (p.Publish_Date || '''')).slice(0, 10); const m = window.moment; return /^\d{4}-\d{2}-\d{2}$/.test(s) && m ? m(s, ''YYYY-MM-DD'').format(''D MMMM YYYY'') : ''--'';'
    subFormula: 'const s = String(p.Publish_Date && p.Publish_Date.toISODate ? p.Publish_Date.toISODate() : (p.Publish_Date || '''')).slice(0, 10); const m = window.moment; if (!/^\d{4}-\d{2}-\d{2}$/.test(s) || !m) return ''''; const st = String(p.Status || ''''); const pl = String(p.Platform || ''''); const w = /publish/i.test(st) ? (/newsletter/i.test(pl) ? ''Sent'' : /talk/i.test(pl) ? ''Given'' : ''Published'') : /schedul/i.test(st) ? ''Scheduled'' : ''Planned''; return w + '' · '' + m(s, ''YYYY-MM-DD'').format(''dddd'');'
  - color: '#e5e7eb'
    icon: 🤝
    label: For
    key: ''
    type: formula
    options: []
    formula: 'const L = [].concat(p.Linked_Client || []).map((x) => String(x && x.path ? x.path : x || '''').replace(/^!?\[\[|\]\]$/g, '''').split(''|'')[0]).filter(Boolean); const F = L.map((n) => app.metadataCache.getFirstLinkpathDest(n, '''')).filter(Boolean); if (!F.length) return ''--''; return { html: F.map((f) => f.basename.replace(/^[^\p{L}\p{N}]+/u, '''').split('' - '')[0]).join('', ''), link: F[0].path };'
    hideEmpty: true
Dashboard_Layout:
  - color: '#0aaef5'
    icon: 🪝
    label: HOOK
    key: Hook
    type: textarea
    folder: ''
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
    autoHeight: true
    plainFrame: true
  - color: '#0aaef5'
    icon: 📝
    label: NOTES
    key: Notes
    type: textarea
    folder: ''
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
    autoHeight: true
    plainFrame: true
  - color: '#0aaef5'
    icon: ☑️
    label: STEPS
    key: Action_Items
    type: action_items
    folder: ''
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
    foldDone: true
    itemName: STEP
    itemNames: steps
    flush: true
  - color: '#0aaef5'
    icon: 📊
    label: HOW IT LANDED
    key: ''
    type: content_metrics
    folder: ''
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: '#0aaef5'
    icon: ✍️
    label: DRAFT
    key: Draft
    type: content_draft
    folder: ''
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: '#0aaef5'
    icon: 🎯
    label: GOAL
    key: Related_Goals
    type: link_list
    folder: 02 - Planning/2. ♟️ Strategy/1. 🎯 Goals
    options: []
    options2: []
    width: 50%
    hideZero: true
    allowCreate: true
  - color: '#0aaef5'
    icon: 📂
    label: PROJECT
    key: Related_Projects
    type: link_list
    folder: 02 - Planning/3. 🚀 Execution/1. 📂 Projects
    options: []
    options2: []
    width: 50%
    hideZero: true
    allowCreate: true
  - color: '#0aaef5'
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
    slimEmpty: true
cssclasses:
  - cards
  - dashboard
  - sylvics-dashboard
  - transparent-bg
sylvics-up: "[[2. Content Engine]]"
sylvics-fullscreen: true
Minimal_Setup: false
Centered_Title: true
Immersive_Header: Standard
Dashboard_Header_Color: "#0aaef5"
Dashboard_Prefix: CONTENT
Dashboard_Prefix_Color: "#7dd3fc"
syl-icon: 🚨
created: 2025-03-27
updated: 2025-04-02
demo: true
---

<div class="syl-aurora"></div>

```sylvics-view
EntityDashboardHero
```
