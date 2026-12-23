---
Cover: ""
Hook: In 1956 a trucking man put fifty-eight metal boxes on an old tanker. The box was not clever. **What changed the world was everyone agreeing on the size of the corners.**
Draft: |-
  My father was a crane mechanic at a river port, and when I was small he would take me along the quay on Saturday mornings and tell me the names of the cranes. What I remember being lifted was sacks, drums, crates and bundles of timber, each one a slightly different problem. By the time I was a teenager it was boxes. All the same box.

  The story of that box is odder than it looks. In 1956 a man who owned a trucking company loaded fifty-eight truck bodies, without their wheels, onto the deck of a converted tanker and sailed them down the American coast. It worked. Loading cost a fraction of what it had cost by hand.

  But the box did not change shipping in 1956. It took about a decade, and what took the decade was not engineering. It was arguing. How long should the box be? How tall? Where exactly should the fittings on the corners go, so that any crane in any port could pick up any box from any ship? Committees met for years over a few centimetres of steel.

  Once the corners were agreed, everything else became possible. Ships could be designed around the box. So could cranes, lorries, railway wagons and entire ports. Nobody had to think about the box again, which freed them to think about everything else.

  I find this very cheering as a product person. We are taught to look for the clever part. But the largest change to world trade in a century was an agreement about something dull, made so thoroughly that it disappeared.

  What is the dull thing in your product that everyone handles slightly differently? What would open up if it were simply the same everywhere?
Notes: |-
  Built from [[💎 Standardising the boring part is what frees the interesting part]] and, afterwards, [[📖 Levinson on the container]].

  **The order things happened in**, because it is slightly back to front:

  1. Saturday 10 May: wrote the issue early, at Lantern Coffee, so that the holiday could be a holiday. The argument came first: my father's quay, the cranes he named for me, and a half-remembered fact about box sizes.
  2. Monday 12 May: started *The Box* and found the half-remembered fact was better than I remembered. Rewrote the opening from the first chapters.
  3. Thursday 15 May: scheduled, a week ahead. That is [[📌 Schedule issue 40 before leaving]], done a day inside its deadline.
  4. Thursday 22 May, 07:30: it sent itself while we were on a train to Sintra, inside a cloud.

  I did not open the dashboard until Saturday. Fourteen replies were waiting, and one coffee invitation from a reader in Lisbon that I had already accepted by other means.

  > [!note]
  > The literature note was written after the trip, once I had finished the book within sight of an actual container terminal. The issue is thinner than the note. I have left it.

  **Read alongside**

  - [[📕 The Box]]
  - [[🔭 How the container changed ports]]
  - [[✈️ Lisbon and Sintra in May]]
  - [[🎫 Container exhibition at the Maritime Museum]]
Type: content
Content_Type: 📧 Newsletter
Platform: 📰 Newsletter
Content_Pillar: 💡 Industry Insight
Target_Audience: Readers who like operations history more than they admit
Repurposed_From: ""
Related_Projects:
  - "[[📂 Slack in the System - 2025 issues]]"
Related_Goals:
  - "[[🎯 Publish 24 issues of Slack in the System]]"
Status: ✅ Published
Publish_Date: 2025-05-22
Views: 653
Likes: 48
Comments: 14
URL: ""
Action_Items:
  - text: Write it on Saturday the 10th
    completed: true
  - text: Rewrite the opening after starting the book
    completed: true
  - text: To Noor before she asks
    completed: true
  - text: "[[📌 Schedule issue 40 before leaving]]"
    completed: true
  - text: Do not check the dashboard in Lisbon
    completed: true
  - text: Reply to everyone on the 26th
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
syl-icon: 🚢
created: 2025-05-15
updated: 2025-05-26
demo: true
---

<div class="syl-aurora"></div>

```sylvics-view
EntityDashboardHero
```
