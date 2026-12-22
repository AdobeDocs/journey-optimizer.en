---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains the additional steps to set up a data system that pushes events to the Streaming Ingestion APIs, using the payload copied from the payload preview, so configured events actually reach Journey Optimizer and trigger journeys.

**Intents:**

* Get the inlet URL from Adobe Experience Platform APIs
* Copy the payload from the payload preview in the Event menu
* Set up a POST API call to the Streaming Ingestion APIs inlet using the copied payload
* Determine where to get all the variables present in the payload
* Configure the request body type and the organization ID header for the call

**Glossary:**

* **Streaming Ingestion APIs**: The APIs to which the data system pushes events, using the payload copied from Journey Optimizer *(product-specific)*
* **Inlet**: The URL of the streaming connection that receives your events in Experience Platform, to which the POST API call is sent *(product-specific)*
* **Header (payload preview)**: The `header` object of the payload (`msgType`, `msgId`, `schemaRef` and so on), not an HTTP request header *(product-specific)*
* **Payload preview**: The view in the Event menu from which you copy the payload to use in the body of the API call *(product-specific)*
* **x-gw-ims-org-id**: The header key used to pass your organization ID in the API call *(product-specific)*

**Guardrails:**

* Set up a POST API call to the Streaming Ingestion APIs URL (the inlet) and place the copied payload in the body, the data section, of the call.
* Select application/json as the body type.
* Pass the organization ID in the header using the key x-gw-ims-org-id, with the organization ID value in the form XXX@AdobeOrg.
* In the payload preview, the Header section is already autofilled with many of the expected values; Header means the `header` object of the payload, not an HTTP request header.

**Terminology:**

* Canonical name: Additional steps to send events
* Synonyms: "inlet" = "URL of the streaming connection that receives events"
* Do not confuse: the payload "header" object ≠ an HTTP request header (the organization ID goes in the HTTP header x-gw-ims-org-id)

**FAQ:**

* **Q: Where do I get the payload to send?** — Copy it from the payload preview in the Event menu.
* **Q: What body type should the API call use?** — application/json.
* **Q: How do I pass the organization ID?** — In the header, using the key x-gw-ims-org-id with the value in the form XXX@AdobeOrg.
* **Q: What kind of API call is used to send events?** — A POST API call to the Streaming Ingestion APIs URL, called an inlet.

**Personas:**

* **developer:** Can set up a POST API call to the Streaming Ingestion APIs inlet URL, using the payload copied from the Event menu payload preview. Can replace payload variables, such as the address field, with values like the recipient's email. The page states that the organization ID is passed in the header using the key x-gw-ims-org-id. Where: "Additional steps to send events".
* **admin:** Can configure the data system that pushes events to the Streaming Ingestion APIs, using the payload copied from the Event menu payload preview. The page states that event requirements and limitations for streaming, Query Service, and batch ingestion appear in the Journey guardrails page. Where: "Guardrails".

**Onboarding:**

* **Level:** Intermediate, Experienced
* **First minimal step:** Get the inlet URL from Adobe Experience Platform APIs.
* **Previous:** Configure the event's payload fields: [Configure a unitary event](/help/using/event/about-creating.md)
* **Next:** Check event requirements and limitations for streaming, Query Service, and batch ingestion: [Journey Optimizer guardrails and limitations](/help/using/start/guardrails.md)

+++

<!-- ai-section-version: 2 | source-hash: 61bd1d63 -->
