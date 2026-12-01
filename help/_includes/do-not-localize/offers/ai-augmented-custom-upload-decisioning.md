---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** Leverage data from audiences created using Custom upload (CSV file) into Adobe Experience Platform in the legacy Decision Management capability, as eligibility criteria in offers and decisions and to personalize content in offer representations.

**Intents:**

* Create a decision rule that uses a Custom upload audience and the data of its CSV file, through the enrichment schemas linked to the audience.
* Define offer eligibility at the Add Constraints step with a Custom upload audience or with a rule leveraging the Custom upload audience.
* Use Custom upload audiences as evaluation criterion for a collection of offers at the Add Decision Scope step of a decision.
* Personalize the content of offer representations with attributes of a Custom upload audience.
* Retrieve enrichment data from a Custom upload (CSV) audience in the offer decision response.

**Glossary:**

* **Custom upload audience** *(product-specific)*: An audience created using Custom upload (CSV file) into Adobe Experience Platform. Its data is particularly useful when the data is not needed on the profile but is still essential for decisioning purposes.
* **Enrichment schemas** *(product-specific)*: Schemas linked to the selected Custom upload audience, reached from the Attributes tab when authoring a rule, that give access to all data from the CSV file.

**Guardrails:**

* When using a Custom upload (CSV) audience and you want to retrieve enrichment data in the offer decision response, you must include `"xdm:enrichedAudience": true` in your API request payload. Without this flag, enrichment attributes from the CSV-uploaded audience are not returned.
* In Decision management, only certain functions are supported when personalizing content.

**Prerequisites and permissions:**

* To leverage a Custom upload audience's attributes for personalization, you first need to add the custom audience as a constraint: at the Add Constraints step of the offer, add the audience as a constraint or select a rule leveraging the Custom upload audience.

**Applicability:**

* Applies: Decision Management (the legacy capability).
* Does not apply: Decisioning.
* Applies: Decisioning API (Hub) requests.
* Does not apply: Edge Decisioning API and batch decisioning.

**Terminology:**

* Canonical name: Custom upload audience — variants: CSV audience, Custom upload (CSV) audience, CSV-uploaded audience, custom audience
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Platform
* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Decision Management — variants: Decision management

**FAQ:**

* **What can data from Custom upload audiences be leveraged for in Decision Management?** For eligibility criteria in offers and decisions, and for personalizing content in offer representations.
* **Where can I use a Custom upload audience to refine offer and decision eligibility?** In a decision rule, as an offer constraint at the Add Constraints step, and at the decision level at the Add Decision Scope step.
* **Can a decision rule that uses a Custom upload audience be used for both offers and decisions?** Yes. Once the rule is created, it can be used at both the offer and decision level to refine their eligibility.
* **What happens if the API request payload does not include `"xdm:enrichedAudience": true`?** Enrichment attributes from the CSV-uploaded audience are not returned in the offer decision response.
* **Can I use Custom upload audiences with Edge Decisioning API?** No. The functionality is available exclusively through Decisioning API (Hub) requests and is not supported by Edge Decisioning API or batch decisioning.
* **How do I personalize offer representation content with Custom upload audience data?** Once the audience is added as a constraint, access the Profile Attributes tab, search for the Custom upload audience, and select the relevant attributes from the audience.

**Related pages:**

* If you are using the new Decisioning capability: [Use Adobe Experience Platform data for decisioning](/help/using/experience-decisioning/aep-data-exd.md)
* To find out which capability you are using: [Learn about Decisioning](/help/using/experience-decisioning/gs-experience-decisioning.md)
* For more information on Custom upload audiences: [Get started with audiences & Journey Optimizer](/help/using/audience/about-audiences.md)
* For the Decisioning API request payload: [Learn more about the Decisioning API](/help/using/offers/api-reference/offer-delivery-api/decisioning-api.md)
* To create a decision rule: [Learn how to create a decision rule](/help/using/offers/offer-library/creating-decision-rules.md)
* To use Custom upload audiences as offer constraint: [Learn how to add constraints to an offer](/help/using/offers/offer-library/add-constraints.md)
* To use Custom upload audiences at the decision level: [Learn how to define decision scope](/help/using/offers/offer-activities/create-offer-activities.md)
* To personalize the content of offer representations: [Learn how to add representations to an offer](/help/using/offers/offer-library/add-representations.md)
* For the functions supported when personalizing content in Decision management: [Supported functions in the personalization editor](/help/using/offers/offer-library/personalization-editor-supported-functions.md)

**Personas:**

* **marketer:** Can create a decision rule by dragging a Custom upload audience from the Audiences tab into the rule canvas. Can use the enrichment schemas linked to the selected audience, from the Attributes tab, to use all data from the CSV file in the rule. Can use a Custom upload audience, or apply a rule leveraging it, to define offer eligibility at the Add Constraints step. Can use Custom upload audiences as evaluation criterion for a collection of offers at the Add Decision Scope step. Can select attributes of the Custom upload audience in the Profile Attributes tab to personalize the offer representation content. The page states that the custom audience first needs to be added as a constraint to leverage its attributes for personalization. Where: "Intents".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** When authoring a rule, access the Audiences tab and search for your CSV audience in the list.

+++

<!-- ai-section-version: 1 | source-hash: 3f2a732a -->
