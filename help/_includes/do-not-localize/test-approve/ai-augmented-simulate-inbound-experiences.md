---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** The page explains how to validate personalized inbound experiences for an Action campaign with simulated users before the campaign is live, how to preview them with a generated link and a QR code (if available for the channel), and how to continue troubleshooting in Assurance.

**Intents:**

* Enter simulation mode from the Simulate actions tab of the Review to activate interface of an Action campaign.
* Select or create simulated users with Browse inventory, Create from form or Create from JSON, then view details, update the user information or remove a user from the simulation list in the center pane.
* Select Generate link to get, for each simulated user, a shareable URL to preview the rendered inbound experience and a QR code for mobile preview scenarios.
* Open or copy the generated link, or open the QR code (if available for the channel), select iOS or Android, scan the code with your device camera and enter the displayed code when prompted.
* Open the additional options to select Open assurance session or New assurance session and continue troubleshooting in the Assurance user interface.
* Leave simulation mode at any time by selecting Stop simulation in the campaign action bar, for example to go back and edit the campaign.

**Glossary:**

* **Inbound experience simulation** *(product-specific)*: Lets you validate personalized inbound experiences for an Action campaign with simulated users before the campaign is live, to verify targeting, decisioning, rendered content, and troubleshoot behavior across web and mobile preview paths. Simulated experiences are not exposed to your production audience.
* **Simulated users** *(product-specific)*: Temporary profile-like entities you define for the simulation.
* **Simulation** *(product-specific)*: The status the campaign enters when simulation mode starts. You can navigate away and return later while simulation remains active.
* **Simulate actions** *(product-specific)*: The tab of the Review to activate interface of an Action campaign where you enter simulation mode.
* **Browse inventory**: Select previously created simulated users.
* **Create from form**: Create a simulated user field by field.
* **Create from JSON**: Import a JSON file simulated user profile payload.
* **Generate link** *(product-specific)*: Generates the simulated output for each user: a shareable URL to preview the rendered inbound experience for the selected user, and a QR code for mobile preview scenarios.
* **Assurance**: An Adobe Experience Platform tool to inspect and validate how you collect data or serve experiences in your mobile app.

**Guardrails:**

* While simulation mode is active, campaign content and configuration are locked for editing (similar to a published state).

**Prerequisites and permissions:**

* Inbound experience simulation is currently in Private Beta. To request access, contact your Adobe representative.

**Terminology:**

* Canonical name: Inbound experience simulation. Variants: simulation mode, simulate inbound experiences.
* Canonical name: Adobe Experience Platform. Acronym: AEP. Variant: Platform.
* Do not confuse: "simulation mode" (what you enter and leave) ≠ "Simulation" (the status the campaign enters when simulation mode starts).

**FAQ:**

* **Can I edit the campaign during the simulation?** No. Campaign content and configuration are locked for editing. You can leave simulation mode at any time by selecting Stop simulation in the campaign action bar, for example to go back and edit the campaign.
* **Can I leave the campaign while the simulation runs?** Yes. You can navigate away and return later while simulation remains active.
* **Are simulated experiences shown to my production audience?** No. Simulated experiences are not exposed to your production audience.
* **How do I add simulated users to the simulation?** Use Browse inventory, Create from form or Create from JSON.
* **How do I preview the experience on a mobile device?** Open the QR code (if available for the channel), select iOS or Android, scan the code with your device camera, and enter the displayed code when prompted.
* **How do I continue troubleshooting?** Open the additional options to select Open assurance session or New assurance session and continue troubleshooting in the Assurance user interface.

**Related pages:**

* For the full campaign review flow, including content preview and simulation context: [Review and activate an Action campaign](/help/using/campaigns/review-activate-campaign.md)
* For more details on creating and managing simulated users: [Create and manage simulated users](/help/using/building-journeys/simulate-journey.md)

**Personas:**

* **marketer:** Can enter simulation mode from the Simulate actions tab of the Review to activate interface of an Action campaign. Can add simulated users with Browse inventory, Create from form or Create from JSON, then view details, update or remove each user. Can select Generate link to get a shareable URL and a QR code for each simulated user. Can open the generated link in a browser, or copy it to share it or paste it into another browser or device. Can open the QR code (if available for the channel), select iOS or Android, scan the code and enter the displayed code when prompted. Can open additional options to select Open assurance session or New assurance session and continue troubleshooting in the Assurance user interface. Can select Stop simulation in the campaign action bar to leave simulation mode at any time. The page states that campaign content and configuration are locked for editing while simulation remains active. Where: "Enter and run simulation mode".

**Onboarding:**

* **Level:** Beginner
* **First minimal step:** In your Action campaign, access the Review to activate interface, then select the Simulate actions tab.
* **Success check:** The campaign enters the Simulation status when simulation mode starts.

+++

<!-- ai-section-version: 1 | source-hash: 8e7ed85b -->
