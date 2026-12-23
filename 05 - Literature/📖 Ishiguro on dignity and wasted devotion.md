---
AreaType:
  - Relationships & Social
ContentType: Literature
tags:
  - Literature
  - Philosophy
  - Psychology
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
  A novel, the only one of the year, and the only literature note here on fiction. Stevens has been butler of a great English house for more than thirty years. In the summer of 1956 his new employer, an American, lends him the car, and he drives west for six days to visit the woman who was housekeeper there before the war. He tells us it is a professional errand about staffing. The book is his account of the drive, and of the memories he keeps arriving at and steering away from.

  His subject, he believes, is **dignity**. He has a theory of it: a great butler never abandons the professional self he inhabits, whatever the provocation. He offers his proofs. He went on serving at an important dinner while his father lay dying upstairs. He carried out an instruction he knew to be unjust and did not object. He never told the housekeeper anything of what he felt, and she left to marry someone else.

  By the end, on a pier at dusk, he has seen what the theory cost. His employer, whom he trusted to be wise on his behalf, was badly wrong and died disgraced. Stevens gave his best years to that judgement and, as he puts it in his own roundabout way, cannot even claim the mistakes as his own.
Permanent_Links:
  - "[[💎 Dignity is not the same as never asking for anything]]"
Top_Highlights:
  - highlight: Dignity, for Stevens, means never stepping out of the role, in public or alone.
    notes: His definition. It sounds like professionalism and works as a way of never being present.
  - highlight: He counts the night of his father's death among his professional triumphs.
    notes: The most frightening passage. He is proud, and you can see past him.
  - highlight: He handed his judgement to his employer and called it loyalty.
    notes: The real subject. Trusting someone else to have chosen the important problem.
  - highlight: Everything he felt for the housekeeper is told through arguments about staff plans and a book he was reading.
    notes: He cannot say it even to the reader, twenty years later.
  - highlight: A stranger on the pier tells him that for many people the evening is the best part of the day.
    notes: The title. He receives it as consolation and resolves to get better at small talk for his employer.
Source:
  - "[[📕 The Remains of the Day]]"
syl-icon: 🎩
Dashboard_Prefix: LITERATURE NOTE
created: 2025-08-30
updated: 2025-11-16
demo: true
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> *No quotation, as it is in copyright and as with everything else here. Read 24 to 29 August, most of it on a jetty at Lake Bohinj with my feet in the water. This note has no chapter summaries. It is about one idea.*
>
> ## How the book works
>
> Stevens narrates, and Stevens is not to be trusted. He does not lie. He **manages**: each painful memory is approached, qualified, corrected, and filed under a professional heading. The reader's work is to hear what he is not saying. I do not know another book in which the form is so exactly the fault it describes. He is still in the role while telling us.
>
> ## What he calls dignity
>
> Three things, which he thinks are one:
>
> - **Self-command.** Not showing strain. Real, and admirable in a crisis.
> - **Service to something larger**, by serving a man he took to be at the centre of events.
> - **Wanting nothing for himself.** Never asking, never stating a preference, never putting a claim.
>
> The first is a virtue. The second was a bet on another person's judgement. The third is the damage. He treats his own wishes as an intrusion on the job, and by the end there is nobody left to have them.
>
> ## Why this ended up in a promotion file
>
> I read it three weeks into [[📂 Promotion case for Group Product Manager]], and four weeks after asking for the role out loud. I had spent five years doing good work and waiting for someone to notice. I called that modesty, or professionalism. Leona had another word for it at lunch in July, when she asked what I was waiting to be given.
>
> Stevens is the far end of that road. I am not a butler and Halden is not a great house. The comparison is unfair to nearly everyone. But the mechanism is the same: **if I never say what I want, I get to believe it was withheld and not that I failed to ask.** His silence protects him from refusal, and it costs him his life.
>
> So: [[💎 Dignity is not the same as never asking for anything]]. The longer, less tidy version is the reflection I wrote on the jetty, [[🕯️ Stevens and the promotion file]].
>
> ## My argument with the book
>
> 1. **It may be too hard on him.** A man of his class and time had few roles on offer. The novel knows this and still lets the last scene land as his own doing.
> 2. **Its lesson is not that restraint is bad.** I would not want to work with someone who had none. The lesson is narrower: restraint that never ends is absence.
> 3. **Asking is not sufficient either.** He never asked and lost. One can ask and also lose. The book cannot tell me whether that is better. I think so, and I am about to find out.
>
> ## Beside it
>
> [[📖 Emerson on self-trust]], read a week later, argues the other side at full volume. Between a man who trusts only himself and a man who never did, there is somewhere reasonable to stand.
>
> > [!note] Added 16 November
> > Not this cycle. I asked, and the answer was no. It is better. I know what was decided and why, and the mistakes in the case are mine.
>
> ## Questions it left me with
>
> - What am I currently filing under a professional heading so as not to look at it?
> - Whose judgement have I handed mine to? At work the honest answer, until May, was Dov's.
> - Is one novel a year a failure of nerve? This one did more than most of the non-fiction.
>
> ## Reading record
>
> - **Favourite:** yes, one of the few I would hand to someone else

```sylvics-view
EntityDashboardHero | {section: 1}
```

> [!syl-hidden]
> - In : *The Remains of the Day*, Kazuo Ishiguro, 1989
> - Ishiguro shows that : a life given wholly to a role and to another person's judgement can be lost without a single dramatic error
> - by showing that : a butler who defines dignity as never leaving his professional self serves through his father's death, obeys an order he knows to be wrong, lets the woman he loves leave, and understands only afterwards what he gave away
