---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how administrators create, test, activate, update, and archive Standard integrations that connect Journey Optimizer to a third-party API to pull external data or content into outbound channels for personalization.

**Intents:**

* Create a Standard integration and define its request: URL, Path Parameter, HTTP Method, headers, and query parameters.
* Configure the Authentication Type, the Policy configuration, the Payload of a POST request, and the Response payload of a Standard integration.
* Run Send test connection on a Standard integration before activation and use a successful response as the Response payload.
* Activate, update, or archive a Standard integration, and review its usage with the Explore references menu.
* Link an active Browsing integration to a Standard integration with Enable browsing.
* Understand the send-time limits and behavior of a Standard integration.

**Glossary:**

* **Standard integration**: An integration that connects Journey Optimizer directly to a third-party API so you can pull external data or content into your outbound channels for personalization *(product-specific)*.
* **Enable browsing**: The setting that links an active Browsing integration to a Standard integration, so the response fields of the Browsing integration can be mapped to variables in headers, query and path parameters, and the payload *(product-specific)*.
* **Path Parameter**: The Name and Default value set for every placeholder added in the URL of a Standard integration. The Name is a marketer-facing label in the editor only and is not sent on the API request *(product-specific)*.
* **Type**: The setting of a header or query parameter: Constant for a fixed value, or Variable for dynamic input *(product-specific)*.
* **Mandatory**: The setting that specifies whether a header or query parameter is required *(product-specific)*.
* **Authentication Type**: How a Standard integration authenticates its requests: No Authentication (open APIs that do not require any credentials), API key (a static API key, with API Key Name, API Key Value, and Location), Basic Auth (standard HTTP Basic Authentication with Username and Password), or OAuth 2.0 (the OAuth 2.0 protocol, with a configurable Payload) *(product-specific)*.
* **Policy configuration**: The settings of an integration, such as the Timeout period for API requests, and the choice to enable throttling, cache, and/or retry *(product-specific)*.
* **Body type**: The format of the Payload for a POST method: JSON (a pasted JSON request payload with mapped variables) or GraphQL (a pasted GraphQL query, for which Journey Optimizer generates an Operation name automatically and lets you map the query variables) *(product-specific)*.
* **Response type**: The format of the response of a Standard integration, JSON or HTML *(product-specific)*.
* **Response payload**: The field that defines the expected response for authoring, including any schema applied in that step. With it, you decide which fields of the sample output are used for message personalization and specify their data types *(product-specific)*.
* **Send test connection**: A test that validates the endpoint URL, authentication, and request structure against the target API prior to activation, which reduces the risk of runtime failures during message processing *(product-specific)*.
* **Use as response payload**: Available after a successful test connection, it copies the response body into the Response payload field *(product-specific)*.
* **Explore references**: The menu used to review the usage of an integration configuration, including the journeys and campaigns that depend on it *(product-specific)*.

**Guardrails:**

* The integration feature is restricted to outbound channels (Email, Mobile message, and Push) and supports pulling JSON or HTML.
* The Name field of an integration cannot contain spaces.
* For mandatory Variable parameters, if no value is resolved at runtime and no default is provided, request generation fails with an error and the outbound API call is not made.
* With throttling enabled, supported rates are 50 to 5000 TPS. The limit applies per integration, not per API endpoint.
* With retry enabled, other failures retry three times (default), with 200 ms, 400 ms, and 800 ms between attempts.
* Marketers may reference only the exposed fields of the Response payload. Tokens for other paths fail validation in the editor.
* Updating an integration changes Authentication details and Policy configuration only. Updates apply to live journeys and campaigns.
* At send time, responses from the external API may be up to 4 MB (default). A larger response is treated as an integration error, and retries are not attempted when the failure is caused by response size.
* Calls honor the configured throttling rate. Journey Optimizer schedules attempts up to that limit even when the external system is down or returning errors.
* If cache is enabled, only successful responses are stored and reused until the cache TTL you defined expires. Failed responses are never cached.
* Each queued message carries a validity window (TTL). A message that sits past that window is discarded, and the system emits a `MessageValidityExclusion` event.

**Terminology:**

* Canonical name: Standard integration
* Canonical name: Time-to-live — Acronym: TTL
* Do not confuse: "Parameter" (the actual header or query parameter name as expected by the API) ≠ "Name" (a marketer-friendly label that authors select when mapping values in campaigns).
* Do not confuse: the cache TTL (how long successful responses are reused) ≠ the validity window (TTL) of a queued message.

**FAQ:**

* **Q: What can I change when I update an integration?** — Authentication details and Policy configuration only. Updates apply to live journeys and campaigns. Before you save changes, use the Explore references menu to confirm where the integration is used.
* **Q: Can I fill in the request from a cURL command?** — Yes. You can optionally paste a cURL command to auto-fill the URL, HTTP method, headers, and query parameters.
* **Q: How do I add path variables to the URL?** — Wrap a label in double curly braces in the URL, for example `https://api.example.com/v1/products/{{productId}}`, then set each placeholder in Path Parameter.
* **Q: Which HTTP Method can I select?** — GET or POST. For a POST method, configure the Payload by choosing a Body type.
* **Q: What do I do if the test connection does not succeed?** — Expand the Error drop-down to review the failure details, update the integration configuration as needed, and run Send test connection again.
* **Q: What happens when a response is larger than 4 MB at send time?** — It is treated as an integration error, and retries are not attempted when the failure is caused by response size.

**Related pages:**

* To link a Browsing integration to a Standard integration with Enable browsing: [Create Browsing integrations](/help/using/integrations/integrations-browsing.md)
* For integrations troubleshooting: [Integrations troubleshooting FAQ](/help/using/integrations/vendor-integration-faq.md)

**Personas:**

* **marketer:** Can create a Standard integration with Create Integration, then set its Name, Description, URL, Path Parameter, HTTP Method, headers and query parameters. Can choose the Response type and the fields of the Response payload to expose for personalization, with their data types. The page states that marketers may reference only exposed fields, and tokens for other paths fail validation in the editor. Where: "Create Standard integrations".

**Onboarding:**

* **Level:** Beginner
* **First minimal step:** Navigate to the Configurations section in the left menu, select Manage from the Integrations card, then select Create Integration.
* **Success check:** Send test connection reports that the connection succeeded, and you can select Use as response payload to copy the response body into the Response payload field.
* **Previous:** To create the active Browsing integration that Enable browsing links to a Standard integration: [Create Browsing integrations](/help/using/integrations/integrations-browsing.md)
* **Next:** For integrations troubleshooting: [Integrations troubleshooting FAQ](/help/using/integrations/vendor-integration-faq.md)

+++

<!-- ai-section-version: 1 | source-hash: adc3e692 -->
