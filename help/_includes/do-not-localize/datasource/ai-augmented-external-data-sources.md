---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** External data sources define a connection to third-party REST APIs, with an authentication mode and field groups, so that the data they return can be used in journeys, for example in conditions or to personalize an email.

**Intents:**

* Create an external data source from the list of data sources with Create Data Source, and enter its name, an optional description and the URL of the external service.
* Configure the authentication of an external data source: No authentication, Basic, Custom or API key.
* Add a field group for each API parameter set, with its Method, Dynamic Values, Response Payload and, for the POST method, Sent Payload.
* Configure the custom authentication mode: the endpoint that generates the access token, the way the access token is injected in the HTTP request, and the cache duration of the token.
* Configure certificate-based custom authentication with the default RS256 option or with HMAC signing.

**Glossary:**

* **External data source** *(product-specific)*: A connection to third-party systems, for example a hotel booking system used to check if the person has registered a room.
* **Field group** *(product-specific)*: Added for each API parameter set of the external service with Add a New Field Group. Its settings are Used in, Method, Dynamic Values, Response Payload and, for the POST method, Sent Payload. In the weather example, one field group is created for each parameter set (city and long/lat).
* **Used in**: Displays the number of journeys that use a field group. The View journeys icon displays the list of journeys using this field group.
* **Dynamic Values**: The parameters of a field group, separated by a comma. Since the parameter values depend on the execution context, they are defined in the journeys.
* **Response Payload**: An example of the payload returned by the call, pasted in the Payload field. Each time the API is called, the system retrieves all the fields included in the payload example. Paste a new payload changes the payload currently passed.
* **Sent Payload**: The payload sent to the third-party system. It is only available if you select the POST method.
* **Basic authentication mode**: An authentication mode that requires a username and a password. When the authentication call is performed, the `<username>:<password>` string, encoded in base64, is added in the Authentication header.
* **Custom authentication mode** *(product-specific)*: An authentication mode used for complex authentication, frequently used to call API wrapping protocols such as OAuth2, to retrieve an access token to be injected in the real HTTP request for the action. The action execution is a two-step process: call the endpoint to generate the access token, then call the REST API by injecting the access token.
* **authorizationType**: Defines how the generated access token is injected in the HTTP call for the action. Values: `bearer` (in the Authorization header, as `Authorization: Bearer <access token>`), `header` (as a header whose name is defined by `tokenTarget`) and `queryParam` (as a query parameter whose name is defined by `tokenTarget`).
* **tokenInResponse**: Indicates how to extract the access token from the authentication call: `response` (the HTTP response is the access token) or a JSON selector in the format `json://<path to the access token property>`.
* **cacheDuration**: The parameter of the custom authentication payload that specifies the retention duration of the generated token in the cache, with an optional `expiryInResponse` (a JSON selector in the format `json://<field path to expiry>`) or an optional `duration` (an integer value), and a `timeUnit`.
* **Certificate-based custom authentication** *(product-specific)*: A custom authentication configured by adding `"subType": "certificateCredential"` to the custom authorization payload, for enterprise APIs that enforce certificate-based identity verification, such as Microsoft Entra ID. By default, Journey Optimizer uses Adobe's managed certificate to sign a JWT client assertion with `RS256` and exchange it for an access token; no client secret is required for this default RS256 option. When `subType` is absent, behavior is identical to standard custom authentication and existing configurations are not affected.
* **aud**: The audience value included in the JWT client assertion. For Microsoft Entra ID, it is the same as the `endpoint` URL, but it must always be explicitly set.
* **alg**: The optional JWT signing algorithm of certificate-based custom authentication. `RS256` is the default. It is configured in the custom authorization payload; there is no separate UI control for the signing algorithm.
* **JWT client assertion**: The assertion that Journey Optimizer generates and signs, as defined in RFC 7523. You do not author it. The `client_assertion` and `client_assertion_type` fields are automatically injected by the platform at runtime, immediately before the token endpoint call. For RS256, `exp` is `iat` + 600 seconds (10 minutes); for HMAC, `exp` is `iat` + 300 seconds (5 minutes). Each assertion uses a unique `jti`, which makes it replay-attack safe.
* **Adobe certificate**: For the default RS256 option, the certificate issued by DigiCert (public CA) and managed by Adobe, with its associated private key. You never upload or enter a certificate.
* **HMAC-signed JWT client assertions**: Certificate-based custom authentication with `alg` set to `HS256`, `HS384` or `HS512`. Journey Optimizer uses your OAuth `client_secret` as the signing key. The HMAC JWT uses `typ: JWT` and the selected `alg`, without `x5t`. HMAC-signed JWT authentication is available in Limited Availability.

**Guardrails:**

* REST APIs using POST or GET and returning JSON are supported. The supported authentication modes are no authentication, API key, basic and custom.
* Data source name: only alphanumeric characters and underscores are allowed; maximum length of 30 characters (hard limit).
* Field group name: only alphanumeric characters and underscores are allowed; maximum length of 30 characters (hard limit).
* The URL of the external service cannot use Adobe addresses that are not publicly available, nor IP addresses.
* For a POST call, the parameters listed in Dynamic Values must also be specified with the exact same syntax in the body of the sent payload.
* Encode64 is the only function available in the authentication payload.
* The `tokenInResponse` JSON selector assumes that the response is a JSON; other formats such as XML are not supported.
* In the custom authentication payload, `body` is mandatory if the method is POST, and `tokenTarget` is mandatory if `authorizationType` is `header` or `queryParam`. In `cacheDuration`, `expiryInResponse` and `duration` are mutually exclusive.
* The cache duration of the authentication token is 1 hour (default). It can be adapted in the custom authentication payload.
* The authentication token is cached per journey: if two journeys are using the same custom action, each journey has its own token cached, and that token is not shared between those journeys. Authentication token retention is cached in services, with no persistence: if a service is restarted, it starts with a clean cache.
* Certificate-based custom authentication adds two mandatory fields to the standard `customAuthorization` schema: `subType` and `aud`.
* `alg` supported values: `RS256`, `HS256`, `HS384` and `HS512`. Any other value, including lowercase, is rejected when the authentication is tested or executed.
* Certificate-based custom authentication token endpoint URL: must be HTTPS. Avoid URLs containing `?`, which is a sign the authorization endpoint was pasted instead of the token endpoint.
* Certificate-based custom authentication `method`: must be `POST`.
* Certificate-based custom authentication `client_id`: must not be blank and must have no leading or trailing whitespace. A blank value produces a valid-looking JWT that the Identity Provider will reject with an opaque error.
* Certificate-based custom authentication `scope`: expressed as a single space-separated string in `bodyParams`; maximum 1000 characters total (hard limit).
* Adobe certificate rotation (RS256): Adobe automatically rotates the certificate 60 days before expiry (certificate lifetime: 13 months). The previous certificate remains valid until 30 days before expiry. Customers are not currently notified of rotation, so you must periodically call the mTLS Public Certificate API to check the `expiryDate` and update the registered certificate in your IDP before the old certificate is revoked 30 days before expiry.
* HMAC: in addition to the fields required for RS256 (`"subType": "certificateCredential"`, an explicit `aud`, `"method": "POST"`, `"bodyType": "form"` and `client_id` in `body.bodyParams`), add `client_secret` to `body.bodyParams`.
* HMAC minimum `client_secret` length, measured in UTF-8 bytes, not characters: 32 bytes for HS256, 48 bytes for HS384, 64 bytes for HS512.

**Prerequisites and permissions:**

* RS256 certificate-based custom authentication: before using the custom action in a live journey with RS256, you must register Adobe's leaf certificate in your Identity Provider. To retrieve it, call the mTLS Public Certificate API, find the entry where `certCommonName` is `ajo-journeys.aep-mtls.adobe.com` and register its `publicCertificate` value, not the intermediate or root CA certificates.
* HMAC signing: your identity provider must accept `client_secret_jwt` with the same secret and algorithm.

**Applicability:**

* The Adobe certificate requirements apply to the default RS256 option. They do not apply to HMAC signing, which does not require Adobe certificate registration.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Platform
* Canonical name: Identity Provider — Acronym: IDP — variants: identity provider
* Canonical name: OAuth 2.0 — variants: OAuth2
* Do not confuse: "external data source" ≠ "built-in Adobe Experience Platform data source". As opposed to the built-in Adobe Experience Platform data source, you can create as many external data sources as you need.
* Do not confuse: "RS256" (signed with Adobe's managed private key, verified with Adobe's registered public certificate) ≠ "HMAC signing" (signed with your OAuth `client_secret`).

**FAQ:**

* **Should I use a data source or a custom action for external data?** As the responses are now supported, you should use custom actions instead of data sources for external data sources use-cases. Custom Actions without Data Lake persistence are the right choice when the data is only useful inside the journey and the external system is accessible via an API endpoint.
* **How are parameters passed in a GET call and in a POST call?** In a GET call, you enter the parameters in the Dynamic Values field and they are automatically added at the end of the call. In a POST call, you list the parameters in the Dynamic Values field and also specify them in the body of the sent payload, for example `{"id":{"param":"identifier"}}`.
* **How do I check that the custom authentication payload is correctly configured?** Use the Click to check the authentication button. When the test is successful, the button turns green.
* **How long is the custom authentication token cached?** The cache duration by default is 1 hour. You can change it with the `cacheDuration` parameter of the custom authentication payload, in milliseconds, seconds, minutes, hours, days, months or years. Cache duration helps to avoid too many calls to the authentication endpoints.
* **Does certificate-based custom authentication require a client secret?** No client secret is required for the default RS256 option. With HMAC signing, Journey Optimizer uses your OAuth `client_secret` as the signing key and does not send `client_secret` to the token endpoint; it sends the other authored `bodyParams` and automatically adds `client_assertion_type=urn:ietf:params:oauth:client-assertion-type:jwt-bearer` and `client_assertion`.
* **Are nested JSON objects supported in custom authentication?** Yes. When configuring custom authentication for a custom action, nested JSON objects (for example, sub-objects within `bodyParams`) are supported.
* **How are secrets protected?** Adobe Journey Optimizer automatically encrypts secrets defined in custom actions. Each organization's encryption keys are managed in a dedicated vault tied to their organization. When credentials are displayed in the interface, they are masked by default.

**Examples:**

* Weather API data source: the calls `https://api.adobeweather.org/weather?city=London,uk&appid=1234` and `https://api.adobeweather.org/weather?lat=35&lon=139&appid=1234` are composed of a main URL (`https://api.adobeweather.org/weather`), two parameter sets ("city" for the city and "lat/long" for the latitude and longitude) and the API key (appid).
* API key authentication for the weather example: Type "API key", Name "appid" (the API key parameter name), Value "1234" (the value of the API key), Location "Query parameter" (the API key is located in the URL).
* Field group for the "long/lat" parameter set: Method GET, Dynamic Values "long,lat", and a Response Payload example found on a weather API website.
* Use in a journey: if the temperature is above 30°C, you can decide to send a specific communication.
* Header authentication type: `authorizationType` set to `header` with `tokenTarget` set to `x-auth-token`, `tokenInResponse` set to `json://token` and `cacheDuration` with `expiryInResponse` set to `json://expiryDuration` and `timeUnit` set to `minutes`.
* Certificate credential authentication type for Microsoft Entra ID and for Okta: `"subType": "certificateCredential"`, `authorizationType` set to `bearer`, `aud` set to the same URL as the token `endpoint`, method POST, `bodyType` set to `form` with `client_id`, `grant_type` set to `client_credentials` and `scope`, and `tokenInResponse` set to `json://access_token`.

**Best practices:**

* Recommendation: leave at least a one-minute buffer between the external API's token expiration period and your Journey Optimizer `cacheDuration` setting, especially under heavy workloads, to avoid expiration mismatches and 401 errors.
* Recommendation: use HTTPS for the URL of the external service, for security reasons (strongly recommended).

**Related pages:**

* For the guardrails when working with external systems: [Integrate Journey Optimizer with external systems](/help/using/configuration/external-systems.md)
* For more information on responses: [custom action responses](/help/using/action/action-response.md)
* For a comparison of all data access options: [Choose your data access strategy](/help/using/datasource/about-data-sources.md#data-access-strategy)
* For the expressions that define Dynamic Values parameter values in journeys: [Learn more about expressions](/help/using/building-journeys/expression/expressionadvanced.md)

**Personas:**

* **developer:** Can write the custom authentication payload with `endpoint`, `method`, `headers`, `body`, `tokenInResponse`, `cacheDuration`, `authorizationType` and `tokenTarget`. Can set `authorizationType` to `bearer`, `header` or `queryParam`. The page states that Encode64 is the only function available in the authentication payload. Where: "Custom authentication mode".
* **admin:** Can create an external data source with a name, an optional description and the URL of the external service. Can configure the authentication as No authentication, Basic, Custom or API key. The page states that the name allows only alphanumeric characters and underscores, with a maximum length of 30 characters. Where: "Create and configure an external data source".

**Onboarding:**

* **Level:** Intermediate, Experienced
* **First minimal step:** From the list of data sources, select Create Data Source to create a new external data source.
* **Success check:** Once your changes are saved, the data source is configured and ready to be used in your journeys.

+++

<!-- ai-section-version: 1 | source-hash: 274cf591 -->
