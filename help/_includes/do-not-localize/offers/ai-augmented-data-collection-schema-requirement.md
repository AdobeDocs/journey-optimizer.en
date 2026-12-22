---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** For the legacy Decision Management capability, this page gives the schema requirements to implement in your JavaScript code so that experience events sent into Adobe Experience Platform provide feedback on event types other than decision events.

**Intents:**

* Track impressions with the experience event type `decisioning.propositionDisplay`, from the source Web.sdk/Alloy.js (`sendEvent command -> xdm : {eventType, interactionMixin}`) or batch ingestion.
* Track clicks with the experience event type `decisioning.propositionInteract`, from the source Web.sdk/Alloy.js (`sendEvent command -> xdm : {eventType, interactionMixin}`) or batch ingestion.
* Track custom events, for which there is no specific requirement on the experience event type that must be used to tag these events.
* Have custom events accounted for in frequency capping: you need to connect the experience event to Adobe Experience Platform endpoints by sending it to either one of the two Edge data collection endpoints `POST /ee/v2/interact` or `POST /ee/v2/collect`.

**Glossary:**

* **Decision events** *(product-specific)*: events that Decision Management generates automatically and puts in the auto-generated ODE DecisionEvents dataset. Decision events do not need to be sent in.
* **`xdm:id` (in a proposition of the sample payloads)** *(product-specific)*: the decision event id. In the impressions sample payload, it is taken from the experience event for "nextBestOffer".
* **`xdm:scope` (in a proposition of the sample payloads)** *(product-specific)*: the decision scope id. In the impressions sample payload, it is taken from the experience event for "nextBestOffer".

**Prerequisites and permissions:**

* To be able to get feedback on event types other than decision events, you must set the correct value for each event type in an experience event that is sent into Adobe Experience Platform.
* For each event type, make sure the schema used in the dataset has the Experience Event - Proposition Interactions field group associated with it.
* For custom events, the schema used in the dataset must also have the Experience Event - Proposition Interactions field group associated with it.

**Terminology:**

* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Platform
* Canonical name: Decision Management
* Do not confuse: "Decision Management" (the legacy capability this page covers) ≠ "Decisioning" (the new capability, which has its own Configure events capture page).

**FAQ:**

* **Do decision events need to be sent in?** No. Decision Management generates these events automatically and puts them in the ODE DecisionEvents dataset that is auto-generated.
* **Which experience event type is used to track impressions?** `decisioning.propositionDisplay`, from Web.sdk/Alloy.js or batch ingestion.
* **Which experience event type is used to track clicks?** `decisioning.propositionInteract`, from Web.sdk/Alloy.js or batch ingestion.
* **Which experience event type must be used for custom events?** There is no specific requirement on the experience event type used to tag custom events, but the schema used in the dataset must also have the Experience Event - Proposition Interactions field group associated with it.
* **How are custom events accounted for in frequency capping?** You need to send the experience event to either `POST /ee/v2/interact` or `POST /ee/v2/collect`. With the Adobe Experience Platform Web SDK or Mobile SDK, the connection is made automatically.

**Examples:**

* Impressions sample payload: `"xdm:eventType": "decisioning.propositionDisplay"`, with a `https://ns.adobe.com/experience/decisioning/propositions` list whose entry holds `xdm:items` (for example `"xdm:id": "personalized-offer:f67bab756ed6ee4"`), an `xdm:id` and an `xdm:scope` (for example `"scope:12cfc3fa94281acb"`).
* Clicks sample payload: the same structure, with `"xdm:eventType": "decisioning.propositionInteract"`.

**Related pages:**

* If you are using the new Decisioning capability: [Configure events capture](/help/using/experience-decisioning/data-collection/schema-requirement.md)
* If you are not sure which capability you are using: [Learn about Decisioning](/help/using/experience-decisioning/gs-experience-decisioning.md)
* For the schema used in the dataset and the Experience Event - Proposition Interactions field group: [Create a dataset to collect events](/help/using/offers/data-collection/create-dataset.md)
* For custom events accounted for in capping: [frequency capping](/help/using/offers/offer-library/add-constraints.md)

**Personas:**

* **developer:** Can track impressions with the experience event type `decisioning.propositionDisplay`, from Web.sdk/Alloy.js or batch ingestion. Can track clicks with the experience event type `decisioning.propositionInteract`, from Web.sdk/Alloy.js or batch ingestion. Can send custom events to `POST /ee/v2/interact` or `POST /ee/v2/collect` to have them accounted for in frequency capping. The page states that decision events do not need to be sent in, as Decision Management puts them in the auto-generated ODE DecisionEvents dataset. Where: "Intents".

**Onboarding:**

* **Level:** Experienced
* **First minimal step:** Make sure the schema used in the dataset has the Experience Event - Proposition Interactions field group associated with it.

+++

<!-- ai-section-version: 1 | source-hash: 13601945 -->
