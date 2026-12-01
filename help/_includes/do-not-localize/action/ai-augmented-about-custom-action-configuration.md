---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to configure a custom action that connects journeys to a third-party system or REST API: its endpoint, method, headers and query parameters, authentication, transport security, and request and response payload parameters.

**Intents:**

* Create a custom action from Configurations in the ADMINISTRATION menu section, in the Actions section, with Manage and then Create Action.
* Define the endpoint of a custom action: the URL (static, or the static part of a URL that includes a dynamic path), the call Method, the headers and the query parameters.
* Configure the Authentication section of a custom action, including the `tokenInResponse` field and Certificate-Based Custom Authentication.
* Define the payload parameters of a custom action: an example Request payload, an example Response payload and, optionally, a failure response payload in the Error Response section.
* Set each payload parameter as a constant or a variable, select its type, and mark it as optional with the Is optional option.
* Choose an endpoint that can support the journey throughput and keep the custom action calls within the capping limits.

**Glossary:**

* **Custom action** *(product-specific)*: An additional action defined by technical users and made available to marketers, used to configure the connection of a journey to a third-party system that sends messages or that receives API calls from journeys (for example Epsilon, Slack, Adobe Developer or Firebase). Once configured, a custom action appears in the left palette of the journey, in the Action category.
* **Constant parameter** *(product-specific)*: A parameter whose value is defined in the action configuration pane by a technical persona. The value is always the same across journeys, does not vary, and the marketer cannot see it when using the custom action in the journey (for example an ID the third-party system expects).
* **Variable parameter** *(product-specific)*: A parameter whose value can vary. Marketers using the custom action in a journey pass the value they want or specify where to retrieve it (for example from the event or from Adobe Experience Platform). The field to the right of the constant/variable toggle is the label marketers see in the journey for this parameter.
* **Is optional** *(product-specific)*: The option at the end of a parameter line that marks the parameter as non-mandatory, so journey practitioners choose whether to fill it when authoring the custom action in a journey.
* **Allow NULL values** *(product-specific)*: The option in the Request section that keeps Null values in the external call.
* **Error Response** *(product-specific)*: The section, enabled by selecting Define a failure response payload, where you paste an example of the payload returned when the call fails. The same requirements (field types and format) apply as for the response payload.
* **`tokenInResponse`** *(product-specific)*: The field that specifies which token Journey Optimizer uses as the authentication credential when the endpoint returns both an `access_token` and an `id_token`: `"tokenInResponse": "json://access_token"` uses the access token (default for OAuth 2.0), and `"tokenInResponse": "json://id_token"` uses the ID token (common in OpenID Connect flows).
* **Mutual Transport Layer Security (mTLS)**: An end-to-end security method for mutual authentication that ensures that both parties sharing information are who they claim to be before data is shared. Compared to TLS, mTLS includes an additional step in which the server also asks for the client's certificate and verifies it.
* **Certificate-Based Custom Authentication** *(product-specific)*: The custom action authentication for enterprise APIs that enforce certificate-based identity verification, such as Microsoft Entra ID, enabled by setting `"subType": "certificateCredential"` in the custom authorization payload configured in the Authentication section. By default, Journey Optimizer uses Adobe's managed certificate to sign a JWT client assertion with `RS256` and automatically exchanges it for an access token; no client secret is required for this default option.

**Guardrails:**

* A custom action name accepts only alphanumeric characters and underscores, with a maximum length of 30 characters (hard limit).
* When a custom action is used in a journey, most parameters are read-only: only the Name, Description and URL fields and the Authentication section can be modified.
* Adobe addresses that are not public and IP addresses are not allowed in the URL. Only the default ports are allowed: 80 for http and 443 for https.
* The call Method can be POST, GET or PUT. The DELETE method is not supported; to update an existing resource, select the PUT method.
* The Content-Type and Charset header fields are set by default and cannot be deleted. Only the Content-Type header can be modified, and its value should respect the JSON format.
* Custom actions support JSON format only for request and response payloads.
* The Request section is optional and only available for the POST and PUT calling methods. The Response section is optional and available for all calling methods.
* Field names in the payload cannot contain a dot `.` character, nor start with a `$` character.
* Custom action parameters have an expected format (for example string or decimal), and you must be careful to respect these expected formats.
* Sending arrays of int, string, etc. with Null values within is not fully supported: for example, the array of integers `[1, null, 2, 3]` is sent as `[1, 2, 3]` even if the Allow NULL values option is checked, and if such an array is null, it is sent as an empty array.
* A throttling configuration cannot go below 200 TPS, and any endpoint targeted needs to support at least 200 TPS.
* A capping limit of 300,000 calls over one minute is defined for all custom actions (default). The default capping is performed per host and per sandbox: endpoints with the same host (for example `https://www.adobe.com/endpoint1` and `https://www.adobe.com/endpoint2`) share the same capping configuration, and one endpoint reaching the limit has an impact on the other. The default 300,000 calls per minute limit applies at the domain level (for example example.com). You can override this setting by defining a greater capping or throttling limit through the Capping/Throttling APIs.
* For endpoints with response times less than 0.75 seconds, the 300,000 calls per minute cap is enforced as a sliding window per sandbox and per endpoint. For endpoints with response times greater than 0.75 seconds, a separate limit of 150,000 calls per 30 seconds applies, also as a sliding window.
* When an endpoint has a response time greater than 0.75 seconds, its custom action calls are routed through a dedicated slow custom action service instead of the default service.

**Terminology:**

* Canonical name: Mutual Transport Layer Security — Acronym: mTLS — variants: Mutual TLS
* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Platform

**FAQ:**

* **Can I edit a custom action that is already used in a journey?** Most parameters are read-only. You can only modify the Name, Description and URL fields and the Authentication section. If the journey is in draft status, you can still add header or query parameter fields; if you do not want the journey to be affected by configuration changes, duplicate the custom action and add the fields to the new custom action.
* **How do I configure a URL that includes a dynamic path?** Enter only the static part of the URL in the URL field (the scheme, the host, the port, and, optionally, a static part of the path, for example `https://xxx.yyy.com/somethingstatic/`). You specify the dynamic path when adding the custom action to a journey.
* **Do custom actions follow redirects?** Yes. Custom actions automatically follow HTTP 302 redirects on a per-request basis.
* **Which TLS version do custom actions use?** Adobe Journey Optimizer supports TLS 1.3 by default for custom actions. If a client also supports TLS 1.3, communication is conducted over TLS 1.3; otherwise, the TLS negotiation process may fall back to TLS 1.2.
* **Do I need to configure anything to use mTLS?** No. There is no additional configuration required in the custom action or journey to activate mTLS; it occurs automatically when an mTLS-enabled endpoint is detected.
* **What happens to optional parameters that a journey practitioner does not fill in?** If you configure optional parameters while allowing Null values, parameters not filled in by a journey practitioner are sent as Null.

**Troubleshooting:**

* **Outbound connections from Journey Optimizer to your service fail with a certificate mismatch error:** Adobe periodically rotates the mTLS client certificate used for custom action connections, and your endpoint's trust store must be updated to accept a new certificate. Adobe does not currently send proactive notifications when a certificate is rotated; it is your responsibility to monitor for certificate updates and keep your trust store current. To avoid disruption, regularly check the Adobe Public Certificate API for updated certificates associated with your services, configure your endpoint to accept overlapping certificates (both the old and new certificate simultaneously), and base trust validation on the certificate chain up to the Root CA (DigiCert) rather than pinning to a specific leaf certificate fingerprint.
* **Capping errors occur although the call rate appears below 300k/min:** The 300,000 calls per minute cap is enforced as a sliding window that can begin at any millisecond, so capping errors may occur even if the rate appears below 300k/min when aligned to clock minutes.

**Examples:**

* `client_secret_jwt` with Certificate-Based Custom Authentication: for identity providers that accept `client_secret_jwt`, set the optional `alg` payload field (`HS256`, `HS384`, or `HS512`) and add your OAuth `client_secret` to `body.bodyParams`. Journey Optimizer uses the secret to sign the assertion without sending it in the token request, and no Adobe certificate registration is required. Any other `alg` value, including lowercase, is rejected when the authentication is tested or executed. Omitting `alg` or setting it to `RS256` preserves the existing RSA flow. HMAC-signed JWT authentication is available in Limited Availability.

**Best practices:**

* For security reasons, Adobe strongly recommends that you use the HTTPS scheme for the custom action URL (recommendation).
* When choosing an endpoint to target using a custom action, be sure that the endpoint can support the journey throughput, using configurations from the Throttling API or Capping API to limit it, and that the endpoint has a response time as low as possible: depending on your expected throughput, a high response time could impact the actual throughput.
* You should not target public endpoints with custom actions: without proper capping or throttling, there is a risk of sending too many calls to a public endpoint that may not support such volume; profile data can be sent through custom actions, so targeting a public endpoint could lead to inadvertently sharing personal information externally; and you have no control over the data being returned by public endpoints: if an endpoint changes its API or starts sending incorrect information, those are made available in communications sent, with potential negative impacts.
* To request a capping increase, consult Adobe Support with usage evidence, confirm your endpoint's throughput, and provide details of your expected call volume and endpoint capacity. Adobe may customize capping if capacity testing demonstrates the endpoint can handle higher throughput.
* To avoid capping errors, consider restructuring journeys or implementing wait activities to stagger outbound calls.

**Related pages:**

* To see where configured custom actions appear in journeys: [Get started with journey activities](/help/using/building-journeys/about-journey-activities.md)
* To configure the custom action Authentication section, including HMAC configuration requirements and the certificate-based payload structure: [Learn more about custom authentication](/help/using/datasource/external-data-sources.md)
* For the limitations of custom actions: [Journey Optimizer guardrails and limitations](/help/using/start/guardrails.md)
* For collection limitations and passing collections in custom action parameters: [Pass collections into custom action parameters](/help/using/building-journeys/collections.md)
* To leverage API call responses and the failure response payload in journeys: [response payloads](/help/using/action/action-response.md)
* For slow endpoints and overriding the capping with the Capping/Throttling APIs: [custom action service](/help/using/configuration/external-systems.md)
* To limit the throughput sent to an endpoint: [Throttling API](/help/using/configuration/throttling.md)
* To limit the throughput sent to an endpoint: [Capping API](/help/using/configuration/capping.md)
* For journey processing rates: [Profile entry management](/help/using/building-journeys/entry-management.md)
* To apply data governance and consent policies to custom actions, to prevent specific fields from being exported to third-party systems or exclude customers who have not consented to receive email, push or mobile communication: [Data governance](/help/using/action/action-privacy.md)
* To specify the dynamic path and variable parameters when adding the custom action to a journey: [Use custom actions](/help/using/building-journeys/using-custom-actions.md)
* To learn what a custom action is: [Get started with custom actions](/help/using/action/action.md)
* To troubleshoot a custom action: [Custom action troubleshooting](/help/using/action/troubleshoot-custom-action.md)

**Personas:**

* **developer:** Can paste an example JSON payload in the Request section for the POST and PUT calling methods. Can paste an example payload in the Response section for all calling methods. Can select each parameter type, for example string or integer, and define it as a constant or a variable parameter. The page states that field names in the payload cannot contain a dot `.` character, nor start with a `$` character. Where: "Define the payload parameters".
* **admin:** Can create a custom action from Configurations in the ADMINISTRATION menu section, with Manage and then Create Action in the Actions section. Can enter a name for the action and configure its Authentication section. The page states that only alphanumeric characters and underscores are allowed in the name, with a maximum length of 30 characters. Where: "Configuration steps".

**Onboarding:**

* **Level:** Experienced
* **First minimal step:** In the ADMINISTRATION menu section, select Configurations, then select Manage in the Actions section and select Create Action.
* **Success check:** Once configured, the custom action appears in the left palette of your journey, in the Action category.

+++

<!-- ai-section-version: 1 | source-hash: fff7fe9a -->
