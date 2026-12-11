---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to create ranking formulas, expressed in PQL syntax, that determine which offer is presented first for a placement in the legacy Decision Management capability, with example formulas.

**Intents:**

* Create a ranking formula from the Ranking tab of the Components menu by specifying its name, description, and formula.
* Select an existing ranking formula from the list to get details and edit or delete it.
* Assign a ranking formula to a placement in a decision to rank eligible offers for that placement.
* Write a ranking formula that boosts offers based on profile attributes, offer attributes, or an offer end date.
* Write a ranking formula that boosts offers based on context data passed in the Decisioning API or Edge Decisioning API call.

**Glossary:**

* **Ranking formula** *(product-specific)*: A rule, expressed in PQL syntax, that determines which offer should be presented first for a given placement, rather than taking into account the offers' priority scores. A ranking formula can leverage profile attributes, context data, and offer attributes.

**Guardrails:**

* When creating a ranking formula, looking back into a previous period of time is not supported (for instance, specifying an experience event that occurred within the last month as a component of the formula). Any attempt to include a lookback period during formula creation triggers an error when saving the formula.

**Terminology:**

* Canonical name: Ranking formula — variants: ranking formulas
* Do not confuse: "Decision Management" (the legacy capability this page covers) ≠ "Decisioning" (the new capability, with its own ranking formulas page).
* Do not confuse: "Decisioning API" ≠ "Edge Decisioning API". In the context data examples, the Decisioning API formulas read context data with `@{_xdm.context.additionalParameters;version=1}`, while the Edge Decisioning API formulas read it with `xEvent.<OrgID>`.

**FAQ:**

* **Where do I create a ranking formula?** Access the Components menu, then select the Ranking tab. The Formulas tab is selected by default and shows the list of previously created formulas. Select Create ranking.
* **What can a ranking formula leverage?** Ranking formulas are expressed in PQL syntax and can leverage profile attributes, context data, and offer attributes.
* **Can a ranking formula look back into a previous period of time?** No. Looking back into a previous period of time is not supported, and including a lookback period triggers an error when saving the formula.
* **How do I use a ranking formula once it is created?** Assign it to a placement in a decision, where it is used to rank eligible offers for that placement.
* **How is context data added when using the Decisioning API?** The context data is added to the profile element in the request body, in `xdm:contextData` with `"@type":"_xdm.context.additionalParameters;version=1"` and the values under `xdm:data`.
* **What do I replace `<OrgID>` with in the Edge Decisioning API examples?** Replace `<OrgID>` with your Organization Tenant ID.

**Examples:**

* Boost offers with a certain offer attribute based on a profile attribute: if the profile lives in the city corresponding to the offer, double the priority for all offers in that city: `if( offer.characteristics.get("city") = homeAddress.city, offer.rank.priority * 2, offer.rank.priority)`.
* Boost offers where the end date is less than 24 hours from now: `if( offer.selectionConstraint.endDate occurs <= 24 hours after now, offer.rank.priority * 3, offer.rank.priority)`.
* Boost offers based on a customer propensity score: with the tenant `_salesvelocity` and scores stored in the `individualScoring` array of the profile schema, offers contain a `propensityType` attribute that matches the score category. The formula sets the priority of each offer to the customer's `propensityScore` for that `propensityType`, and uses the static priority set on the offer if no score is found.
* Boost the offer priority by 10 if the channel from context data matches the customer's preferred channel (Decisioning API): `if (@{_xdm.context.additionalParameters;version=1}.channel.isNotNull() and @{_xdm.context.additionalParameters;version=1}.channel.equals(_abcMobile.preferredChannel), offer.rank.priority + 10, offer.rank.priority)`.
* The same boost with the Edge Decisioning API: `if (xEvent.<OrgID>.channel.isNotNull() and xEvent.<OrgID>.channel.equals(_abcMobile.preferredChannel), offer.rank.priority + 10, offer.rank.priority)`.
* Content Origin Boost (Decisioning API): `if (@{_xdm.context.additionalParameters;version=1}.contentorigin.isNotNull() and offer.characteristics.contentorigin=@{_xdm.context.additionalParameters;version=1}.contentorigin, offer.rank.priority * 100, offer.rank.priority)`.
* Weather Boost (Edge Decisioning API): `if (xEvent.<OrgID>.weather.isNotNull() and offer.characteristics.weather=xEvent.<OrgID>.weather, offer.rank.priority * offer.characteristics.scoringBoost, offer.rank.priority)`.

**Related pages:**

* If you are using the new Decisioning capability: [Ranking formulas](/help/using/experience-decisioning/ranking/ranking-formulas.md)
* To find out which capability you are using: [Learn about Decisioning](/help/using/experience-decisioning/gs-experience-decisioning.md)
* To assign a ranking formula to a placement in a decision: [Configure offers selection in decisions](/help/using/offers/offer-activities/configure-offer-selection.md)
* To work with context data and pass it using the Edge Decisioning and Decisioning APIs: [Learn how to work with context data](/help/using/offers/context-data.md)

**Personas:**

* **marketer:** Can create a ranking formula from the Ranking tab of the Components menu by specifying the formula name, description, and formula, then selecting Save. Can select a ranking formula from the list to get details and edit or delete it. Can assign a ranking formula to a placement in a decision to rank eligible offers for that placement. The page states that any attempt to include a lookback period during formula creation will trigger an error when saving it. Where: "Create a ranking formula".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Access the Components menu, then select the Ranking tab.
* **Success check:** Your ranking formula is created, and you can select it from the list to get details and edit or delete it.
* **Next:** Once a ranking formula has been created, to assign it to a placement in a decision: [Configure offers selection in decisions](/help/using/offers/offer-activities/configure-offer-selection.md)

+++

<!-- ai-section-version: 1 | source-hash: 27fc68de -->
