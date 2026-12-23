---
meta-bind-button:
  new-jot:
    label: ✏️ New Jot
    style: primary
    actions:
      - type: templaterCreateNote
        templateFile: "99 - Meta/2. Templates/1. 🚀 Planning/4. 🌌 Latent/Template - Jot.md"
        folderPath: "01 - Inbox"
        fileName: "✏️ New Jot"
  new-literature:
    label: 📖 New Literature Note
    style: primary
    actions:
      - type: templaterCreateNote
        templateFile: "99 - Meta/2. Templates/4. 🧠 Knowledge/Template - Literature.md"
        folderPath: "05 - Literature"
        fileName: "📖 New Literature Note"
  new-permanent:
    label: 💎 New Permanent Note
    style: primary
    actions:
      - type: templaterCreateNote
        templateFile: "99 - Meta/2. Templates/4. 🧠 Knowledge/Template - Permanent.md"
        folderPath: "06 - Permanent"
        fileName: "💎 New Permanent Note"
  sync-jots:
    label: 🔄 Sync All Jots
    style: default
    actions:
      - type: command
        command: fleeting-notes-obsidian:sync-fleeting-notes
  tab-fleeting:
    label: ✏️ Fleeting
    style: primary
    actions:
      - type: updateMetadata
        bindTarget: Active_Knowledge_Tab
        evaluate: false
        value: Jots
  tab-resources:
    label: 📥 Resources
    style: primary
    actions:
      - type: updateMetadata
        bindTarget: Active_Knowledge_Tab
        evaluate: false
        value: Resources
  tab-literature:
    label: 📖 Literature
    style: primary
    actions:
      - type: updateMetadata
        bindTarget: Active_Knowledge_Tab
        evaluate: false
        value: Literature
  tab-permanent:
    label: 💎 Permanent
    style: primary
    actions:
      - type: updateMetadata
        bindTarget: Active_Knowledge_Tab
        evaluate: false
        value: Permanent
  tab-mocs:
    label: 🔗 MOCs
    style: primary
    actions:
      - type: updateMetadata
        bindTarget: Active_Knowledge_Tab
        evaluate: false
        value: MOCs
---

# Meta Bind Central Buttons Repository
This file contains the frontmatter definitions for all inline Meta Bind buttons used throughout the vault.
