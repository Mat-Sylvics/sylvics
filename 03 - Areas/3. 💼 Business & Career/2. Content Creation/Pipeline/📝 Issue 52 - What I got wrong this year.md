---
Cover: ""
Hook: In February I told you my estimates were wrong by a multiple. **It is December, so I went back and checked every prediction I made in these letters this year. Reader, it was not only the launch.**
Draft: |-
  In February I wrote to you about an estimate I gave and the one I should have given. The argument was that my dates are not unlucky, they are wrong in a consistent direction, and by a multiple.

  It seemed only fair to end the year by checking everything else I predicted. So I went back through these letters and my own notes and collected every sentence shaped like a forecast.

  The launch. I said a date in December and moved it by three weeks in February. That one you know. Late by a multiple of the padding I had allowed.

  The issue that would travel. In March I told a friend that the piece about exceptions was the best thing I would write this year and that people would pass it around. It did respectably. The one that actually travelled was about a bathtub, which I thought of as a tidy little explainer and nearly did not send.

  The skipped fortnight. I was certain that missing an issue in July would cost me readers. I checked. It cost nothing that I can distinguish from an ordinary fortnight.

  Twenty-four issues. This is the fifty-second letter and the twenty-second of the year. There is one more to come. Twenty-three.

  So: four forecasts, one roughly right. And the one I got roughly right is the one I trust least, because I cannot tell whether I was good or the target was close.

  The pattern is the February pattern. Each time, I reasoned from the inside, from how the thing felt to me, and each time there was an outside view available that I did not consult. How often do my launches hold their date? How often does the piece a writer loves turn out to be the one readers love?

  Next year I am going to write the forecasts down when I make them, with a number attached.

  What did you predict in January? Have you looked?
Notes: |-
  The annual accounting, a fortnight before the index.

  Built from the same two notes as issue 34, on purpose, to see whether I had learned what I said I had learned:

  - [[💎 Late projects are late by a multiple and not by a margin]]
  - [[💎 My launch estimates ignore every launch I have seen]]

  I went through [[Running record of outcomes]] and every issue since January and pulled out anything shaped like a prediction. There were more than I expected and I was right about fewer.

  **What is in:** the launch date; the issue I thought would travel and the one that did; the skipped fortnight I thought would cost readers; twenty-four issues.

  **What is out, deliberately:** the largest thing I was wrong about this year, which was my own chances of something at work in November. I spoke about it once in public last week, in a room, to people who had come to hear it. A newsletter is a different sort of public and my employer is one search away. It stays in the vault.

  Noor's three, from Copenhagen:
  - *Cut* the opening joke about January resolutions.
  - *Question:* were you wrong, or were you unlucky? *You of all people should say which.*
  - *Liked:* the paragraph where I am right about something and suspicious of it.

  Written in a cold flat with a hot-water bottle. Twenty-six replies, many containing a reader's own worst forecast of the year, which made for a very good Sunday.

  **Built from**

  - [[💎 Late projects are late by a multiple and not by a margin]]
  - [[💎 My launch estimates ignore every launch I have seen]]
  - [[🧩 The outside view]]
  - [[📝 Issue 34 - The estimate I gave and the one I should have]]

  **The forecasts, scored**

  | Forecast | Made | Outcome | Verdict |
  |---|---|---|---|
  | The launch date holds | December 2024 | Moved three weeks | **Wrong**, by a multiple |
  | Issue 36 will travel | March | It was issue 42 | **Wrong** |
  | Skipping an issue costs readers | July | No visible cost | **Wrong** |
  | 24 issues this year | January | 23 | **Close**, and I distrust it |

  One I kept out of the issue is scored in [[🕯️ After the no]].
Type: content
Content_Type: 📧 Newsletter
Platform: 📰 Newsletter
Content_Pillar: 🚀 Personal Brand
Target_Audience: Readers who keep a list of their wins and no list of their forecasts
Repurposed_From: ""
Related_Projects:
  - "[[📂 Slack in the System - 2025 issues]]"
Related_Goals:
  - "[[🎯 Publish 24 issues of Slack in the System]]"
Status: ✅ Published
Publish_Date: 2025-12-04
Views: 1254
Likes: 102
Comments: 26
URL: ""
Action_Items:
  - text: Collect every prediction from the year's issues
    completed: true
  - text: Mark each right, wrong or cannot tell
    completed: true
  - text: Decide what stays out
    completed: true
  - text: Draft
    completed: true
  - text: To Noor
    completed: true
  - text: Answer her question in the text
    completed: true
  - text: Schedule 07:30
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
syl-icon: 🧾
created: 2025-12-04
updated: 2025-12-07
demo: true
---

<div class="syl-aurora"></div>

```sylvics-view
EntityDashboardHero
```
