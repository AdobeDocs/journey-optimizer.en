---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to configure a custom action that connects journeys to a third-party REST API: endpoint, authentication, transport security and payload parameters.

**Intents:**

* Create a custom action from Configurations > Actions > Manage > Create Action in the ADMINISTRATION menu section.
* Define the Endpoint Configuration parameters: URL, Method, Headers and Query parameters.
* Configure the Authentication section, including Certificate-Based Custom Authentication.
* Define the Request, Response and Error Response payloads and their constant or variable parameters.
* Understand the capping and throttling limits that apply to the endpoints targeted by custom actions.
* Apply data governance and consent policies to custom actions.
* Use typed JSON samples and map variable parameters, collections, and Journey Properties in a journey

**Glossary:**

* **Custom action** *(product-specific)*: an additional action defined by technical users and made available to marketers. Once configured, it appears in the left palette of the journey, in the Action category.
* **Endpoint Configuration** *(product-specific)*: the set of parameters that define the external service: URL, Method, Headers and Query parameters.
* **Constant parameter** *(product-specific)*: a parameter whose value is defined in the action configuration pane by a technical persona. It is always the same across journeys and the marketer cannot see it.
* **Variable parameter** *(product-specific)*: a parameter whose value can vary. Marketers pass the value they want or specify where to retrieve it, for example from the event or from Adobe Experience Platform.
* **Is optional** *(product-specific)*: an option at the end of a parameter line that marks the parameter as non-mandatory, so journey practitioners choose to fill it or not.
* **Allow NULL values** *(product-specific)*: an option of the Request section that keeps Null values in the external call.
* **Define a failure response payload** *(product-specific)*: an option that enables the Error Response section, where you paste an example of the payload returned when the call fails.
* **Used in** *(product-specific)*: the field that displays the number of journeys that use the action. The View journeys button displays the list of these journeys.
* **Certificate-Based Custom Authentication** *(product-specific)*: an authentication option for enterprise APIs that enforce certificate-based identity verification, such as Microsoft Entra ID. It is enabled with `"subType": "certificateCredential"` in the custom authorization payload.
* **mTLS (Mutual Transport Layer Security)**: an end-to-end security method for mutual authentication in which the server also asks for the client's certificate and verifies it.

**Guardrails:**

* Action name: only alphanumeric characters and underscores are allowed. The maximum length is 30 characters (hard limit).
* When a custom action is used in a journey, most parameters are read-only. You can only modify the Name, Description, URL fields and the Authentication section.
* Custom actions support JSON format only when using request or response payloads.
* Custom action parameters have an expected format (for example string or decimal). You must be careful to respect these expected formats.
* Adobe addresses that are not public and IP addresses are not allowed in the URL.
* Only the default ports are allowed: 80 for http and 443 for https.
* Method: POST, GET or PUT. The DELETE method is not supported.
* The Content-Type and Charset header fields are set by default and cannot be deleted. Only the Content-Type header can be modified.
* After the custom action is added to a journey, you can still add header or query parameters fields if the journey is in draft status.
* The Request field is optional and only available for POST and PUT calling methods. The Response field is optional and available for all calling methods.
* Field names in the payload cannot contain a dot `.` character, nor start with a `$` character.
* Allow NULL values: sending arrays of int, string, etc. with Null values within is not fully supported. For example, `[1, null, 2, 3]` is sent as `[1, 2, 3]` even if this option is checked. If such an array is null, it is sent as an empty array.
* If you configure optional parameters while allowing Null values, parameters not filled in by a journey practitioner are sent as Null.
* A throttling configuration cannot go below 200 TPS (hard limit). Any endpoint targeted will need to support at least 200 TPS.
* A capping limit of 300,000 calls over one minute is defined for all custom actions (default). The default capping is performed per host and per sandbox.
* The 300,000 calls per minute cap is enforced as a sliding window per sandbox and per endpoint for endpoints with response times less than 0.75 seconds.
* For endpoints with response times greater than 0.75 seconds, a separate limit of 150,000 calls per 30 seconds applies, also as a sliding window.
* When an endpoint has a response time greater than 0.75 seconds, its custom action calls are routed through a dedicated slow custom action service instead of the default service.
* The default 300,000 calls per minute limit applies at the domain level. You can override it by defining a greater capping or throttling limit through the Capping/Throttling APIs.
* If you require a higher limit, consult Adobe Support with usage evidence, confirm your endpoint's throughput, and provide details of your expected call volume and endpoint capacity. Adobe may customize capping if capacity testing demonstrates that the endpoint can handle higher throughput.
* Adobe periodically rotates the mTLS client certificate used for custom action connections. Your endpoint's trust store must be updated to accept a new certificate.
* Adobe does not currently send proactive notifications when a certificate is rotated. It is your responsibility to monitor for certificate updates and keep your trust store current.
* HMAC-signed JWT authentication is available in Limited Availability. For identity providers that accept `client_secret_jwt`, set the optional `alg` payload field to `HS256`, `HS384` or `HS512`. Any other value, including lowercase, is rejected when the authentication is tested or executed.
* Omitting `alg` or setting it to `RS256` preserves the existing RSA flow.
* JSON samples define payload structure and field types; expression placeholders in sample JSON are not evaluated automatically. Variable parameters are mapped in the journey.
* Unfilled optional parameters are sent as Null when [!UICONTROL Allow NULL values] is enabled. Null entries in simple arrays are removed even when this option is enabled, and a null simple array is sent as an empty array.
* In an object collection, the first sample object defines the fields. Setting the collection to [!UICONTROL Variable] also sets its object fields to variables.

**Prerequisites and permissions:**

* HMAC-signed JWT authentication: add your OAuth `client_secret` to `body.bodyParams`. No Adobe certificate registration is required.

**Terminology:**

* Canonical name: Custom action — variants: custom actions.
* Canonical name: Mutual Transport Layer Security — Acronym: mTLS — variants: Mutual TLS.
* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer.
* Canonical name: Adobe Experience Platform — Acronym: AEP.
* Do not confuse: "Constant" ≠ "Variable". A Constant value is set in the action configuration pane and is not visible to the marketer; a Variable value is passed or mapped by the marketer in the journey.
* Do not confuse: "Response" ≠ "Error Response". Response holds an example of the payload returned when the call succeeds; Error Response holds an example of the payload returned when the call fails.
* Do not confuse: `"tokenInResponse": "json://access_token"` (the access token, default for OAuth 2.0) ≠ `"tokenInResponse": "json://id_token"` (the ID token, common in OpenID Connect flows).
* Do not confuse: the default Certificate-Based Custom Authentication flow, which signs a JWT client assertion with `RS256` using Adobe's managed certificate and requires no client secret, ≠ HMAC-signed JWT authentication with `HS256`, `HS384` or `HS512`, which uses your OAuth `client_secret`.
* Do not confuse: TLS ≠ mTLS. mTLS includes an additional step in which the server also asks for the client's certificate and verifies it.
* Do not confuse: Sample JSON values (define structure and field types) ≠ journey mappings (supply runtime values for variable parameters)

**FAQ:**

* **Where do I create a custom action?** In the ADMINISTRATION menu section, select Configurations, then select Manage in the Actions section and select Create Action.
* **Which fields can I change once the custom action is used in a journey?** Only the Name, Description, URL fields and the Authentication section. Most other parameters are read-only.
* **How do I use a URL with a dynamic path?** Enter only the static part of the URL: the scheme, the host, the port and, optionally, a static part of the path. You specify the dynamic path when adding the custom action to a journey.
* **Do I need to configure anything to use mTLS?** No. There is no additional configuration required in the custom action or journey; mTLS occurs automatically when an mTLS-enabled endpoint is detected.
* **What is the capping limit for custom actions?** A capping limit of 300,000 calls over one minute is defined for all custom actions, performed per host and per sandbox by default.
* **Does a custom action follow redirects?** Yes. Custom actions automatically follow HTTP 302 redirects on a per-request basis.
* **How do I include journey metadata in a custom action?** Set the metadata parameters to [!UICONTROL Variable] and select the [!UICONTROL Journey Properties] fields in the journey. The examples map journeyUID, journeyVersionName, instanceUID, currentNodeId, and sandboxName.

**Troubleshooting:**

* **Capping errors while the rate appears below 300k/min:** the sliding window can begin at any millisecond, so capping errors may occur even if the rate appears below 300k/min when aligned to clock minutes.
* **One endpoint is affected when another endpoint reaches the limit:** endpoints with the same host share the same capping configuration, so one endpoint reaching the limit has an impact on the other endpoint.
* **Certificate mismatch error:** outbound connections from Journey Optimizer to your service fail when the endpoint's trust store is not updated to accept a new mTLS client certificate.

**Examples:**

* Systems that you can connect with custom actions: Epsilon, Slack, Adobe Developer, Firebase.
* Static part of a URL with a dynamic path: `https://xxx.yyy.com/somethingstatic/`.
* Shared host capping: on a sandbox, `https://www.adobe.com/endpoint1` and `https://www.adobe.com/endpoint2` share the same capping configuration under the adobe.com host.
* Constant parameter: an ID the third-party system expects.

**Best practices:**

* For security reasons, it is strongly recommended to use the HTTPS scheme for the URL.
* Be sure that the endpoint can support the journey's throughput, using configurations from the Throttling API or Capping API to limit it.
* Be sure that the endpoint has a response time as low as possible. Depending on your expected throughput, a high response time could impact the actual throughput.
* Consider restructuring journeys or implementing wait activities to stagger outbound calls and avoid capping errors.
* You should not target public endpoints with custom actions: there is a risk of sending too many calls, of inadvertently sharing personal information externally, and of receiving incorrect data you have no control over.
* If you do not want a journey to be affected by configuration changes, duplicate the custom action and add the fields to the new custom action.
* mTLS certificate rotation: regularly check the Adobe Public Certificate API for updated certificates and configure your endpoint to accept overlapping certificates (old and new simultaneously).
* mTLS trust validation should be based on the certificate chain up to the Root CA (DigiCert) rather than pinning to a specific leaf certificate fingerprint.

**Related pages:**

* To learn what a custom action is and how it connects to third-party systems: [Get started with custom actions](/help/using/action/action.md)
* To add a custom action to a journey and specify dynamic paths and variables: [Use custom actions](/help/using/building-journeys/using-custom-actions.md)
* To troubleshoot a custom action: [Custom action troubleshooting](/help/using/action/troubleshoot-custom-action.md)
* To pass a collection in custom action parameters and check collection limitations: [Pass collections into custom action parameters](/help/using/building-journeys/collections.md)
* To configure the Authentication section, which is the same as for data sources: [Learn more about custom authentication](/help/using/datasource/external-data-sources.md)
* To leverage API call responses and the failure response payload in journeys: [response payloads](/help/using/action/action-response.md)
* To limit an endpoint's throughput: [Throttling API](/help/using/configuration/throttling.md)
* To limit an endpoint's calls: [Capping API](/help/using/configuration/capping.md)
* To learn more about slow endpoints and the slow service: [custom action service](/help/using/configuration/external-systems.md)
* To prevent fields from being exported or exclude customers who have not consented: [Data governance](/help/using/action/action-privacy.md)

**Personas:**

* **developer:** Can paste example JSON payloads in the Request, Response and Error Response sections, select each parameter type and define it as constant or variable. The page states that field names in the payload cannot contain a dot `.` character, nor start with a `$` character. Where: "Define the payload parameters".
* **admin:** Can create a custom action in the ADMINISTRATION menu section, then define its name, Endpoint Configuration parameters, Authentication section and Action parameters. The page states that only alphanumeric characters and underscores are allowed in the action name, with a maximum length of 30 characters. Where: "Configuration steps".

**Onboarding:**

* **Level:** Experienced
* **First minimal step:** In the ADMINISTRATION menu section, select Configurations, then select Manage in the Actions section and select Create Action.
* **Success check:** The custom action is configured and ready to be used in your journeys. It appears in the left palette of your journey, in the Action category.
* **Previous:** To learn what a custom action is and how it helps you connect to your third-party systems: [Get started with custom actions](/help/using/action/action.md)
* **Next:** To use the custom action in your journeys and specify the dynamic path of the URL or the variable parameters: [Use custom actions](/help/using/building-journeys/using-custom-actions.md); To troubleshoot a custom action: [Custom action troubleshooting](/help/using/action/troubleshoot-custom-action.md)

+++

<!-- ai-section-version: 1 | source-hash: 2dd79fea -->
