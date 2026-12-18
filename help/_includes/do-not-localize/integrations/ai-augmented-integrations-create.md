---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** Administrators create, test, activate, update, and archive Standard integrations that connect Journey Optimizer to third-party APIs, so external data or content can personalize outbound messages.

**Intents:**

* Create a Standard integration and define its request: URL, path parameters, HTTP method, headers, and query parameters.
* Configure authentication, policy configuration, request payload, and response payload for an integration.
* Link an active Browsing integration to a Standard integration with Enable browsing.
* Run Send test connection to validate the integration before activation.
* Activate, update, or archive an integration and review where it is used with Explore references.
* Understand send-time behavior: response size, throttling, cache, and message validity window.

**Glossary:**

* **Standard integration** *(product-specific)*: an integration that connects Journey Optimizer directly to a third-party API to pull external data or content into outbound channels for personalization.
* **Browsing integration** *(product-specific)*: an integration you can link to a Standard integration's parameter, so the value marketers select is automatically passed to the API call.
* **Enable browsing** *(product-specific)*: the option that links an active Browsing integration, so its response fields can be mapped to variables in headers, query and path parameters, and the payload.
* **Path Parameter** *(product-specific)*: the setting with a Name and a Default value for every placeholder added in the URL. Its Name is a marketer-facing label in the editor only and is not sent on the API request.
* **Parameter** and **Name** (headers and query parameters): Parameter is the actual header or query parameter name as expected by the API; Name is a marketer-friendly label that authors select when mapping values in campaigns.
* **Type** (headers and query parameters): Constant for a fixed value, Variable for dynamic input.
* **Authentication Type** *(product-specific)*: No Authentication (open APIs that do not require credentials), API key (API Key Name, API Key Value, and Location), Basic Auth (Username and Password), or OAuth 2.0 (configure or update the Payload).
* **Policy configuration** *(product-specific)*: settings such as the Timeout period for API requests, with the choice to enable throttling, cache, and/or retry.
* **Body type** *(product-specific)*: the Payload format for a POST method, JSON or GraphQL. With GraphQL, Journey Optimizer generates an Operation name automatically and lets you map the corresponding query variables.
* **Response payload** *(product-specific)*: the field where you paste a sample JSON response payload to detect data types and decide which fields of the sample output are used for message personalization; it defines the expected response for authoring, including any schema applied in that step.
* **Send test connection** *(product-specific)*: a connectivity test that validates the endpoint URL, authentication, and request structure against the target API prior to activation, which reduces the risk of runtime failures during message processing.
* **Use as response payload** *(product-specific)*: the option shown after a successful test that copies the response body into the Response payload field.
* **Explore references** *(product-specific)*: the menu, available after activation from the advanced menu icon, to review usage for the configuration, including journeys and campaigns that depend on it.
* **MessageValidityExclusion** *(product-specific)*: the event the system emits when it discards a queued message, so stale work clears from the queue and resources stay available.

**Guardrails:**

* Name: the integration Name field cannot contain spaces.
* HTTP Method: GET or POST.
* Throttling: with throttling enabled, supported rates are 50 to 5000 TPS. Limits apply to the integration, not each API endpoint. Calls honor the configured throttling rate, and attempts are scheduled up to that limit even when the external system is down or returning errors.
* Retry: with retry enabled, other failures retry three times (default), with 200 ms, 400 ms, and 800 ms between attempts.
* Cache: if cache is enabled, only successful responses are stored and reused until the cache TTL you defined expires; failed responses are never cached.
* Exposed fields: marketers may reference only exposed fields; tokens for other paths fail validation in the editor.
* Update: you can change Authentication details and Policy configuration only. Updates apply to live journeys and campaigns.

**Applicability:**

* Applies: outbound channels (Email, Mobile message, and Push).
* Supports pulling JSON or HTML.

**Terminology:**

* Canonical name: Standard integration — variants: external integration.
* Canonical name: Time-to-live — Acronym: TTL.
* Do not confuse: "Standard integration" ≠ "Browsing integration".
* Do not confuse: "cache TTL" (how long successful responses are reused) ≠ "validity window (TTL)" (how long a queued message stays valid).

**FAQ:**

* **Q: Can I auto-fill the request settings?** A: Optionally, paste a cURL command to auto-fill the URL, HTTP method, headers, and query parameters.
* **Q: How do I add a path variable to the URL?** A: Wrap a label in double curly braces in the URL, then set each placeholder in Path Parameter.
* **Q: What does Send test connection validate?** A: The endpoint URL, authentication, and request structure against the target API, prior to activation.
* **Q: When do I activate the integration?** A: After the test succeeds, select Activate in the integration configuration.
* **Q: What should I do before saving changes to an integration?** A: Use the Explore references menu to confirm where the integration is used. Updates apply to live journeys and campaigns.
* **Q: Can marketers use any field of the response?** A: No. Marketers may reference only exposed fields; tokens for other paths fail validation in the editor.

**Troubleshooting:**

* **Send test connection does not succeed:** expand the Error drop-down to review the failure details, update the integration configuration as needed, and run Send test connection again.
* **Request generation fails with an error and the outbound API call is not made:** a mandatory Variable parameter has no value resolved at runtime and no default provided.
* **Integration error at send time with no retry:** the response from the external API is larger than the response size limit (4 MB by default). Retries are not attempted when the failure is caused by response size.
* **Message discarded and MessageValidityExclusion event emitted:** processing fell behind and the queued message sat past its validity window (TTL).

**Examples:**

* Path variable in the Standard integration URL: `https://api.example.com/v1/products/{{productId}}`, with productId set in Path Parameter.

**Related pages:**

* To link a Browsing integration to a Standard integration's parameter: [Create Browsing integrations](/help/using/integrations/integrations-browsing.md)
* For integration troubleshooting: [Integrations troubleshooting FAQ](/help/using/integrations/vendor-integration-faq.md)

**Personas:**

* **marketer:** Can use Standard integrations to pull external data or content into Email, Mobile message, and Push for personalization. Can select the marketer-friendly Name of a header or query parameter when mapping values in campaigns. The page states that marketers may reference only exposed fields; tokens for other paths fail validation in the editor. Where: "Create Standard integrations".

**Onboarding:**

* **Level:** Beginner
* **First minimal step:** Navigate to the Configurations section in the left menu and select Manage from the Integrations card.
* **Success check:** After Send test connection, Journey Optimizer reports that the connection succeeded and the test returns a successful response.
* **Previous:** Enable browsing links an active Browsing integration, so its response fields can be mapped to variables: [Create Browsing integrations](/help/using/integrations/integrations-browsing.md)

+++

<!-- ai-section-version: 1 | source-hash: 835b5527 -->
