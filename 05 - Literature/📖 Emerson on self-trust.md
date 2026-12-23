---
AreaType:
  - Spirituality & Meaning
ContentType: Literature
tags:
  - Philosophy
  - Literature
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
  [[🏛️ Ralph Waldo Emerson]]'s essay is a sermon with one text: **trust yourself**. Its best argument comes at the start. We recognise our own discarded thoughts in the work of people we admire, and they come back to us with a borrowed majesty. Someone else said, with confidence, what we had thought and set aside because it was only ours. The lesson he draws is to hold to the private conviction, even against the room.

  From there he attacks everything that pulls a person off that centre. **Conformity**: society is in league against the independence of each of its members and pays for compliance in comfort. **Consistency**: fear of contradicting what you said yesterday, which keeps you loyal to a past self for the sake of appearances. He says to speak today's thought in hard words and tomorrow's likewise, and to accept being misunderstood. **Imitation**, **envy**, and dependence on travel, property, institutions or the good opinion of others, all treated as forms of the same leaning.

  His claim is that nothing can bring you peace but yourself, and that a person who stands on their own judgement is worth more to others than one who mirrors them.
Permanent_Links:
  - "[[💎 Dignity is not the same as never asking for anything]]"
Top_Highlights:
  - highlight: We meet our own rejected thoughts in great work, and they shame us for not having trusted them.
    notes: The opening. True of every idea I did not write down.
  - highlight: "\"A foolish consistency is the hobgoblin of little minds.\""
    notes: His words, public domain. Note the adjective. People drop *foolish* and make him defend every change of mind.
  - highlight: To be great is to be misunderstood, he says, and lists the misunderstood.
    notes: The weakest step. Being misunderstood is also what happens when you are unclear.
  - highlight: Envy is ignorance and imitation is a kind of self-destruction.
    notes: Each person has one plot of ground to till and nobody else can tell them what grows there.
  - highlight: He would refuse a claim on his charity from people who are not his own.
    notes: The passage where I stop. See below.
Source:
  - "[[📰 Self-Reliance]]"
syl-icon: 🌲
Dashboard_Prefix: LITERATURE NOTE
created: 2025-09-06
updated: 2025-09-13
demo: true
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> *Public domain. One sentence quoted. The rest is paraphrase. Read on 5 and 6 September, while drafting the promotion case.*
>
> ## Why I read it then
>
> [[📂 Promotion case for Group Product Manager]] is a document in which I have to say, in plain sentences, that I am good at something. Three drafts in, every claim had a qualifier and a co-author. I wanted a dose of someone with no such difficulty.
>
> ## What I take
>
> - **The first paragraph, whole.** Trusting a thought because it is mine is not arrogance. It is the only way the thought gets tested.
> - **Consistency, read correctly.** He does not say consistency is foolish. He says a *foolish* one is: holding a position because I once held it in public. I changed my mind about the launch date in February and it was the best decision of the quarter.
> - **Do your own work.** The case got shorter after this. I cut the sentences that existed to pre-empt objections.
>
> ## What I leave
>
> 1. **The self-made fiction.** He writes as if a person could stand entirely on their own centre. I live in a tenement where the woman downstairs has my key and feeds my cat. Dad named every crane on the quay to me before I could read. Nobody arrives at a self alone, and a self-reliance that forgets this is ingratitude with good prose.
> 2. **The contempt.** For the crowd, for charity, for anyone who asks him for something. He admits to giving the occasional dollar and being ashamed of it. I find that passage ugly, and I think he half means it to be.
> 3. **Half magnificent, half exhausting.** Every sentence is pitched as the last word. By the middle I wanted one ordinary clause.
>
> ## The knot
>
> Here is what took me a week. On one reading, *self-reliance* means **never needing anything from anyone**, and so never asking. That was my reading for most of my working life, and it is why I waited to be offered a role and did not request it. But asking for the role in July was the more self-trusting act: it stated my own estimate of myself out loud and let the room disagree. **Leaning on no one and saying what you think you are worth are different things**, and Emerson, to be fair, is for the second.
>
> That became half of [[💎 Dignity is not the same as never asking for anything]]. The other half is a butler: [[📖 Ishiguro on dignity and wasted devotion]].
>
> Quote note: [[💬 A foolish consistency is the hobgoblin]].
>
> ## Questions it left me with
>
> - How do I tell a conviction from a mood? He offers no test. Writing it down and reading it a week later is the only one I have.
> - Where is the line between self-trust and not listening? Katarina's first feedback stung and was right.
> - What do I owe the people who made the self I am being told to rely on?

```sylvics-view
EntityDashboardHero | {section: 1}
```

> [!syl-hidden]
> - In : *Self-Reliance*, Ralph Waldo Emerson, 1841
> - Emerson argues that : a person should trust their own judgement above custom, reputation and their own past statements
> - by stating that : our best thoughts are the ones we dismiss as merely ours, that society rewards conformity and a false consistency, and that nothing outside a person can supply what their own conviction does
