---
Cover: ""
Hook: For as long as I have been saving I have called it *six months of expenses*. In December I finally did the sum. **It is four months of the life I actually want. The stock was fine. The outflow was a number I had never chosen.**
Draft: |-
  I have been saving for some time off, and for as long as I have been saving I have described the target the same way: six months of expenses.

  In December I finally did the sum.

  It was a Sunday, and I was doing the ten minutes of accounts I do every Sunday, and for no particular reason I divided the target not by what I spend now but by what the time off would actually cost. Rent continues. Travel is not free. And there is no salary arriving to hide the small leaks.

  Six months turned out to be four.

  Nothing was wrong with the savings. The fund was exactly as large as I had planned. What I had never done was choose the other number: how fast it would drain.

  In June I wrote to you about bathtubs. A backlog is a stock, I said, with a tap and a plughole, and most teams watch the level and never measure the flows.

  I had been doing precisely that with my own money. Years of looking at a balance, a monthly transfer I could recite, and no figure at all for the outflow, because the outflow was in the future and I had filed it under later.

  Eighteen thousand of anything is neither a lot nor a little. It is a number of months, and the number of months depends on a decision I had been avoiding, which is how I intend to live during them.

  So I chose. I wrote down a monthly figure, was a little shocked by it, and left it where it was.

  [middle section to write: how to choose the outflow before the stock is full]

  I have a date now. I will tell you more when I can.
Notes: |-
  Drafted on Monday 22 December between wrapping presents, 300 words, for **Thursday 8 January 2026**. First issue of the new year and the first one built from the money half of a note I have only ever used for work.

  Built from [[💎 Enough is a number I have to choose]]. Issue 39 used that note for roadmaps and kept the personal half back. This is the personal half.

  **The frame:** the same bathtub as issue 42. A savings fund is a stock. Transfers are the tap. For years I have watched the level and never once asked how fast it will drain when I pull the plug.

  **Revised 30 December.** When I wrote the draft it ended on a question, because nothing was decided. On Sunday the 28th it was: [[📜 Take the sabbatical from September 2026]]. I have rewritten the last paragraph so that it says *I have a date now* and no more than that.

  > [!warning] Before this can be sent
  > - I cannot tell 2,460 people before I have told my manager. If that conversation has not happened by the 6th, the date comes out and it becomes *a year off I am saving for*.
  > - Decide whether the figure stays in. It is my number, not my employer's, but it is still a number about me on the internet.
  > - Jonas reads it first. It is his decision too.

  Still to write: about 600 words. The middle section on choosing a monthly figure is three bullet points and a shrug. Noor has not seen it.

  Related: [[🕯️ How much is enough for a year off]] and [[✏️ Jot - 18,000 is four months not six]].

  **Open questions**

  1. Is this an issue about systems, or a personal announcement wearing a systems hat? Noor will say the second.
  2. Does *four months, not six* read as a complaint? It is not one. It is the most useful sum I did all year.
  3. What is the question at the end? Candidate: *what are you saving, and do you know how fast you will spend it?*
Type: content
Content_Type: 📧 Newsletter
Platform: 📰 Newsletter
Content_Pillar: 🚀 Personal Brand
Target_Audience: Readers who are saving towards something large and have only ever watched the balance
Repurposed_From: The personal half of the note behind issue 39, and the bathtub from issue 42.
Related_Projects:
  - "[[📂 Slack in the System - 2025 issues]]"
Related_Goals:
  - "[[🎯 Fill the sabbatical fund to 18,000 euros]]"
  - "[[🎯 Publish 24 issues of Slack in the System]]"
Status: ✍️ Drafting
Publish_Date: 2026-01-08
Views: 0
Likes: 0
Comments: 0
URL: ""
Action_Items:
  - text: Draft the opening and the turn
    completed: true
  - text: Rewrite the ending after the 28th
    completed: true
  - text: Write the middle section
    completed: false
  - text: Jonas reads it
    completed: false
  - text: Tell Katarina before any reader knows
    completed: false
  - text: Decide whether the figure stays in
    completed: false
  - text: To Noor by 5 January
    completed: false
  - text: Schedule for 8 January, 07:30
    completed: false
tags:
  - content
  - creator
Header_Schema:
  - color: "#0aaef5"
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
    formula: ""
  - color: "#e5e7eb"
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
    formula: ""
  - color: "#e5e7eb"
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
    formula: ""
  - color: "#e5e7eb"
    icon: 📅
    label: Date
    key: ""
    type: formula
    options: []
    formula: "const s = String(p.Publish_Date && p.Publish_Date.toISODate ? p.Publish_Date.toISODate() : (p.Publish_Date || '')).slice(0, 10); const m = window.moment; return /^\\d{4}-\\d{2}-\\d{2}$/.test(s) && m ? m(s, 'YYYY-MM-DD').format('D MMMM YYYY') : '--';"
    subFormula: "const s = String(p.Publish_Date && p.Publish_Date.toISODate ? p.Publish_Date.toISODate() : (p.Publish_Date || '')).slice(0, 10); const m = window.moment; if (!/^\\d{4}-\\d{2}-\\d{2}$/.test(s) || !m) return ''; const st = String(p.Status || ''); const pl = String(p.Platform || ''); const w = /publish/i.test(st) ? (/newsletter/i.test(pl) ? 'Sent' : /talk/i.test(pl) ? 'Given' : 'Published') : /schedul/i.test(st) ? 'Scheduled' : 'Planned'; return w + ' · ' + m(s, 'YYYY-MM-DD').format('dddd');"
  - color: "#e5e7eb"
    icon: 🤝
    label: For
    key: ""
    type: formula
    options: []
    formula: "const L = [].concat(p.Linked_Client || []).map((x) => String(x && x.path ? x.path : x || '').replace(/^!?\\[\\[|\\]\\]$/g, '').split('|')[0]).filter(Boolean); const F = L.map((n) => app.metadataCache.getFirstLinkpathDest(n, '')).filter(Boolean); if (!F.length) return '--'; return { html: F.map((f) => f.basename.replace(/^[^\\p{L}\\p{N}]+/u, '').split(' - ')[0]).join(', '), link: F[0].path };"
    hideEmpty: true
Dashboard_Layout:
  - color: "#0aaef5"
    icon: 🪝
    label: HOOK
    key: Hook
    type: textarea
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
    autoHeight: true
    plainFrame: true
  - color: "#0aaef5"
    icon: 📝
    label: NOTES
    key: Notes
    type: textarea
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
    autoHeight: true
    plainFrame: true
  - color: "#0aaef5"
    icon: ☑️
    label: STEPS
    key: Action_Items
    type: action_items
    folder: ""
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
    foldDone: true
    itemName: STEP
    itemNames: steps
    flush: true
  - color: "#0aaef5"
    icon: 📊
    label: HOW IT LANDED
    key: ""
    type: content_metrics
    folder: ""
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: "#0aaef5"
    icon: ✍️
    label: DRAFT
    key: Draft
    type: content_draft
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#0aaef5"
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
  - color: "#0aaef5"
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
  - color: "#0aaef5"
    icon: 🔗
    label: LINKED FROM
    key: ""
    type: linked_from
    folder: ""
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
syl-icon: 🏦
created: 2025-12-22
updated: 2025-12-30
demo: true
---

<div class="syl-aurora"></div>

```sylvics-view
EntityDashboardHero
```
