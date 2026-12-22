---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to create and configure an external data source in Journey Optimizer to connect to a third-party REST API, define its field groups, and set up its authentication, including the custom authentication mode with certificate-based (RS256) and HMAC-signed JWT client assertions.

**Intents:**

* Create an external data source that connects to a third-party system, with a name, an optional description, and the URL of the external service.
* Choose the authentication mode for the external service: No authentication, Basic, Custom, or API key.
* Add field groups with a method, dynamic values, and a response payload, and pass parameters in GET or POST calls.
* Configure the custom authentication mode to retrieve an access token and inject it in the HTTP request, and set the token cache duration.
* Configure certificate-based custom authentication with Adobe's managed certificate (RS256) for enterprise APIs such as Microsoft Entra ID or Okta.
* Configure HMAC-signed JWT client assertions with your OAuth client secret.

**Glossary:**

* **External data source** *(product-specific)*: A connection to a third-party system, for example a hotel booking system used to check if the person has registered a room. Once saved, it is ready to be used in your journeys, for example in your conditions or to personalize an email.
* **Basic authentication**: Requires a username and a password. When the authentication call is performed, the `<username>:<password>` string, encoded in base64, is added in the Authentication header.
* **API key authentication**: Defined by a Type ("API key"), a Name (the API key parameter name), a Value (the value of the API key), and a Location (for example "Query parameter", when the API key is located in the URL).
* **Secrets**: Adobe Journey Optimizer automatically encrypts secrets defined in custom actions. Each organization's encryption keys are securely managed in a dedicated vault tied to the organization. When credentials are displayed in the interface, they are masked by default.
* **Field group** *(product-specific)*: Added with Add a New Field Group, one for each API parameter set. In the weather example, one field group is created for each parameter set (city and long/lat).
* **Used in**: Displays the number of journeys that use a field group. The View journeys icon displays the list of journeys using this field group.
* **Method**: The POST or GET method of the field group.
* **Dynamic Values**: The parameters, separated by a comma, whose values depend on the execution context and are defined in the journeys. For a GET call, they are automatically added at the end of the call. For a POST call, they must also be specified with the exact same syntax in the body of the sent payload, as "param": "name of your parameter".
* **Response Payload**: An example of the payload returned by the call, pasted in the Payload field. Verify that the field types are correct. Each time the API is called, the system retrieves all the fields included in the payload example. Paste a new payload changes the payload currently passed.
* **Sent Payload**: The payload sent to the third-party system. It is only available if you select the POST method.
* **Custom authentication mode** *(product-specific)*: Used for complex authentication, frequently to call API wrapping protocols such as OAuth2, to retrieve an access token to be injected in the real HTTP request for the action. The action execution is a two-step process: call the endpoint to generate the access token, then call the REST API by injecting the access token. The Click to check the authentication button controls if the custom authentication payload is correctly configured; when the test is successful, the button turns green.
* **`endpoint`, method, `headers`, `body`**: The definition of the endpoint called to generate the access token: its URL, the HTTP method (`GET` or `POST`), key-value pairs injected as headers if required, and the body of the call if the method is POST.
* **`bodyType`**: The format and encoding of the authentication call body. `form`: content type application/x-www-form-urlencoded (charset UTF-8), key-value pairs serialized as `key1=value1&key2=value2&...`. `json`: content type application/json (charset UTF-8), key-value pairs serialized as a json object.
* **`authorizationType`**: How the generated access token is injected in the HTTP call for the action. `bearer`: in the Authorization header, as `Authorization: Bearer <access token>`. `header`: as a header named by `tokenTarget`. `queryParam`: as a query param named by `tokenTarget`; for instance, if `tokenTarget` is `myQueryParam`, the URL of the action call is `<url>?myQueryParam=<access token>`.
* **`tokenTarget`**: The name of the header or queryParam. Optional, mandatory if `authorizationType` is `header` or `queryParam`.
* **`tokenInResponse`**: How to extract the access token from the authentication call: `response` (the HTTP response is the access token) or a json selector in the format `json://<path to the access token property>`, for example `json://access_token`.
* **`cacheDuration`**: The retention duration of the generated token in the cache. It uses either `expiryInResponse` (a json selector) or `duration` (an integer value), which are mutually exclusive, and a `timeUnit` (milliseconds, seconds, minutes, hours, days, months, years).
* **Certificate-based custom authentication** *(product-specific)*: For enterprise APIs that enforce certificate-based identity verification, such as Microsoft Entra ID. Activated by adding `"subType": "certificateCredential"` to the custom authorization payload. By default, Journey Optimizer uses Adobe's managed certificate to sign a JWT client assertion with `RS256` and exchange it for an access token; no client secret is required for this default RS256 option. It implements OAuth 2.0 client credentials with a JWT client assertion, as defined in RFC 7523. All other fields (`endpoint`, `method`, body params, `tokenInResponse`) remain unchanged. When `subType` is absent, behavior is identical to standard custom authentication; existing configurations are not affected.
* **`subType`**: Set to `"certificateCredential"` to activate certificate-based authentication.
* **`aud`**: The audience value included in the JWT client assertion. For Microsoft Entra ID, this is the same as the `endpoint` URL, but it must always be explicitly set.
* **`alg`** (optional): The JWT signing algorithm. Supported values are `RS256` (default), `HS256`, `HS384`, and `HS512`. When `alg` is absent or set to `RS256`, the existing RSA flow runs unchanged. It is configured in the custom authorization payload; there is no separate UI control for the signing algorithm.
* **JWT client assertion**: Generated and signed by Journey Optimizer; you do not author it. Its structure is given so your Identity Provider team can validate the claims. For RS256, the header contains `alg` and `x5t` (the base64url SHA-1 thumbprint of Adobe's leaf certificate), and the payload contains `iss` and `sub` (`<client_id>`), `aud`, `iat`, `exp` (`iat` + 600 seconds, 10 minutes, consistent with Okta and Entra ID requirements), and a unique `jti` per request, which makes it replay-attack safe. For HMAC, the JWT uses `typ: JWT` and the selected `alg`, without `x5t`, and `exp` is `iat` + 300 seconds (5 minutes).
* **`client_assertion` and `client_assertion_type`**: Never authored by the user. They are automatically injected by the platform at runtime, immediately before the token endpoint call.
* **Adobe's leaf certificate** *(product-specific)*: The certificate managed by Adobe for the default RS256 option. Issued by DigiCert (public CA), managed by Adobe, algorithm RS256 (RSA). Adobe automatically rotates it 60 days before expiry (certificate lifetime: 13 months), and the previous certificate remains valid until 30 days before expiry. Your Identity Provider verifies the JWT signature against it.
* **HMAC-signed JWT client assertion** *(product-specific)*: Available in Limited Availability. Activated by setting `alg` to `HS256`, `HS384`, or `HS512`. Journey Optimizer uses your OAuth `client_secret` as the signing key. Journey Optimizer does not send `client_secret` to the token endpoint: it sends the other authored `bodyParams` and automatically adds `client_assertion_type=urn:ietf:params:oauth:client-assertion-type:jwt-bearer` and `client_assertion`.

**Guardrails:**

* Supported APIs: REST APIs using POST or GET and returning JSON. Supported authentication modes: no authentication, API key, basic, and custom.
* Data source name: only alphanumeric characters and underscores are allowed; maximum length 30 characters (hard limit).
* Field group name: only alphanumeric characters and underscores are allowed; maximum length 30 characters (hard limit).
* URL: the use of Adobe addresses that are not publicly available and the use of IP addresses are not allowed.
* Authentication call body: a limited body structure, defined in `bodyParams` (key-value pairs). When configuring custom authentication for a custom action, nested JSON objects (for example sub-objects within `bodyParams`) are supported.
* `tokenInResponse` selector: assumes that the response is a json; other formats such as XML are not supported.
* Authentication payload: Encode64 is the only function available.
* Token cache: the authentication token is cached per journey; if two journeys use the same custom action, each journey has its own token cached and the token is not shared. Retention is cached in services with no persistence; if a service is restarted, it starts with a clean cache.
* Cache duration: 1 hour (default); it can be adapted by specifying another retention duration in the custom authentication payload.
* Certificate-based mandatory fields: `subType` and `aud`.
* Certificate-based token endpoint URL: must be HTTPS. Avoid URLs containing `?`; this is a sign the authorization endpoint was pasted instead of the token endpoint.
* Certificate-based `method`: must be `POST`. OAuth token endpoints only accept POST requests.
* Certificate-based `client_id`: must not be blank and must have no leading or trailing whitespace. A blank value produces a valid-looking JWT that the Identity Provider rejects with an opaque error.
* Certificate-based `scope`: a single space-separated string in `bodyParams`; maximum 1000 characters total (hard limit).
* `alg` values: any value other than `RS256`, `HS256`, `HS384`, or `HS512`, including lowercase, is rejected when the authentication is tested or executed.
* Certificate (RS256 only): Adobe manages the certificate and private key; you never upload or enter a certificate.
* Certificate rotation (RS256 only): customers are not currently notified of certificate rotation, so you must periodically call the mTLS Public Certificate API to check the `expiryDate` and update the registered certificate in your IDP before the old certificate is revoked 30 days before expiry.
* HMAC required fields: the same fields as RS256 (`"subType": "certificateCredential"`, an explicit `aud`, `"method": "POST"`, `"bodyType": "form"`, and `client_id` in `body.bodyParams`), plus `client_secret` in `body.bodyParams`.
* HMAC minimum `client_secret` length, measured in UTF-8 bytes, not characters: HS256 32 bytes, HS384 48 bytes, HS512 64 bytes.

**Prerequisites and permissions:**

* RS256 certificate-based custom authentication: before using the custom action in a live journey with RS256, you must register Adobe's leaf certificate in your Identity Provider. Retrieve it from the mTLS Public Certificate API, in the entry where `certCommonName` is `ajo-journeys.aep-mtls.adobe.com`, and register the `publicCertificate` value from that entry, not the intermediate or root CA certificates.
* HMAC-signed JWT client assertions: your identity provider must accept `client_secret_jwt` with the same secret and algorithm.

**Applicability:**

* Adobe certificate requirements (properties, registration in the Identity Provider): apply to the default RS256 option; do not apply to HMAC signing. HMAC signing does not require Adobe certificate registration.
* JWT header and payload structure shown on the page: applies to the default RS256 option; the HMAC differences are given in the HMAC section.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer.
* Canonical name: Adobe Experience Platform — Acronym: AEP.
* Canonical name: Identity Provider — Acronym: IDP.
* Canonical name: certificate-based custom authentication — variants: certificate credential authentication type (`"subType": "certificateCredential"`).
* Canonical name: HMAC-signed JWT client assertions — variants: HMAC signing, HMAC-signed JWT authentication.
* Do not confuse: "external data source" ≠ "built-in Adobe Experience Platform data source". You can create as many external data sources as you need.
* Do not confuse: "external data source" ≠ "custom action".
* Do not confuse: "RS256" (default, Adobe's managed certificate and private key, no client secret) ≠ "HS256 / HS384 / HS512" (HMAC, your OAuth `client_secret` as the signing key, no Adobe certificate registration).
* Do not confuse: "token endpoint" ≠ "authorization endpoint". A token endpoint URL containing `?` is a sign the authorization endpoint was pasted.
* Do not confuse: "Adobe's leaf certificate" (to register) ≠ "intermediate or root CA certificates" (not to register).
* Do not confuse: "Response Payload" (example of the payload returned by the call) ≠ "Sent Payload" (payload sent to the third-party system, POST only).
* Do not confuse: `expiryInResponse` ≠ `duration` in `cacheDuration`; they are mutually exclusive.

**FAQ:**

* **How many external data sources can I create?** As many as you need, as opposed to the built-in Adobe Experience Platform data source.
* **Which authentication modes are supported?** No authentication, API key, basic, and custom.
* **How do I pass parameters in a POST call?** List them in the Dynamic Values field and specify them with the exact same syntax in the body of the sent payload, for example `{"id":{"param":"identifier"}}`.
* **How long is the custom authentication token cached?** The cache duration by default is 1 hour. You can change it with the `cacheDuration` parameter of the custom authentication payload. The token is cached per journey.
* **Do I need to upload a certificate for certificate-based custom authentication?** No. For RS256, Adobe manages the certificate and private key and you never upload or enter a certificate, but you must register Adobe's leaf certificate in your Identity Provider. HMAC signing does not require Adobe certificate registration.
* **Is my `client_secret` sent to the token endpoint with HMAC signing?** No. Journey Optimizer uses it as the signing key and does not send it to the token endpoint.

**Examples:**

* Weather API (external data source): main URL `https://api.adobeweather.org/weather`, two parameter sets ("city" and "lat/long"), and the API key `appid`, configured with the API key authentication mode (Name "appid", Value "1234", Location "Query parameter"). Example calls: `https://api.adobeweather.org/weather?city=London,uk&appid=1234` and `https://api.adobeweather.org/weather?lat=35&lon=139&appid=1234`.
* Weather API field group: for the "long/lat" parameter set, the GET method with the Dynamic Values "long,lat". The data source can then be used in a condition: if the temperature is above 30°C, you can decide to send a specific communication.
* Bearer custom authentication: a POST call to the authentication endpoint with a Basic Authorization header built with `EncodeBase64(<epsilon Client Id>:<epsilon Client Secret>)`, a `form` body, `"tokenInResponse": "json://access_token"`, and a `cacheDuration` of 5 minutes.
* Header custom authentication: `"authorizationType": "header"` with `"tokenTarget": "x-auth-token"`, `"tokenInResponse": "json://token"`, and `cacheDuration` read from the response with `"expiryInResponse": "json://expiryDuration"` in minutes. Example login API response: `{"token": "...", "expiryDuration" : 5}`.
* Certificate-based custom authentication for Microsoft Entra ID: `"subType": "certificateCredential"`, with `aud` and `endpoint` both set to `https://login.microsoftonline.com/{tenantId}/oauth2/v2.0/token`, a `form` body with `client_id`, `"grant_type": "client_credentials"`, and `scope`.
* Certificate-based custom authentication for Okta: the same structure, with `aud` and `endpoint` set to `https://<your-okta-domain>/oauth2/v1/token`.

**Best practices:**

* External data source use cases: as responses are now supported, you should use custom actions instead of data sources. Custom Actions without Data Lake persistence are the right choice when the data is only useful inside the journey and the external system is accessible via an API endpoint.
* External service URL: HTTPS is strongly recommended for security reasons.
* Token expiration (recommended): leave at least a one-minute buffer between the external API's token expiration period and your Journey Optimizer `cacheDuration` setting, especially under heavy workloads, to avoid expiration mismatches and 401 errors.

**Related pages:**

* For custom action responses: [custom action responses](/help/using/action/action-response.md)
* For a comparison of all data access options: [Choose your data access strategy](/help/using/datasource/about-data-sources.md)
* For the expressions that define dynamic values in journeys: [Learn more about expressions](/help/using/building-journeys/expression/expressionadvanced.md)

**Personas:**

* **developer:** Can define the custom authentication payload with `endpoint`, `method`, `headers`, `body`, `tokenInResponse`, `cacheDuration`, `authorizationType` and `tokenTarget`. Can pass POST parameters in Dynamic Values and in the sent payload, for example `{"id":{"param":"identifier"}}`. Can add `"subType": "certificateCredential"`, `aud` and `alg` (`RS256`, `HS256`, `HS384` or `HS512`) for JWT client assertions. The page states that Encode64 is the only function available in the authentication payload. Where: "Custom authentication mode".
* **admin:** Can configure an external data source with one of the supported authentication modes: no authentication, API key, basic, or custom. Can adapt the token cache duration, 1 hour by default, in the custom authentication payload. Can check the `expiryDate` with the mTLS Public Certificate API and update the registered certificate in the IDP for RS256. The page states that data source and field group names allow only alphanumeric characters and underscores, with a maximum length of 30 characters. Where: "Guardrails".

**Onboarding:**

* **Level:** Intermediate, Experienced
* **First minimal step:** From the list of data sources, select Create Data Source to create a new external data source.
* **Success check:** When the custom authentication test is successful, the Click to check the authentication button turns green.
* **Next:** To define in the journeys the dynamic values of a field group, which depend on the execution context: [Learn more about expressions](/help/using/building-journeys/expression/expressionadvanced.md)

+++

<!-- ai-section-version: 1 | source-hash: c549e79b -->
