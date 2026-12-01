---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to create, review and manage personalized offers, which are listed in the Offers menu.

**Intents:**

* Create a personalized offer by selecting Create offer, then Personalized offer, and specifying its name and its start and end date and time.
* Associate one or several existing collection qualifiers and key-value offer attributes with the offer.
* Assign custom or core data usage labels to the offer with Manage access.
* Add representations and constraints to the offer, then review it and either save and approve it or save it as a draft.
* Manage offers from the offer list: display properties, edit, change the status, duplicate, archive or delete an offer, or delete or change the status of multiple offers at the same time.
* Monitor all the changes made to an offer from the Change log tab of the offer's detailed information.

**Glossary:**

* **Collection qualifiers** *(product-specific)*: Qualifiers that you can associate with an offer, allowing you to search and organize the Offer Library more easily.
* **Offer attributes** *(product-specific)*: A section of the offer that allows you to associate key-value pairs with the offer for reporting and analysis purposes.
* **Representations** *(product-specific)*: Elements you add to an offer to define where the offer will display in the message.
* **Constraints** *(product-specific)*: Elements you add to an offer to set the conditions for the offer to be displayed.
* **Draft**: Offer status. A duplicated offer has the Draft status by default, and an offer saved as a draft can be edited and approved later on.
* **Approved**: Offer status set when you select Save and approve.
* **Archived**: Offer status set by the Archive action. An archived offer is still available from the list.

**Guardrails:**

* Outside of the start and end dates, the offer is not selected by the Decisioning engine. When selecting times, your current time zone is taken into account.
* Updating the start/end dates can have an impact on capping.
* When personalizing representation content, only certain functions are supported.
* The size of an offer including all its representations cannot exceed 300KB (hard limit).
* Profile estimates are unavailable when rule parameters include data not in the profile, such as context data. For example, an eligibility rule that requires the current weather to be ≥80 degrees.
* Deleting an offer cannot be undone: the offer and its content are not accessible anymore.
* If the offer is used in a collection or a decision, it cannot be deleted. You must remove the offer from any objects first.
* An offer with the Archived status cannot be set back to Draft or Approved. You can only duplicate or delete it.

**Prerequisites and permissions:**

* Before creating an offer, make sure that you created a placement in which the offer will be displayed.
* If you want to add an eligibility condition, make sure that you created a decision rule that will define the condition under which the offer will be presented.
* If you want to associate collection qualifiers with the offer, make sure that you created one or several collection qualifiers.

**Applicability:**

* Applies to: personalized offers for the legacy Decision Management capability.
* Does not apply to: the new Decisioning capability.

**Terminology:**

* Canonical name: Object level access control — Acronym: OLAC — variants: Object Level Access Control

**FAQ:**

* **Can I save an offer without approving it?** Yes. You can save the offer as a draft, in order to edit and approve it later on. The offer then displays in the list with the Draft status.
* **How do I set an approved offer back to Draft?** Select the approved offer and select Undo approve. To set the status to Approved again, select the corresponding button that is then displayed.
* **Why can an offer not be deleted?** If the offer is used in a collection or a decision, it cannot be deleted. Remove the offer from any objects first.
* **When are profile estimates unavailable?** When rule parameters include data not in the profile, such as context data.
* **What happens when I change the status of several offers with different statuses?** Only the relevant statuses are changed.
* **What does Duplicate create?** An offer with the same properties, representations, eligibility rules and constraints, with the Draft status by default.

**Related pages:**

* For decision items in the new Decisioning capability: [Decision items](/help/using/experience-decisioning/items.md)
* To find out which capability you are using: [Learn about Decisioning](/help/using/experience-decisioning/gs-experience-decisioning.md)
* To create the placement in which the offer will be displayed: [Create placements](/help/using/offers/offer-library/creating-placements.md)
* To create a decision rule for an eligibility condition: [Create decision rules](/help/using/offers/offer-library/creating-decision-rules.md)
* To create collection qualifiers to associate with the offer: [Create collection qualifiers](/help/using/offers/offer-library/creating-tags.md)
* For data usage labels assigned with Manage access: [Learn more about Object Level Access Control (OLAC)](/help/using/administration/object-based-access.md)
* To add or modify representations: [Add representations to an offer](/help/using/offers/offer-library/add-representations.md)
* For the functions supported when personalizing representation content: [Supported functions in the personalization editor](/help/using/offers/offer-library/personalization-editor-supported-functions.md)
* To add constraints, edit eligibility rules and constraints, or check the impact of updating the start/end dates on capping: [Add constraints to an offer](/help/using/offers/offer-library/add-constraints.md)
* To monitor all the changes made to an offer: [monitor all the changes](/help/using/offers/get-started/user-interface.md)

**Personas:**

* **marketer:** Can create a personalized offer by selecting Create offer, then Personalized offer, and specifying its name and its start and end date and time. Can add representations and constraints to the offer, then review it and select Save and approve or save it as a draft. The page states that the size of an offer including all its representations cannot exceed 300KB. Where: "Create an offer".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Select Create offer, then select Personalized offer.
* **Success check:** The offer displays in the list with the Approved or Draft status, depending on whether you approved it or not.
* **Previous:** Before creating an offer, make sure that you created a placement in which the offer will be displayed: [Create placements](/help/using/offers/offer-library/creating-placements.md); If you want to add an eligibility condition, make sure that you created a decision rule before creating the offer: [Create decision rules](/help/using/offers/offer-library/creating-decision-rules.md)

+++

<!-- ai-section-version: 1 | source-hash: 3fae18c7 -->
