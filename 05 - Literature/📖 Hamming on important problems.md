---
AreaType:
  - Business & Career
ContentType: Literature
tags:
  - Science
  - Productivity
  - Philosophy
cssclasses:
  - dashboard
  - cards
  - sylvics-dashboard
  - preserve-scroll
  - sylvics-fullscreen
  - sylvics-up
sylvics-fullscreen: true
sylvics-up: "[[📖 0. Literature Masterpage]]"
Dashboard_Theme: Literature
Header_Schema:
  - color: "#c026d3"
    icon: 🚦
    label: Status
    key: Literature_Status
    type: select
    options:
      - 📥 Inbox
      - 🟡 Processing
      - 🟢 Processed
    formula: ""
    folder: ""
    hideZero: false
  - color: "#e5e7eb"
    icon: 🏷️
    label: Topics
    key: tags
    type: multi_select
    options:
      - Philosophy
      - Psychology
      - Technology
      - Productivity
      - Business
      - Science
      - History
      - Art
      - Literature
      - Society
      - Logic
      - Design
    formula: ""
    folder: ""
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
  - color: "#e5e7eb"
    icon: 💎
    label: Permanent Notes
    key: Became
    type: formula
    options: []
    formula: |
      if (!dv || !p || !p.file) return '--';
      let seen = {};
      let n = 0;
      try {
        let own = Array.isArray(p.Permanent_Links) ? p.Permanent_Links : (p.Permanent_Links ? [p.Permanent_Links] : []);
        for (let l of own) {
          let name = String((l && l.path) ? l.path : l).replace(/\[\[|\]\]/g, "").split("|")[0].split("/").pop().replace(/\.md$/, "");
          if (name && !seen[name]) { seen[name] = true; n++; }
        }
        let cited = dv.pages('"06 - Permanent"').where(x => String(x.Source || "").includes(p.file.name));
        for (let x of cited) {
          let name = x.file.name;
          if (name && !seen[name]) { seen[name] = true; n++; }
        }
      } catch (e) {}
      if (n === 0) return { html: "None yet", color: "#f59e0b" };
      return n === 1 ? "1 note" : n + " notes";
    folder: ""
    hideZero: false
Dashboard_Layout:
- color: '#c026d3'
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
- color: '#c026d3'
  icon: 📚
  label: SOURCE
  key: Source
  type: vault_links
  folder: ''
  options: []
  options2: []
  width: 50%
  hideZero: false
  allowCreate: true
- color: '#c026d3'
  icon: 💎
  label: PERMANENT NOTES
  key: Permanent_Links
  type: link_list
  folder: 06 - Permanent
  options: []
  options2: []
  width: 50%
  hideZero: true
  allowCreate: true
  addLabel: + Link a permanent note
- color: '#c026d3'
  icon: 🧵
  label: SYNTHESIS
  key: Synthesis
  type: textarea
  folder: ''
  options: []
  options2: []
  width: 100%
  hideZero: false
  allowCreate: true
  autoHeight: true
- color: '#c026d3'
  icon: ✨
  label: KEY IDEAS
  key: Top_Highlights
  type: sylvics_highlights
  folder: ''
  options: []
  options2: []
  width: 100%
  hideZero: false
  allowCreate: true
- color: '#c026d3'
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
- color: '#c026d3'
  icon: 🕸️
  label: CONNECTIONS
  key: ''
  type: neural_network
  folder: ''
  options: []
  options2: []
  width: 100%
  hideZero: false
  allowCreate: true
- color: '#c026d3'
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
- color: '#c026d3'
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
- color: '#c026d3'
  icon: 📝
  label: READING NOTES
  key: Literature_Notes
  type: canvas_break
  folder: ''
  options: []
  options2: []
  width: 100%
  hideZero: false
  allowCreate: true
- color: '#c026d3'
  icon: 🗣️
  label: IN SHORT
  key: In_Short
  type: canvas_break
  folder: ''
  options: []
  options2: []
  width: 100%
  hideZero: false
  allowCreate: true
Literature_Status: 🟢 Processed
Synthesis: |-
  Hamming spent decades at a famous laboratory watching who did work that lasted and who did not, and the lecture is his report. The scientists were about equally clever. The difference he saw was in **what they chose to work on**, and in a handful of habits around that choice.

  The centre of it is a story about a lunch table. He sat with a group from another field and asked them, over some weeks, what the important problems in their field were, then who was working on them, and finally why they themselves were not. He was not welcome at that table for long. One of them, he says, went away and thought about it, and did well afterwards.

  His definition of *important* is narrower than it sounds. A problem is not important because the consequences would be large. It is important if the consequences are large **and you have a reasonable attack**. So the working scientist keeps a short list of big problems with no way in yet, and drops everything when a way in appears.

  Around that: effort compounds like interest, luck favours whoever is prepared, and doubt and commitment have to be held together.
Permanent_Links:
  - "[[💎 Important problems are chosen and not assigned]]"
Top_Highlights:
  - highlight: Ask what the important problems in your field are, and why you are not working on one.
    notes: The question. It stings at any level of seniority.
  - highlight: Importance needs an attack as well as a payoff.
    notes: Saves the idea from grandiosity. Some big problems are simply not ready.
  - highlight: People who work with the door open are interrupted more and, years on, are working on better things.
    notes: Because they hear what matters. Uncomfortable for someone who blocks her mornings.
  - highlight: Knowledge and output grow like compound interest, so a little more effort early ends far ahead.
    notes: A claim about years. He admits what it cost him at home.
  - highlight: Doing the work is half. You also have to present it so that others stop and read.
    notes: He calls it selling and dislikes the word as much as I do.
  - highlight: Keep an afternoon a week for thinking about where the field is going.
    notes: The only item I could adopt on Monday.
Source:
  - "[[🎬 You and Your Research]]"
syl-icon: 🎯
Dashboard_Prefix: LITERATURE NOTE
created: 2025-09-27
updated: 2025-10-04
demo: true
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> *Paraphrase, not quotation. The 1995 recording of a talk he had been giving, in versions, for a decade. Watched across Friday night and Saturday morning, 26 and 27 September, the case having gone in at 16:10 on the Friday.*
>
> ## An admission about order
>
> [[📝 Issue 47 - Who chose your important problem]] went out on the 25th, two days **before** I watched this. I knew the lunch-table question secondhand, as most people do, and wrote the issue from that. Then I watched the lecture to see whether I had been fair to it. Mostly. The permanent note was written after.
>
> ## What the full lecture adds to the famous question
>
> - **It is about selection, with the effort taken as given.** He assumes you work hard. The lecture is about aim.
> - **Conditions are an excuse.** He says the people who wait for ideal conditions do not produce, and that constraints often make the work.
> - **Convert the obstacle.** When he was refused the programmers he wanted, he asked what the refusal implied, and ended up working on getting machines to write programs. I have a Marcus note that says the same in fewer words.
> - **Emotional commitment matters.** The ones who care are the ones whose minds keep at the problem at night.
>
> ## Turning it on my own roadmap
>
> Honest inventory for the case I had just submitted: most of what I have shipped in five years began as **someone else's priority** that I then made mine. Good priorities, mostly. But the case reads as a list of things done well, and Hamming would ask who picked them. [[📂 Promotion case for Group Product Manager]] is, underneath, a claim that I can choose.
>
> ## Where I resist
>
> 1. He describes a laboratory with patient funding and a culture of choosing one's own problem. Most of us are assigned. The honest version of his question at a company is narrower: *of what I could argue for, what matters most?*
> 2. The compound-interest passage is true and is also how people talk themselves out of evenings. He says plainly that he neglected his wife. I note that, and [[📖 Burkeman on finitude]], and keep my shutdown.
> 3. The open door. I think he is right, and I am keeping the two closed mornings anyway.
>
> Became [[💎 Important problems are chosen and not assigned]]. Compare [[📖 Drucker on managing oneself]]: Drucker asks where I belong, Hamming asks what I am for.
>
> ## Reading record
>
> - **Favourite:** yes, one of the few I would hand to someone else

```sylvics-view
EntityDashboardHero | {section: 1}
```

> [!syl-hidden]
> - In : *You and Your Research*, lecture, 1995 recording
> - Hamming argues that : lasting work comes from deliberately choosing important problems and arranging one's habits around them
> - by stating that : able people mostly differ in what they aim at, that a problem is important only if it has both a large payoff and a possible attack, and that effort, openness and presentation compound over a career
