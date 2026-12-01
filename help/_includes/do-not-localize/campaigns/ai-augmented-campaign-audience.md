---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to define the audience of an Action campaign in the **Audience** tab by selecting an audience and an identity type.

**Intents:**

* Select the audience of a Marketing campaign with the **Select audience** button, which displays the list of available Adobe Experience Platform audiences
* Choose the identity type used to identify the individuals of the audience
* Know that only one identity type is allowed per campaign
* Know that audiences and attributes from audience composition are unavailable with Healthcare Shield or Privacy and Security Shield

**Glossary:**

* **Identity type**: The type of key used to identify the individuals from the selected audience. It can be an existing identity type or a new one created using the Adobe Experience Platform Identity Service. *(product-specific)*
* **Identity namespaces**: Standard Identity namespaces are listed in the Adobe Experience Platform documentation. *(product-specific)*

**Guardrails:**

* Only one identity type is allowed per campaign.
* Individuals belonging to a segment that does not have the selected identity type among their different identities cannot be targeted by the campaign.
* The use of audiences and attributes from audience composition is currently unavailable for use with Healthcare Shield or Privacy and Security Shield.

**Terminology:**

* Canonical name: Action campaign audience — variants: campaign audience

**FAQ:**

* **Q: How many identity types can a campaign use?** — Only one identity type is allowed per campaign.
* **Q: Why can an individual of my audience not be targeted?** — Individuals belonging to a segment that does not have the selected identity type among their different identities cannot be targeted by the campaign.
* **Q: Can I create a new identity type?** — Yes, in the **Identity type** field you can either use an existing identity type or create a new one using the Adobe Experience Platform Identity Service.
* **Q: Can I use audiences from audience composition with Healthcare Shield or Privacy and Security Shield?** — No, audiences and attributes from audience composition are currently unavailable for use with them.

**Related pages:**

* Audiences: [Learn more about audiences](/help/using/audience/about-audiences.md)
* Audience composition: [audience composition](/help/using/audience/get-started-audience-orchestration.md)
* Next step, schedule: [Schedule the Action campaign](/help/using/campaigns/campaign-schedule.md)

**Personas:**

* **marketer:** Can select the audience of a Marketing campaign using the Select audience button, which lists available Adobe Experience Platform audiences. Can choose the identity type in the Identity type field, using an existing type or creating one with the Identity Service. The page states that only one identity type is allowed per campaign. Where: "Define the Action campaign audience".

**Onboarding:**

* **Level:** Beginner
* **First minimal step:** Select Select audience to display the list of available Adobe Experience Platform audiences.
* **Success check:** The audience of the Action campaign is ready, so you can schedule the campaign.
* **Previous:** Learning about Adobe Experience Platform audiences before selecting one for the campaign: [About Adobe Experience Platform audiences](/help/using/audience/about-audiences.md); Using audiences and attributes from audience composition: [Get started with audience composition](/help/using/audience/get-started-audience-orchestration.md)
* **Next:** Scheduling the Action campaign once the audience is ready: [Schedule the Action campaign](/help/using/campaigns/campaign-schedule.md)

+++

<!-- ai-section-version: 1 | source-hash: 4a6653b0 -->
