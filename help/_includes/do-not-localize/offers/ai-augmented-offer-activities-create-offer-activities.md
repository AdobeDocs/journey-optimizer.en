---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to create, review, save and manage decisions in the legacy Decision Management capability: define decision scopes with placements and evaluation criteria, add a fallback offer, and change the decision status from the decision list.

**Intents:**

* Create a decision from the Offers menu > Decisions tab, with a name and an optional start and end date and time.
* Define one or several decision scopes, each with a placement and one or more evaluation criteria (offer collection, eligibility constraint and ranking method).
* Set the order in which evaluation criteria are evaluated, or combine several evaluation criteria so they are evaluated at the same time.
* Select the fallback offer for the placements defined in the decision.
* Review the decision, then save and activate it or save it as draft.
* Edit, deactivate, activate, complete, duplicate, archive or delete a decision from the decision list, and view its changes in the Change log tab.

**Glossary:**

* **Decision** *(product-specific)*: A container for offers that leverages the Offer Decision Engine to pick the best offer to deliver, depending on the target of the delivery.
* **Decision scope** *(product-specific)*: The part of a decision to which a selected placement and its evaluation criteria are added. The New scope button adds another placement to the decision.
* **Evaluation criteria** *(product-specific)*: An offer collection associated with an eligibility constraint and a ranking method, used to determine the offers to be shown in the placement.
* **Eligibility** *(product-specific)*: The field that restricts the selection of offers for a placement, by using a decision rule or one or several Adobe Experience Platform audiences. Audiences can be combined with the And / Or logical operators.
* **Offer priority** *(product-specific)*: The default ranking method. When multiple offers are eligible for the placement, it uses the value defined in the offers, and the offer with the highest priority score is delivered to the user. Formula and AI model use a specific calculated score instead.
* **Evaluation criteria group** *(product-specific)*: Evaluation criteria combined by dragging and dropping a collection on top of another. Criteria in the same group have the same rank and priority and are evaluated at the same time: their eligible offers are stack ranked together based on the value determined by the respective ranking methods.
* **Fallback offer** *(product-specific)*: The offer presented as a last resort to the customers that do not match the offers eligibility rules and constraints. It is selected from the list of available fallback offers for the placements defined in the decision.
* **Allow Duplicates across placements** *(product-specific)*: A parameter set at the placement level. When duplication is allowed across all placements, the same offer can be proposed multiple times across different placements.
* **Complete** *(product-specific)*: A decision status meaning the decision cannot be called anymore. The Complete action is only available for activated decisions. A completed decision is still available from the list, its status cannot be set back to Draft or Approved, and you can only duplicate, delete or archive it.
* **Archived** *(product-specific)*: A decision status set with the Archive action. An archived decision is still available from the list, its status cannot be set back to Draft or Approved, and you can only duplicate or delete it.

**Guardrails:**

* At least one evaluation criteria is required.
* If AI model is used in an evaluation criteria group, all the evaluation criteria in that group must use the AI ranking method and the same specific AI model.
* Only one evaluation criteria group can use AI model. Any other groups within a decision scope must use other ranking methods (priority or formula).
* Profile estimates are unavailable when rule parameters include data not in the profile, such as context data.
* If duplication is set to false for any placement in a decisioning request, all placements in the request inherit the false setting.
* Fallback offers should contain all representations used within a decision.
* If changes are made to an offer decision that is used in a journey's message, you need to unpublish the journey and republish it so that the changes are incorporated into the journey's message.
* Deleting a decision cannot be undone: the decision and its content are not accessible anymore. A decision that is used in another object cannot be deleted.

**Prerequisites and permissions:**

* Before creating a decision, make sure that placements, collections, personalized offers and fallback offers have been created in the Offer Library.

**Terminology:**

* Canonical name: Decision — variants: offer decision, offer activity
* Canonical name: Object level access control — Acronym: OLAC — variants: Object Level Access Control
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Experience Platform
* Do not confuse: "Decision Management" (the legacy capability whose decisions this page covers) ≠ "Decisioning" (the new capability, which uses decision policies).

**FAQ:**

* **Where do I find the list of decisions?** In the Offers menu > Decisions tab. Filters help you retrieve decisions according to their status or start and end dates.
* **In which order are several evaluation criteria evaluated?** In a specific order: the first collection that was added to the sequence is evaluated first, and so on. You can drag and drop the collections to change the default sequence.
* **What happens when the first evaluation criteria does not have enough eligible offers?** When the evaluation criteria are not combined, the decision engine moves on to the next evaluation criteria in sequence to find as many offers as are still needed, and ultimately returns a fallback if needed.
* **How are offers selected when a decision has several decision scopes and duplication is not allowed?** The eligible offers are selected sequentially in the order of the decision scopes in the request.
* **How do I assign data usage labels to a decision?** Select Manage access to assign custom or core data usage labels to the decision.
* **Which status does a decision get when I save it?** It displays in the list with the Live or Draft status, depending on whether you activated it (Save and activate) or saved it as draft. A duplicated decision has the Draft status by default.
* **How do I set a live decision back to Draft?** Select the live decision and select Deactivate. To set the status to Live again, select the Activate button.
* **What happens when I change the status of several decisions with different statuses?** Only the relevant statuses are changed.

**Examples:**

* Profile estimates: an eligibility rule that requires the current weather to be ≥80 degrees includes context data, so profile estimates are unavailable.
* One decision scope, two collections in evaluation criteria A (two eligible offers) and B (three eligible offers), two offers requested: evaluated at the same time, the five offers are stack ranked together and the top two are returned.
* Multiple criteria in one scope: Criteria 1 and Criteria 2 (Group 1, Priority 1) are evaluated together before Criteria 3 (Group 2, Priority 0). Offer 3 scores 30 from Criteria 1 and 45 from Criteria 2, and the highest (45) is taken into account. When Criteria 3 is evaluated, Offer 5 is not evaluated again since it already exists in the result.
* Two decision scopes with the same four eligible offers, two offers requested per scope, duplication off: Scope 1 returns Offer 1 and Offer 2, and Scope 2 returns Offer 3 and Offer 4. If Offer 1 and Offer 3 reached their frequency cap limit, Scope 1 returns Offer 2 and Offer 4 and the fallback offer is returned for Scope 2.
* Same two decision scopes, duplication on: Scope 1 and Scope 2 both return Offer 1 and Offer 2.
* Fallback offer: if a decision has 5 offers and each of them has a different representation, 5 representations should be included in the fallback offer.

**Related pages:**

* For decisions in the new Decisioning capability: [Create decision policies](/help/using/experience-decisioning/create-decision-policy.md)
* To find out which capability you are using: [Learn about Decisioning](/help/using/experience-decisioning/gs-experience-decisioning.md)
* To create the placements needed before creating a decision, and for the duplication parameter: [Placements](/help/using/offers/offer-library/creating-placements.md)
* To create the collections needed before creating a decision: [Collections](/help/using/offers/offer-library/creating-collections.md)
* To create the personalized offers needed before creating a decision: [Personalized offers](/help/using/offers/offer-library/creating-personalized-offers.md)
* To create the fallback offers needed before creating a decision: [Fallback offers](/help/using/offers/offer-library/creating-fallback-offers.md)
* For data usage labels on the decision: [Learn more about Object Level Access Control (OLAC)](/help/using/administration/object-based-access.md)
* For decision rules versus audiences as eligibility constraints, and for frequency capping: [Add constraints to an offer](/help/using/offers/offer-library/add-constraints.md)
* To work with audiences: [Get started with audiences](/help/using/audience/about-audiences.md)
* To create a decision rule: [Create decision rules](/help/using/offers/offer-library/creating-decision-rules.md)
* For ranking methods (Offer priority, Formula, AI model): [Configure offers selection in decisions](/help/using/offers/offer-activities/configure-offer-selection.md)
* For AI model ranking: [AI model](/help/using/offers/ranking/ai-models.md)
* To monitor the changes made to a decision: [monitor all the changes](/help/using/offers/get-started/user-interface.md)

**Personas:**

* **marketer:** Can create a decision from the Offers menu > Decisions tab, define decision scopes with a placement and evaluation criteria, and select a fallback offer. Can save and activate the decision, or save it as draft to edit and activate it later on. The page states that at least one evaluation criterion is required. Where: "Create decisions".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Access the decision list, then select Create decision.
* **Success check:** The decision displays in the list with the Live or Draft status, depending on whether you activated it or not.
* **Previous:** Before creating a decision, make sure that placements have been created in the Offer Library: [Placements](/help/using/offers/offer-library/creating-placements.md); Before creating a decision, make sure that collections have been created in the Offer Library: [Collections](/help/using/offers/offer-library/creating-collections.md)

+++

<!-- ai-section-version: 1 | source-hash: d65f66b2 -->
