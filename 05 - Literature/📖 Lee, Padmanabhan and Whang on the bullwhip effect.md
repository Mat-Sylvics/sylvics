---
AreaType:
  - Business & Career
ContentType: Literature
tags:
  - Business
  - Logic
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
  This is the paper that gave the [[🧩 Bullwhip effect]] its name and, more usefully, its **four causes**. The observation is old: orders to a supplier vary more than sales to the customer, and the gap widens at each step upstream. The contribution is to show that this happens when everyone is **rational**. Earlier accounts leaned on managers misjudging the pipeline. These three write a model for each cause in which the people are optimising correctly and the distortion appears anyway.

  The four:

  1. **Demand signal processing.** A retailer sees a rise, updates the forecast, and orders for the rise plus the stock the new forecast implies. Longer lead times make it worse.
  2. **The rationing game.** When supply is short and allocated in proportion to orders, everyone orders more than they need, then cancels.
  3. **Order batching.** Orders arrive monthly or by the lorryload, so the supplier sees lumps.
  4. **Price variation.** Promotions make buyers stock up, then go quiet.

  Each cause has its own remedy, and none of the remedies is *forecast harder*.
Permanent_Links:
  - "[[💎 Demand swings grow as they travel away from the customer]]"
Top_Highlights:
  - highlight: Variance of orders exceeds variance of sales, and grows upstream, even when every party behaves optimally.
    notes: Takes away the comfort of blaming someone's judgement.
  - highlight: "A forecast update is passed on as an order, so the supplier receives the forecast error twice: once as demand, once as safety stock."
    notes: The clearest sentence-sized version of cause one.
  - highlight: Under allocation by order size, an order stops being information about need.
    notes: Gaming a rule is a rational response to the rule.
  - highlight: Batching is driven by the fixed cost of ordering and of a full lorry.
    notes: This one is ours. Freight pricing manufactures the lumps.
  - highlight: Share sell-through data, shorten lead times, allocate on past sales, smooth prices.
    notes: One counter per cause. A list I can check a customer against.
Source:
  - "[[🔬 Information Distortion in a Supply Chain - The Bullwhip Effect]]"
syl-icon: 🪢
Dashboard_Prefix: LITERATURE NOTE
created: 2025-11-02
updated: 2025-11-08
demo: true
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> *Paraphrase, not quotation. Management Science, 1997. The mathematics is in the appendices and I followed about half of it.*
>
> ## Timeline, honestly
>
> [[Yusuf Demir]]'s e-mail in September gave me the four causes in his own words, and that is what [[📝 Issue 48 - Notes from a freight conference]] was built on in a hotel room in Hamburg. I read the paper itself on 1 and 2 November, three weeks after publishing. It held up. I had the causes right and the argument thinner than it deserved.
>
> ## What is new compared with Forrester
>
> - [[📖 Forrester on amplification in supply chains]] shows *that* it happens and blames structure and delay in general.
> - This paper **splits the structure into four mechanisms** you can test for separately.
> - It moves the explanation from *people misperceive* to *people respond correctly to what they can see*. That is a stronger claim and a kinder one.
>
> ## Reading it as a freight person
>
> | Cause | Where I see it |
> |---|---|
> | Signal processing | A forwarder books capacity on last month's volumes plus a margin |
> | Rationing | Peak weeks, when space is allocated and everyone asks for double |
> | Batching | Weekly sailings, full-container pricing |
> | Price variation | Rate changes announced a month ahead |
>
> ## Where I am not convinced
>
> The models assume a single product and a tidy chain. And the remedy *share the data* is offered as if the only obstacle were technical. A retailer's sales figures are leverage. In every negotiation I have watched, the party with the downstream numbers kept them. The paper knows what would fix the problem and has little to say about **why the fix is against somebody's interest**.
>
> Fed [[💎 Demand swings grow as they travel away from the customer]], which stays at *developing* until I can show it in our own booking data.
>
> ## Questions it left me with
>
> - Can I see cause three in a customer's bookings? A weekly lump with flat sell-through behind it would be the test. One for the autumn module's regression tools.
> - If carrier scorecards rank by volume handled, do we invite a rationing game of our own?
> - Which of the four does an exceptions product make *worse*? Alerts on a shortage could start the over-ordering early.

```sylvics-view
EntityDashboardHero | {section: 1}
```

> [!syl-hidden]
> - In : *Information Distortion in a Supply Chain: The Bullwhip Effect*, Management Science, 1997
> - Lee, Padmanabhan and Whang argue that : order swings amplify upstream for four separate reasons, each a rational response to the situation
> - by stating that : forecast updating, shortage gaming, batching and price changes each distort the order signal, and that each needs its own remedy in how information, allocation and prices are set
