---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to create a fallback offer, the offer sent to customers who are not eligible for other offers, in the legacy Decision Management capability.

**Intents:**

* Create a fallback offer by selecting Create offer, then Fallback offer.
* Specify the fallback offer's name and associate one or several existing collection qualifiers to it.
* Assign custom or core data usage labels to the offer by selecting Manage access.
* Create one or several representations for the fallback offer by dragging and dropping placements from the left pane, like when creating a personalized offer.
* Approve the fallback offer with Finish, then Save and approve, or save the fallback offer as a draft to edit and approve it later on.
* Select a fallback offer in the list to display its properties and edit it.

**Glossary:**

* **Fallback offer** *(product-specific)*: The offer sent to customers if they are not eligible for other offers. Fallback offers are presented to customers as last resorts with no condition.
* **Collection qualifier** *(product-specific)*: An existing item you can associate to a fallback offer, allowing you to search and organize the Offer Library more easily.

**Guardrails:**

* Unlike personalized offers, fallback offers have no eligibility rules and constraint parameters.
* Fallback offers should contain all representations used within a decision.

**Terminology:**

* Canonical name: Collection qualifier — variants: tags (previous name)
* Canonical name: Object Level Access Control — Acronym: OLAC — variants: Object level access control
* Do not confuse: "Decision Management" (the legacy capability this page covers) ≠ "Decisioning" (the new capability, which uses decision policies).
* Do not confuse: "Live" ≠ "Draft": the fallback offer displays in the list with the Live status if you approved it, and with the Draft status if you did not.

**FAQ:**

* **When is a fallback offer sent?** The fallback offer is sent to customers if they are not eligible for other offers.
* **Where is the list of fallback offers?** The list of fallback offers is accessible in the Offers menu.
* **Why do fallback offers have no eligibility rules and constraint parameters?** Because they are presented to customers as last resorts with no condition.
* **Which representations should a fallback offer contain?** Fallback offers should contain all representations used within a decision.
* **Can I save a fallback offer without approving it?** Yes. You can save the fallback offer as a draft, in order to edit and approve it later on. It then displays in the list with the Draft status.

**Examples:**

* Fallback offer representations: if you have 5 offers in a decision and each of them has a different representation, 5 representations should be included in the fallback offer.

**Related pages:**

* If you are using the new Decisioning capability: [Create decision policies](/help/using/experience-decisioning/create-decision-policy.md)
* If you are not sure which capability you are using: [Learn about Decisioning](/help/using/experience-decisioning/gs-experience-decisioning.md)
* To assign custom or core data usage labels with Manage access: [Learn more about Object Level Access Control (OLAC)](/help/using/administration/object-based-access.md)
* To create representations by dragging and dropping placements, like when creating a personalized offer: [Create personalized offers](/help/using/offers/offer-library/creating-personalized-offers.md)
* For the decision whose representations the fallback offer should contain: [decision](/help/using/offers/offer-activities/create-offer-activities.md)

**Personas:**

* **marketer:** Can create a fallback offer by selecting Create offer, then Fallback offer, and specify its name and one or several existing collection qualifiers. Can create one or several representations by dragging and dropping placements from the left pane. Can select Finish, then Save and approve, or save the fallback offer as a draft to edit and approve it later on. The page states that fallback offers should contain all representations used within a decision. Where: "Create fallback offers".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Select Create offer, then select Fallback offer.
* **Success check:** The fallback offer displays in the list with the Live or Draft status, depending on whether you approved it or not.

+++

<!-- ai-section-version: 1 | source-hash: 1edae158 -->
