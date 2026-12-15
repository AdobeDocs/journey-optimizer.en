---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to create placements for offers in the legacy Decision Management capability, including their properties, request settings and response format.

**Intents:**

* Create a placement with Create placement and confirm it with Save.
* Define the properties of a placement: Name, Channel type, Content type and Description (optional).
* Configure the Request settings of a placement: Allow Duplicates across placements and Request offer.
* Configure the Response format of a placement: Include content and Include metadata.
* Retrieve placements in the list of placements of the Components menu, using filters for a specific channel or content.
* Select a created placement in the placements list to display its properties and edit it.

**Glossary:**

* **Placement** *(product-specific)*: Helps ensure that the right offer content shows up in the right location within your message. When you add content to an offer, you are asked to select a placement in which that content can be shown.
* **Channel type**: The channel for which the placement will be used.
* **Content type**: The type of content that the placement will be allowed to display: Text, HTML, Image Link, or JSON.
* **Allow Duplicates across placements**: Controls whether the same offer can be proposed multiple times across different placements. If enabled, the system considers the same offer for multiple placements. By default, the parameter is set to false.
* **Request offer**: Adjusts the number of returned offers. By default, one offer of the decision scope is returned for each profile.
* **Include content / Include metadata**: Specify if the offer's content and metadata should be returned in the API response. You can include all metadata or specific fields only. By default, Include metadata value is set to true.

**Guardrails:**

* If Allow Duplicates across placements is set to false for any placement in a decisioning request, all placements in the request inherit the "false" setting.
* If you configure the Request settings and Response format parameters both in the user interface and the API request, values from the API request prevail over the ones from the interface.
* With the Edge Decisioning API, you cannot set the Request settings and Response format parameters into your request. You need to define them in the placement screen.
* With the Batch Decisioning API, you can set the Request settings and Response format parameters either in the placement screen or in your API request. If there is a mismatch of parameter values between the screen and the API request, the request values are used.

**Terminology:**

* Canonical name: Decision Management — variants: decision management
* Do not confuse: "Decision Management" (the legacy capability that this page covers) ≠ "Decisioning" (the new capability, with its own placements page)

**FAQ:**

* **Where is the list of placements?** The list of placements is accessible in the Components menu. Filters are available to help you retrieve placements according to a specific channel or content.
* **How many offers are returned for a placement?** By default, one offer of the decision scope is returned for each profile. You can adjust the number of returned offers with Request offer.
* **Can the placement parameters be set in an API request?** With the Decisioning API and the Batch Decisioning API, yes. With the Edge Decisioning API, you cannot set them into your request and need to define them in the placement screen.
* **Which values are used if the parameters are set both in the interface and in the API request?** Values from the API request prevail over the ones from the interface.
* **Can a placement be edited after it is created?** Once the placement is created, it displays in the placements list. You can select it to display its properties and edit it.

**Examples:**

* Three placements corresponding to different types of content: image, text and HTML.
* If you select 2 in Request offer, the best 2 offers display for the selected decision scope.

**Best practices:**

* Make sure to define a meaningful name for the placement to retrieve it more easily.
* Configuring the Request settings and Response format parameters in the user interface can help you save time, as you do not have to pass them in each API request.

**Related pages:**

* If you are using the new Decisioning capability: [Create email placements](/help/using/experience-decisioning/placements.md)
* If you are not sure which capability you are using: [Learn about Decisioning](/help/using/experience-decisioning/gs-experience-decisioning.md)
* If you are working with the Batch Decisioning API: [Batch Decisioning API](/help/using/offers/api-reference/offer-delivery-api/batch-decisioning-api.md)

**Personas:**

* **marketer:** Can create a placement with Create placement and define its Name, Channel type, Content type and optional Description. Can set Allow Duplicates across placements and Request offer in the Request settings section. Can set Include content and Include metadata in the Response format section. Can retrieve placements in the Components menu with filters for a specific channel or content, then select a placement to edit it. The page states that values from the API request prevail over the ones from the interface. Where: "Create placements".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Select Create placement.
* **Success check:** Once the placement is created, it displays in the placements list.

+++

<!-- ai-section-version: 1 | source-hash: b18db28c -->
