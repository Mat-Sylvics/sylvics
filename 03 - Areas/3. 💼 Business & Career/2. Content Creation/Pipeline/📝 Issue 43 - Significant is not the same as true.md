---
Cover: ""
Hook: The test came back significant. Somebody said *so it works*. **Significant is a statement about how surprising the data would be. It is not a statement about whether the thing is true.**
Draft: |-
  A test finishes. The dashboard says significant. Someone in the meeting says, so it works, and the feature goes on the roadmap as a fact.

  I have said that sentence myself. This spring I sat an exam on what it actually means, and the gap between the two is wide enough to matter.

  When a result is called significant at the usual level, it means this and only this: if the change truly did nothing, data as lopsided as ours would turn up less than one time in twenty. It is a statement about how surprised we should be, on the assumption that there is no effect.

  It is not the probability that the feature works. It is not the size of the improvement. And it is not, as I wrote in my first draft before a statistician among you corrected me, the chance that the result is a fluke.

  Here is why the difference bites. Suppose you test a hundred ideas, and suppose, honestly, that ten of them are real improvements. A decent test will catch about eight of the ten. But it will also, by its own one-in-twenty rule, wave through four or five of the ninety duds. So you hold thirteen significant results, and roughly a third of them are nothing.

  The fewer of your ideas are truly good, the worse this gets. If only two in a hundred are real, most of your winners are false.

  A well-known paper made this argument about published medical research twenty years ago. It applies without alteration to a product team's experiment log.

  Three habits, then. Ask how plausible the idea was before the test. Report the size of the effect with a range, never the verdict alone. And when it matters, run it again.

  How many of your team's significant wins have ever been tested twice?
Notes: |-
  Built from [[💎 A significant result is not the same as a true one]], with two sources underneath:

  - [[📖 Ioannidis on false findings]]: why low prior odds and small studies make most positive findings unreliable
  - [[📖 Wasserstein and Lazar on p-values]]: the statisticians' own six principles

  **The correction.** Mei Lin Chen is a reader and a biostatistician, and she has corrected me twice before, kindly and in public. This time I sent her the paragraph on p-values on Tuesday and asked. I had written that p is *the chance the result is a fluke*. It is not. It is how often you would see data like this if there were truly nothing there. She sent back two sentences and I used them nearly whole. **Applied before sending**, which is the right order.

  The first issue to the larger list: about 1,800 people now, a quarter of whom have only ever read one thing of mine, about a bathtub.

  Sent on the morning of a stiff first meeting with a new manager. Sixteen replies. The issue went out. That was the day's win.

  **Built from**

  - [[💎 A significant result is not the same as a true one]]
  - [[📖 Ioannidis on false findings]]
  - [[📖 Wasserstein and Lazar on p-values]]
  - [[🔤 p-value]]
Type: content
Content_Type: 📧 Newsletter
Platform: 📰 Newsletter
Content_Pillar: 🎓 Education
Target_Audience: People who run experiments at work and report the winner
Repurposed_From: ""
Related_Projects:
  - "[[📂 Slack in the System - 2025 issues]]"
Related_Goals:
  - "[[🎯 Publish 24 issues of Slack in the System]]"
Status: ✅ Published
Publish_Date: 2025-07-03
Views: 880
Likes: 57
Comments: 16
URL: ""
Action_Items:
  - text: Draft
    completed: true
  - text: Send the p-value paragraph to Mei Lin Chen
    completed: true
  - text: Apply her correction before sending
    completed: true
  - text: To Noor
    completed: true
  - text: Check the arithmetic of the hundred ideas twice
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
syl-icon: 🔬
created: 2025-07-03
updated: 2025-07-06
demo: true
---

<div class="syl-aurora"></div>

```sylvics-view
EntityDashboardHero
```
