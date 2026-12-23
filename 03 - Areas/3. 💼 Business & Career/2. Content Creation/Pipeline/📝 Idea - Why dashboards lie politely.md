---
Cover: ""
Hook: "A chart in a meeting can be argued with. A dashboard cannot: it is always there, always green or red, and it never has to say what it left out. **Dashboards lie politely.**"
Draft: |-
  NOT A DRAFT YET. Two paragraphs written straight after the hook so that the idea has somewhere to stand. Do not polish.

  When somebody shows a chart in a meeting you can ask them things. Compared with what? Where does the axis start? What happened in March? The chart has an author and the author is in the room, slightly nervous, holding the clicker.

  A dashboard has no author in the room. It was built once, by someone who has since moved teams, and now it simply is. It is green or it is red. Nobody presents it, so nobody is asked what it leaves out, and after a few weeks nobody remembers that it leaves anything out at all.

  It is not lying, exactly. It answers the question it was built to answer, on time, every morning, and it is far too polite to mention that the question has changed.

  [needs: a story I can tell without naming a product. None yet.]
  [needs: what to do about it. Perhaps every dashboard should carry the date of the last time someone argued with it.]
Notes: |-
  One line, typed at Chalkline between attempts, and then this paragraph so that I can find out later what I meant.

  It would stand on [[💎 A chart is an argument and can be cross-examined]]. Issue 38 was about a chart that someone presents. This is about a chart nobody presents, which is worse, because there is no person to ask.

  It came out of [[📂 Carrier Scorecards discovery]]: a scorecard is a dashboard about someone else, and I spent the first half of this month watching five people misread one that I had helped design.

  Nothing else yet, apart from two unpolished paragraphs in the draft box. No notes chosen, no story I can tell without naming a product. The date above is a guess.
Type: content
Content_Type: 📧 Newsletter
Platform: 📰 Newsletter
Content_Pillar: 🗣️ Opinion
Target_Audience: Anyone with a dashboard open in a browser tab that they have stopped really reading
Repurposed_From: A single line typed on the phone at the climbing wall. Would be a sequel to issue 38.
Related_Projects:
  - "[[📂 Slack in the System - 2025 issues]]"
  - "[[📂 Carrier Scorecards discovery]]"
Related_Goals:
  - "[[🎯 Publish 24 issues of Slack in the System]]"
Status: 💡 Idea
Publish_Date: 2026-01-22
Views: 0
Likes: 0
Comments: 0
URL: ""
Action_Items:
  - text: Write the hook down
    completed: true
  - text: Find two more notes that already agree with it
    completed: true
  - text: Wait until the scorecard work can be talked about in general terms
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
syl-icon: 📊
created: 2025-11-22
updated: 2025-11-22
demo: true
---

<div class="syl-aurora"></div>

```sylvics-view
EntityDashboardHero
```
