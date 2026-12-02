---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** The `externalDataLookup` helper in the Journey Optimizer personalization editor dynamically fetches data from an external endpoint, configured in an Action, to generate content for inbound channels like the Code-based Experience, Web and In-App Message channels.

**Intents:**

* Configure an external endpoint in an Action from the Administration > Configurations menu so that the `externalDataLookup` helper can call it.
* Insert the `externalDataLookup` helper from Helper functions > Helpers in the personalization editor and replace its `actionId` and `result` placeholder values.
* Pass header, query and payload parameter values to the endpoint call, as fixed values or by referencing profile fields or other contextual attributes.
* Use the result variable of the `externalDataLookup` helper to insert fetched data into the content of an inbound action.
* Show fallback content when an external data lookup times out or returns an error.
* Check timeout or error details of external data lookups in the Edge Delivery view of Adobe Experience Platform Assurance.

**Glossary:**

* **externalDataLookup helper** *(product-specific)*: A helper of the Journey Optimizer personalization editor that dynamically fetches data from an external endpoint for use in generating content for inbound channels.
* **Action** *(product-specific)*: Where you configure details about an external endpoint, such as URL, GET vs. POST method, header parameters, query parameters, POST body JSON schema and response JSON schema. An Action can be used in journeys, in a Custom Action activity to fetch content, and in journeys and inbound campaigns, in an `externalDataLookup` helper to fetch data in an inbound action.
* **Result variable** *(product-specific)*: The name set in the `result` parameter of the `externalDataLookup` helper, used to access the fetched content.
* **customActions block** *(product-specific)*: A block under the Edge Delivery section of an Assurance trace, as part of execution details, with request and response details. The errors section should help with debugging if there were any issues while executing a custom action.

**Guardrails:**

* **Maximum number of lookups (hard limit):** An inbound message request supports a maximum of 10 lookups of any kind, including external data lookups. Each call to the helper counts, including repeated calls to the same endpoint and calls inside an `#each` loop (once per iteration). Exceeding this limit can fail the entire request. To reduce lookups, call the endpoint once, outside any loop, and reuse the result.
* **Default timeout (default):** By default, Journey Optimizer uses a timeout of 300ms when calling an external endpoint. Contact your Adobe representative to increase this timeout for an endpoint.
* **Response schema browsing and expression validation:** In the personalization editor, you cannot browse the schema of the endpoint response when inserting expressions. Journey Optimizer does not validate references to JSON attributes from the response used in expressions.
* **Supported data types for parameters:** The supported data types for payload variable parameters to be substituted via the `externalDataLookup` helper are `String`, `Integer`, `Decimal`, `Boolean`, `listString`, `listInt`, `listInteger`, `listDecimal`.
* **Updated actions:** Changes to an Action configuration are not reflected in the corresponding `externalDataLookup` calls in live campaigns and journeys. For a change to be reflected, you need to copy or modify any live campaigns or journeys that are using the Action in an `externalDataLookup` helper.
* **Authentication:** For now, authentication options in the Action configuration are not supported by the `externalDataLookup` helper. For API key-based authentication or other plaintext authorization keys, you can specify them as header fields in the Action configuration.
* **Multi-pass rendering:** Multi-pass rendering is supported.
* **Endpoint load:** The endpoint is called dynamically at the time the Journey Optimizer personalization request is received and processed by the AEP Edge Network. The external endpoint needs to be able to handle at least as much concurrent load and throughput as the client is sending for the given surface to the AEP Edge Network.

**Prerequisites and permissions:**

* The `externalDataLookup` helper capability is only available for a set of organizations (Limited Availability).
* To use the `externalDataLookup` helper, you must first define an Action in the Administration > Configurations menu. Creating the Action only needs to be done once for each endpoint.

**Terminology:**

* Canonical name: External Data Lookup helper — variants: externalDataLookup helper, external data lookup helper
* Canonical name: Adobe Experience Platform — Acronym: AEP
* Canonical name: Adobe Experience Platform Edge Network — variants: AEP Edge Network
* Canonical name: Adobe Experience Platform Assurance — variants: Assurance
* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Do not confuse: "Action" (where you configure the external endpoint) ≠ "Custom Action activity" (the journey activity in which an Action can be used to fetch content).

**FAQ:**

* **How do I pass a contextual attribute from the request as a parameter to an external data lookup?** Use the Contextual Attributes > Datastream > Event menu to browse the Experience Event schema you are using and insert the relevant attribute as a parameter value, for example `query.myQueryParameter=context.datastream.event.<schemaId>.my.xdm.attribute`.
* **Does Journey Optimizer do any caching of external endpoint responses?** Not currently. Caching of external endpoint responses will be supported in the future.
* **How many lookups can an inbound message request make?** A maximum of 10 lookups of any kind, including external data lookups; each call to the helper counts, including calls inside an `#each` loop (once per iteration).
* **What happens when the endpoint times out or cannot be reached?** The result variable is empty, and any references to attributes within it are also empty.
* **Can I browse the response schema in the personalization editor?** No. You cannot browse the schema of the endpoint response when inserting expressions, and Journey Optimizer does not validate references to JSON attributes from the response.

**Troubleshooting:**

* **Endpoint timeout or error:** Journey Optimizer uses a strict timeout when calling the external endpoint. If the endpoint times out or there is any other sort of error reaching the endpoint, the result variable is empty and any references to attributes within it are also empty: a displayed attribute shows as blank, and a loop through an array attribute in the result returns no items. To handle timeouts or errors by showing fallback content, check if the result of the lookup is empty and display fallback content in that case.
* **Expected results not seen:** Timeout and error details for external data lookups are included in the Edge Delivery view in Adobe Experience Platform Assurance. Start an Assurance session, initiate a Journey Optimizer call from a web or mobile implementation, and use the Edge Delivery view to check for timeout or error details.

**Examples:**

* Helper syntax: `{{externalDataLookup actionId="d130c8e2-9a2d-45d5-bcb6-bc39865b4a56" result="result" optional-parameters...}}`
* Parameter names: header parameters `header.<parameter-name>`, query parameters `query.<parameter-name>`, payload parameters `payload.<parameter-name>`.
* Fixed parameter values: `{{externalDataLookup actionId="..." result="result" header.myHeaderParameter="value1" query.myQueryParameter="value2" payload.myPayloadParameter="value3"}}`
* Parameter value from a profile field: `{{externalDataLookup actionId="..." result="result" query.myQueryParameter=profile.myProfileValue}}`
* Nested payload attribute with dot notation: `{{externalDataLookup actionId="..." result="result" payload.context.channel="web"}}`
* Looping through fetched items in a Code-based Experience JSON action: `{{#each result.videos as |item|}}` with `{{item.title}}` and `{{item.video_page_url}}`, closed by `{{/each}}`.
* Fallback value for a single attribute: `{%=result.videos[0].description ?: "none found" %}`
* Conditional rendering of a block of content: `{%#if result%}` ... `{%else%}` ... `{%/if%}`

**Related pages:**

* To configure the Action for the endpoint: [Learn how to configure a custom action](/help/using/action/about-custom-action-configuration.md)
* For the maximum number of lookups of an inbound message request: [Journey Optimizer guardrails and limitations](/help/using/start/guardrails.md)

**Personas:**

* **developer:** Can insert the `externalDataLookup` helper and replace its `actionId` placeholder with the Action ID and its `result` placeholder with a name of choice. Can use the result variable to reference fields defined in the response payload of the Action definition. Can pass variable header, query or payload values with the `header.<parameter-name>`, `query.<parameter-name>` and `payload.<parameter-name>` parameters. Can set these parameter values as fixed values or by referencing profile fields or other contextual attributes. The page states that an inbound message request supports a maximum of 10 lookups of any kind, including external data lookups. Where: "How it works".

**Onboarding:**

* **Level:** Experienced
* **First minimal step:** Create an Action to configure the endpoint for the lookup, then note and copy the Action ID.
* **Previous:** Before using the helper, define an Action that configures the endpoint for the lookup: [Learn how to configure a custom action](/help/using/action/about-custom-action-configuration.md)

+++

<!-- ai-section-version: 1 | source-hash: f5079ade -->
