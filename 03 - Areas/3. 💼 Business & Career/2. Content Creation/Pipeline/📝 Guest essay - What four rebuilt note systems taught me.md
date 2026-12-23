---
Cover: ""
Hook: "Four systems in five years: one long document, forty folders, forty plugins, and one of my own design that I abandoned at seventy percent. **Each rebuild started in a week when a piece of writing got hard. The fifth system is one I did not build, and I have used it for nine months.**"
Draft: |-
  [Opening section as published. The full 1,800 words are on The Product Ledger's site.]

  In August 2022, a little after midnight, I selected six hundred notes and deleted them.

  They were not bad notes. Some of them were three years old and had taken real effort. I deleted them because the folders they lived in were wrong. I had decided that evening that the structure was the reason I never used them, and you cannot fix a structure with the old notes still in it. So I cleared the ground.

  That was the end of my second system. I have had four.

  The first was one long document per year. By 2021 it could not be searched in any way that found things. The second was folders, and you know how that ended. The third was a linked-notes setup with forty plugins and a daily template that took eleven minutes to complete, which I timed, once, and then went on completing for another year. The fourth I designed myself, over an autumn, with a care I have rarely brought to anything I was paid for. I stopped at about seventy percent.

  I am a product manager. If a team I worked with had rebuilt the same internal tool four times in five years and shipped nothing with it, I would know exactly what to call that. I would say the tool was not the problem. I would ask what the rebuilding was protecting them from.

  It took me an embarrassingly long time to ask myself. When I did, I went back through my calendar and found the start date of each rebuild. Then I looked at what else was happening that week.

  Every time, without exception, I was in the middle of a piece of writing that had become difficult.

  This essay is about what I learned from that, in three parts: what the rebuilding was for, why a product person is especially prone to it, and what I am doing instead.
Notes: |-
  **Published 30 September in The Product Ledger. 1,800 words.** My name on someone else's site, which felt different from my own list in a way I had not expected: nobody there has agreed to like me.

  **Where it came from.** [[🔍 Talk - what four rebuilt systems taught me]], an idea from January for a twenty-minute talk. When Desmond Achebe wrote in August asking for an essay, I opened that note, found the outline was already an essay with headings, and wrote from it. The commission and terms are in [[🤝 The Product Ledger - guest essay]]; the work was [[📌 Write the guest essay for The Product Ledger]], sent a day early.

  **Built from** [[💎 A system I keep rebuilding is a system I am not using]]. The raw material is the wreck of [[📂 Rebuild my notes system, attempt four]], which I kept in the archive for exactly this.

  **The edit.** [[📞 Edit call with Desmond]], 16 September. He cut 300 words, nearly all from the section describing system three in loving detail. *You are still proud of it,* he said. *That is the essay, but you only need to show it once.* He was right. Noor had said the same thing in different words and I had kept the paragraphs anyway.

  What I would change now:
  - The ending is neater than the truth. Nine months is not a proof.
  - I should have named the itch list earlier. It is the only practical idea in the piece.

  > [!note] Afterwards
  > Fee invoiced on 1 October, paid on the 30th. Some readers found the newsletter through it. I did not count them separately and am trying to keep it that way.

  **Built from**

  - [[💎 A system I keep rebuilding is a system I am not using]]
  - [[💎 Writing is how I find out whether I understand]]
  - [[📖 Ahrens on notes that outlive projects]]
  - [[🕯️ What I was avoiding by rebuilding]]
  - [[📜 Delete system two and start again]]
Type: content
Content_Type: 📰 Article
Platform: 🖋️ Guest essay
Linked_Client:
  - "[[🤝 The Product Ledger - guest essay]]"
Content_Pillar: 🚀 Personal Brand
Target_Audience: "Readers of The Product Ledger: working product people, most of whom have a notes system and a second, better one planned"
Repurposed_From: The 20-minute talk I outlined in January and never gave. The essay kept its three-part structure and lost its slides.
Related_Projects:
  - "[[📂 Rebuild my notes system, attempt four]]"
  - "[[📂 Slack in the System - 2025 issues]]"
Related_Goals:
  - "[[🎯 Reach 2,500 newsletter subscribers]]"
Status: ✅ Published
Publish_Date: 2025-09-30
Views: 0
Likes: 0
Comments: 0
URL: ""
Action_Items:
  - text: Say yes to Desmond
    completed: true
  - text: Outline from the January talk idea
    completed: true
  - text: "[[📌 Write the guest essay for The Product Ledger]]"
    completed: true
  - text: "Edit call: lose 300 words and do not argue"
    completed: true
  - text: Submit a day early
    completed: true
  - text: Invoice
    completed: true
  - text: Add the published link once I have checked it is stable
    completed: false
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
syl-icon: 🧱
created: 2025-09-30
updated: 2025-10-30
demo: true
---

<div class="syl-aurora"></div>

```sylvics-view
EntityDashboardHero
```
