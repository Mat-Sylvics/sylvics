---
AreaType:
  - Business & Career
ContentType: Literature
tags:
  - Logic
  - Design
  - Society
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
  *Paraphrase, not quotation: the whole of [[📕 How to Lie with Statistics]], ten short chapters.*

  Huff, a journalist and not a statistician, wrote a field guide to the ways a true number can leave a false impression. Each chapter is one trick. The **sample** that selected itself. The **average** chosen from mean, median and mode according to which flatters. The figure given with **no range and no sample size**. The difference too small to matter, reported as news. The graph with the **bottom cut off** so that a ripple looks like a cliff. The picture whose height doubles and whose area therefore quadruples. The number that is accurate and about **something else**. And the two things that rose together, presented as cause and effect.

  He ends by turning it round: five questions for talking back to a statistic.

  It is seventy years old, breezy, crude in places, and I recognised a slide of my own in chapter 5.
Permanent_Links:
  - "[[💎 A chart is an argument and can be cross-examined]]"
Top_Highlights:
  - highlight: Cut the bottom off the vertical axis and stretch what remains, and a ten percent rise fills the page.
    notes: Chapter 5. My Q4 chart of resolution times started at 40 minutes, not zero. I did not intend to deceive anyone. That is rather his point.
  - highlight: An unqualified *average* could be any of three numbers, and the writer has usually picked.
    notes: Chapter 2. The reason I dislike an average without a spread.
  - highlight: "The interesting facts are often the ones left out: how many were asked, how much the results varied, compared with what."
    notes: Chapter 3. The missing comparison is the most common lie I see at work, and nobody means it.
  - highlight: If you cannot prove what you want, prove something near it and let the reader make the jump.
    notes: Chapter 7. *Tickets closed* presented as *problems solved*.
  - highlight: Before accepting a figure, ask who is saying it, how they know, what is missing, whether the subject has been changed, and whether it makes sense.
    notes: Chapter 10. His five questions. Mine overlap with three of them.
Source:
  - "[[📕 How to Lie with Statistics]]"
syl-icon: 📊
Dashboard_Prefix: LITERATURE NOTE
created: 2025-04-19
updated: 2025-04-24
demo: true
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> ## Read where, and how
>
> Easter weekend in Averley, finished on Good Friday, written up this afternoon at Mum's kitchen table after helping at her reading morning. It is on the course list as light relief. It took three sittings and one of them was a bath.
>
> ## The catalogue
>
> | Chapter | The trick | Where I have seen it |
> |---|---|---|
> | 1 | A sample that chose itself | Survey of customers who answer surveys |
> | 2 | The convenient average | Mean resolution time, dragged by six monsters |
> | 3 | The missing figures | *Up 30 percent*, from what, among how many |
> | 4 | A difference inside the noise | Two teams ranked on a gap of nothing |
> | 5 | The truncated axis | My own slide |
> | 6 | Pictures scaled in two dimensions | Any infographic with growing icons |
> | 7 | The nearly relevant number | Activity reported as outcome |
> | 8 | Correlation presented as cause | Customers who use the feature churn less |
> | 9 | All of the above, on purpose | Rare, in my experience |
> | 10 | How to talk back | The useful chapter |
>
> ## What I take from it
>
> **A chart is a claim someone is making**, and it has an author with a purpose even when the author is me on a Thursday. Once I think of it that way, the right response to a chart is the response to any argument: what is it asking me to believe, and what would I need to see to disbelieve it.
>
> I rewrote his five questions as my own in [[🧭 Five questions to ask a chart]]: what is the axis, what is missing, compared with what, who made it, what would change it. His *does it make sense* I dropped because it flatters the person asking. His *who says so* I kept.
>
> ## What I do not take
>
> > [!note] The book has its own missing figures
> > Huff assumes the liar is always someone else: an advertiser, a politician. Most misleading charts I meet are made by honest, hurried people using the default settings. He has no chapter on that. And it is worth knowing that he later took the tobacco industry's money to cast doubt on the evidence about smoking, using this same toolkit. The method cuts both ways. Scepticism without a standard of proof is just a way of not believing things you dislike.
>
> It is also dated in the manner of a 1954 American paperback: the jokes, the cartoons, the assumptions about who reads statistics. I winced twice.
>
> ## What it produced
>
> [[💎 A chart is an argument and can be cross-examined]], written here before lunch.
>
> *Added 24 April:* [[📝 Issue 38 - The chart that won the meeting]] went out this morning. It is this note with my truncated axis as the opening story.
>
> ## Related notes
>
> - [[🧭 Five questions to ask a chart]]
> - [[📝 Issue 38 - The chart that won the meeting]]
> - [[📖 Spiegelhalter on uncertainty]]

```sylvics-view
EntityDashboardHero | {section: 1}
```

> [!syl-hidden]
> - In : *How to Lie with Statistics* (1954), all ten chapters
> - Huff argues that : statistics mislead less through false numbers than through selection, presentation and omission, and that a reader can learn to question them
> - by stating that : biased samples, chosen averages, absent comparisons, distorted graphs and misplaced causation each have a recognisable signature, and a short set of questions exposes most of them
