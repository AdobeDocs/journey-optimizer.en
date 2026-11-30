---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to validate personalized inbound experiences of an **Action campaign** with simulated users before the campaign is live, by generating a shareable link and a QR code per simulated user from the **[!UICONTROL Simulate actions]** tab.

**Intents:**

* Enter simulation mode from the **[!UICONTROL Review to activate]** interface of an Action campaign
* Select simulated users with **[!UICONTROL Browse inventory]**, **[!UICONTROL Create from form]**, or **[!UICONTROL Create from JSON]**
* Generate a shareable URL and a QR code for each simulated user with **[!UICONTROL Generate link]**
* Preview the inbound experience by opening the generated link in a browser or scanning the QR code with a device camera, and copy the generated link to share it or paste it into another browser or device
* Continue troubleshooting in the Assurance user interface with **[!UICONTROL Open assurance session]** or **[!UICONTROL New assurance session]**
* Leave simulation mode with **[!UICONTROL Stop simulation]**

**Glossary:**

* **Inbound experience simulation**: Lets you validate personalized inbound experiences for an Action campaign with simulated users before the campaign is live, to verify targeting, decisioning, and rendered content, and to troubleshoot behavior across web and mobile preview paths. *(product-specific)*
* **[!UICONTROL Simulation]**: The campaign status that applies when simulation mode starts. *(product-specific)*
* **[!UICONTROL Simulate actions]**: The tab in the **[!UICONTROL Review to activate]** interface where you run the simulation. *(product-specific)*
* **Simulated users**: The users you select or create to run the simulation; each simulated user gets a generated link and, where available, a QR code. *(product-specific)*
* **[!UICONTROL Browse inventory]**: Select previously created simulated users. *(product-specific)*
* **[!UICONTROL Create from form]**: Create a simulated user field by field. *(product-specific)*
* **[!UICONTROL Create from JSON]**: Import a JSON file simulated user profile payload. *(product-specific)*
* **[!UICONTROL Generate link]**: Generates a shareable URL to preview the rendered inbound experience for the selected user and a QR code for mobile preview scenarios. *(product-specific)*
* **[!UICONTROL Stop simulation]**: A button in the campaign action bar that leaves simulation mode. *(product-specific)*

**Guardrails:**

* Inbound experience simulation applies to an **Action campaign**.
* When simulation mode starts, the campaign enters the **[!UICONTROL Simulation]** status, and campaign content and configuration are locked for editing (similar to a published state).
* Simulated experiences are not exposed to your production audience.
* You can navigate away and return later while simulation remains active.
* You can leave simulation mode at any time with **[!UICONTROL Stop simulation]**, for example if you need to go back and edit the campaign.
* The QR code is opened from its button "if available for the channel".
* The capability is in Private Beta; to request access, contact your Adobe representative.

**Terminology:**

* Canonical name: Inbound experience simulation — variants: simulate inbound experiences, simulation mode
* Do not confuse: "[!UICONTROL Simulate actions]" (tab used to run the simulation) ≠ "[!UICONTROL Simulation]" (campaign status when simulation mode starts)
* Do not confuse: "[!UICONTROL Open assurance session]" ≠ "[!UICONTROL New assurance session]" (two separate options under the more actions button)
* Do not confuse: "[!UICONTROL Browse inventory]" (select previously created simulated users) ≠ "[!UICONTROL Create from form]" (create a simulated user field by field) ≠ "[!UICONTROL Create from JSON]" (import a JSON file simulated user profile payload)

**FAQ:**

* **Q: Which campaigns can use inbound experience simulation?** — Action campaigns.
* **Q: How do I enter simulation mode?** — In your Action campaign, access the **[!UICONTROL Review to activate]** interface, then select the **[!UICONTROL Simulate actions]** tab.
* **Q: What happens to the campaign when simulation starts?** — The campaign enters the **[!UICONTROL Simulation]** status, and its content and configuration are locked for editing (similar to a published state).
* **Q: Are simulated experiences shown to my production audience?** — No. Simulated experiences are not exposed to your production audience.
* **Q: How do I preview the experience on a mobile device?** — Click **[!UICONTROL Generate link]**, open the QR code (if available for the channel), select **[!UICONTROL iOS]** or **[!UICONTROL Android]**, scan the code with your device camera, and enter the displayed code when prompted.
* **Q: How do I edit the campaign again?** — Click **[!UICONTROL Stop simulation]** in the campaign action bar.

**Personas:**

* **marketer:** Can validate inbound experiences of an Action campaign with simulated users before the campaign is live. In the Review to activate interface, select the Simulate actions tab. Select simulated users with Browse inventory, Create from form, or Create from JSON. Select Generate link to get a shareable URL and a QR code for each simulated user. Open or copy the generated link, or open the QR code and select iOS or Android. From the more actions button, select Open assurance session or New assurance session. Select Stop simulation in the campaign action bar to leave simulation mode. The page states that when simulation mode starts, the campaign enters the Simulation status and its content and configuration are locked for editing. Where: "Enter and run simulation mode".

**Onboarding:**

* **Level:** Beginner
* **First minimal step:** In your Action campaign, access the Review to activate interface, then select the Simulate actions tab.
* **Success check:** Selected or created simulated users appear in the center pane, and after you select Generate link each one gets a shareable URL and a QR code to preview the inbound experience.

+++

<!-- ai-section-version: 1 | source-hash: b73c812c -->
