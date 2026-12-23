---
Cover: ""
Hook: On 12 February I stood in a room and said a launch was not ready. The estimate I had given in December was not unlucky. **It was the estimate I always give, and it has never once been right.**
Draft: |-
  This issue is a week late. It is about an estimate, so that seems only fair.

  Two weeks ago I stood in a meeting and recommended that we move a launch by three weeks. I was the person who had given the original date. I gave it in December, with confidence, on a slide.

  Afterwards I did something I should have done before the slide. I wrote down every launch I have been close enough to watch, and next to each one, how late it was. Not one was early. Not one was on time. The typical one was late by more than a month. I knew every one of those stories. I had been in most of them. And in December I estimated this launch as if none of them had happened, by adding up the tasks in front of me.

  That is called the inside view, and I am now fairly sure it is the only view most plans are ever made from.

  Then I read an essay by an engineer who went and looked at how actual time compares with estimated time across many tasks. The finding I cannot stop thinking about: the errors are not symmetrical. A task is rarely done in half the time. It is quite often done in three times the time, and now and then in ten. So the typical task lands near its estimate and the *average* task lands well past it, because the long ones are so very long.

  Lateness, in other words, is a multiple. We pad by adding a week. We should be multiplying.

  What I would say in December, if I had it again: here is the date the tasks add up to. Here is what the last several launches did to dates like that. I believe the second number.

  What would your last five dates say about your next one?
Notes: |-
  **Due 20 February. Published 27 February.** The first issue I have missed since 2023, made good a week late.

  Built from two notes that arrived in the same bad fortnight:

  1. [[💎 My launch estimates ignore every launch I have seen]]
  2. [[💎 Late projects are late by a multiple and not by a margin]]

  The second comes from [[📰 Why software projects take longer than you think]], which I read on the 21st, the first day I could read anything. The event itself is [[📜 Slip the launch from 18 February to 11 March]].

  **What I left out on purpose:** the company, the product, the customers, every number from the load test, and who in the room said what. The story survives without any of it. Read it three times for leaks.

  Noor's three, returned in forty minutes:
  - *Cut* the apology for being late. *You are telling them about lateness. Just be late.*
  - *Question:* what would you have said in December if you had believed this?
  - *Liked:* the last line.

  > [!tip] What I did not expect
  > I thought readers would mind the missed week. The lateness was the thing they liked.

  **Built from**

  - [[💎 My launch estimates ignore every launch I have seen]]
  - [[💎 Late projects are late by a multiple and not by a margin]]
  - [[📖 Bernhardsson on why projects run late]]
  - [[📖 Kahneman on the planning fallacy]]

  **How it got out**

  - *27 February:* Sent at 07:30. Nineteen replies by lunch, 31 by the evening. The most ever.
  - *26 February:* Noor's three comments back in forty minutes. Cut the apology.
  - *24 February:* First 400 words, written after the walk on day one of the walk-first experiment.
  - *21 February:* Read the Bernhardsson essay at the gym café. The issue exists from this point.
  - *20 February:* Due today. Nothing written. Went to the doctor instead.
Type: content
Content_Type: 📧 Newsletter
Platform: 📰 Newsletter
Content_Pillar: 🗣️ Opinion
Target_Audience: People who give dates for a living and have had to take one back
Repurposed_From: ""
Related_Projects:
  - "[[📂 Slack in the System - 2025 issues]]"
Related_Goals:
  - "[[🎯 Publish 24 issues of Slack in the System]]"
Status: ✅ Published
Publish_Date: 2025-02-27
Views: 742
Likes: 71
Comments: 31
URL: ""
Action_Items:
  - text: "Write anything at all (20 February: nothing)"
    completed: false
  - text: 400 words on Monday the 24th, after the walk
    completed: true
  - text: Finish Tuesday and Wednesday
    completed: true
  - text: Read three times for anything that identifies my employer
    completed: true
  - text: To Noor
    completed: true
  - text: Send, a week late, without apologising
    completed: true
  - text: Answer all 31 replies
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
syl-icon: 📅
created: 2025-02-26
updated: 2025-03-02
demo: true
---

<div class="syl-aurora"></div>

```sylvics-view
EntityDashboardHero
```
