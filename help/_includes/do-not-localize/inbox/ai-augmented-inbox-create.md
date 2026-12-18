---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to create a message inbox through a campaign that uses the Inbox action, targets an audience, and is scheduled or triggered to deliver persistent messages users can revisit.

**Intents:**

* Create a campaign that uses the Inbox action
* Choose a Scheduled - Marketing or API-triggered campaign type
* Select or create an Inbox configuration for the campaign
* Design the message using the content designer
* Select an audience and the identity namespace to identify individuals
* Schedule and activate the campaign to send messages to the inbox

**Glossary:**

* **Inbox action**: The campaign action, selected in the Action tab, that delivers messages to the inbox *(product-specific)*
* **Scheduled - Marketing campaign**: A campaign executed immediately or on a specified date, aimed at sending marketing messages, configured and executed from the user interface *(product-specific)*
* **API-triggered - Marketing/Transactional campaign**: A campaign executed using an API call, aimed at sending either marketing or transactional messages; transactional messages are messages sent out following an action performed by an individual (for example password reset or cart purchase) *(product-specific)*
* **Identity namespace**: The namespace chosen to identify the individuals from the selected audience *(product-specific)*

**Guardrails:**

* Prior to creating an inbox, you must complete the steps in Inbox configuration; the channel configuration identifies the target application or website, the page or rule, and the placement where the inbox is rendered.
* You must select or create an Inbox configuration for the campaign.
* The campaign must be reviewed and activated to send messages to the inbox.

**Terminology:**

* Canonical name: Inbox action — Acronym: n/a — related terms: message inbox, Inbox configuration
* Do not confuse: "Scheduled - Marketing" (executed immediately or on a specified date from the UI, marketing messages) ≠ "API-triggered - Marketing/Transactional" (executed using an API call, marketing or transactional messages)
* Do not confuse: "Audience" (the selected Adobe Experience Platform audience) ≠ "Identity namespace" (the namespace used to identify individuals from the audience)

**FAQ:**

* **Q: What must I do before creating an inbox?** — Complete the steps in Inbox configuration, which identifies the target application or website, the page or rule, and the placement where the inbox is rendered.
* **Q: Which campaign types can I use?** — Scheduled - Marketing (executed immediately or on a specified date from the UI) or API-triggered - Marketing/Transactional (executed using an API call).
* **Q: How do I design the message?** — Access the Content tab and design your message using the content designer.
* **Q: How are individuals identified?** — In the Identity namespace field, choose the namespace used to identify the individuals from the selected audience.
* **Q: What can I do after creating this Inbox?** — You can select the Inbox configuration of this inbox when creating your Content card campaign. The Inbox configuration defines the inbox surface for the Content card.

**Personas:**

* **marketer:** Can create a campaign that uses the Inbox action to deliver messages to an inbox. Can select or create an Inbox configuration, design the message in the content designer, and select an audience and an identity namespace. The page states that the campaign must be reviewed and activated to send messages to the inbox. Where: "Create an Inbox".

**Onboarding:**

* **Level:** Beginner
* **First minimal step:** Create a campaign.
* **Success check:** You can now select the Inbox configuration of this inbox when creating your Content card campaign.
* **Previous:** Complete the Inbox configuration before creating an inbox: [Inbox configuration](/help/using/inbox/inbox-configuration.md); Create a campaign before adding the Inbox action: [Create an Action campaign](/help/using/campaigns/create-campaign.md)
* **Next:** Design the message using the content designer: [Design Inbox](/help/using/inbox/inbox-design.md); Select the Inbox configuration of this inbox when creating a Content card campaign: [Create content cards](/help/using/content-card/create-content-card.md)

+++

<!-- ai-section-version: 1 | source-hash: 03fa0a5d -->
