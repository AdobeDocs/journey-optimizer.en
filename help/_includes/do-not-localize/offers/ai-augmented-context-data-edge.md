---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** For the legacy Decision Management capability, this page shows how to pass context data in Edge Decisioning requests and use it in eligibility rules, through a use case that delivers offers based on the device type of customers.

**Intents:**

* Set up an experience event schema, a dataset and a datastream to pass context data in Edge Decisioning requests.
* Create eligibility rules that use the context data deviceType to determine which offers to show.
* Create an offer for each device type, link each offer to its eligibility rule and create a fallback offer.
* Add the offers to a static collection and create a decision that picks the best offer based on the device type.
* Build the Edge Decisioning request with the datastream ID in the endpoint, the context data in the payload and the decision scope of the offer decision.

**Glossary:**

* **Edge Decisioning context** *(product-specific)*: The context data passed in Edge Decisioning requests.
* **Fallback offer** *(product-specific)*: In this use case, the offer ("Context Fallback Content") to display if no specific device criteria are met.
* **Static collection** *(product-specific)*: In this use case, the collection ("Edge Device Context") that groups the device-specific offers and where the offer decision picks eligible offers to present to customers.
* **Offer decision** *(product-specific)*: In this use case, a decision that leverages the Offer Decision Engine to pick the best offer to present to users based on their device type.

**Guardrails:**

* The Edge Decisioning context payload needs to be XDM Experience Event compliant: the context needs to be defined as part of the XDM Experience Event that is used for data collection.

**Prerequisites and permissions:**

* An experience event schema that contains the context fields. The offer context experience event schema needs to be part of profile, with a CUSTOMER_ID field used as the primary identity.
* A dataset for the context data. Make sure it is enabled for profile.
* A datastream created from the Data Collection > Datastreams menu, with "Adobe Experience Platform" selected as the service and the context dataset as the event dataset. Its ID is used in the API request endpoint.

**Terminology:**

* Canonical name: Experience Data Model — Acronym: XDM
* Do not confuse: "Decision Management" (the legacy capability covered by this page) ≠ "Decisioning" (the new capability)
* Do not confuse: Edge Decisioning context ≠ context passed in a free format using the Decisioning API

**FAQ:**

* **What format does context data need in Edge Decisioning requests?** The context payload needs to be XDM Experience Event compliant, unlike the free format used with the Decisioning API.
* **Which identity does the offer context experience event schema need?** The schema needs to be part of profile, with a CUSTOMER_ID field used as the primary identity.
* **Where is the datastream ID used?** In the endpoint of the Edge Decisioning request, as the `configId` value.
* **What goes in the `decisionScopes` node of the request?** The decision scope of the offer decision configured previously, copied and pasted from the offer decision.
* **What happens if no specific device criteria are met in this use case?** The fallback offer ("Context Fallback Content") is displayed.

**Examples:**

* Experience event schema: an "Offer Context" field group with two properties, language and deviceType, used in offer ranking and eligibility rules.
* Eligibility rule "Edge Context Rule - iphone" (deviceType = 'iphone'), PQL syntax: `select _Any1 from xEvent where _Any1._experienceplatform.offerContextData.deviceType.equals("iphone", false)`. The "Edge Context Rule - ipad" rule uses the same syntax with "ipad".
* Offers: "Edge Context - iPhone Offer Content" linked to "Edge Context Rule - iphone", and "Edge Context - iPad Offer Content" linked to "Edge Context Rule - ipad".
* Endpoint: `https://edge.adobedc.net/ee/irl1/v1/interact?configId=f3c47f2a-c484-4908-87a5-a82b55039e22`
* Payload: the sample request passes `"offerContextData" : { "language" : "NL", "deviceType" : "iphone" }` under `_experienceplatform` in the event `xdm` object, and the decision scope in `query.personalization.decisionScopes`.
* Context data can also be leveraged in ranking formulas, or to personalize offer representations dynamically: for example, a single offer that displays a given image if the user has an iPhone, and another one for iPad users.

**Related pages:**

* If you are using the new Decisioning capability: [Leverage context data in Decisioning](/help/using/experience-decisioning/context-data.md)
* To find out which capability you are using: [Learn about Decisioning](/help/using/experience-decisioning/gs-experience-decisioning.md)
* To leverage context data in ranking formulas: [Ranking formulas - Boost offers based on context data](/help/using/offers/ranking/create-ranking-formulas.md)
* To personalize offer representations based on context data: [Personalize representations based on context data](/help/using/offers/offer-library/add-representations.md)

**Personas:**

* **developer:** Can pass context data in Edge Decisioning requests, using the ID of the datastream created previously as the configId value in the endpoint. Can pass the language and deviceType context fields in the offerContextData node under _experienceplatform in the event xdm object. Can copy-paste the decision scope of the offer decision into the decisionScopes node of the payload. The page states that the context payload needs to be XDM Experience Event compliant. Where: "Pass context data in the edge decisioning request".

**Onboarding:**

* **Level:** Experienced
* **First minimal step:** Define an experience event schema that contains the offer context fields.

+++

<!-- ai-section-version: 1 | source-hash: deff0f7f -->
