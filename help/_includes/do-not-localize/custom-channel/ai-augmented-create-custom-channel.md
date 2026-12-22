---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** An administrator creates a custom channel in the Channel Builder by defining its properties, endpoint, headers, query parameters, policy configuration, authentication and payload, then tests the connection and activates the channel so it can be used in channel configurations, campaigns and journeys.

**Intents:**

* Access the custom channels inventory from Administration > Channels > Custom channels and filter the custom channels by status, by who created them, or search them by name.
* Create a custom channel with a name, an icon and an optional description.
* Set the endpoint URL, headers, query parameters and the policy configuration (throttling, retry, timeout) of a custom channel.
* Select the authentication type of a custom channel and provide the authentication details required by the endpoint.
* Define the message payload by pasting a sample JSON payload, importing a JSON payload or importing a JSON schema, and configure the settings of each detected field.
* Test the connection to the endpoint, then save the custom channel as a draft or activate it, and archive a custom channel from the inventory.

**Glossary:**

* **Channel Builder** *(product-specific)*: The central interface for defining new custom channels. It enables you to create and configure custom channels, manage API credentials and delegate subdomains.
* **Custom channels inventory** *(product-specific)*: The list of all custom channels in your sandbox, including their current status and the authentication type used to connect to the external endpoint.
* **Endpoint** *(product-specific)*: The HTTP URL of your external messaging system. Journey Optimizer sends a POST request to this endpoint with the personalized payload when a profile qualifies in a campaign or journey.
* **Headers**: Key-value pairs transmitted at the HTTP request level, sent alongside every request to the endpoint, typically used for authentication tokens, content type specification or other metadata required by the external system.
* **Constant** (header or query parameter value): A static value set once and included in every request.
* **Variable** (header or query parameter value): A value resolved at runtime for headers, or at send time for query parameters; for a header, if a default value is entered, it is used unless overridden in the channel configuration.
* **Query parameters**: Parameters appended to the endpoint URL at delivery time, using the same constant or variable pattern as headers.
* **Policy configuration**: The section that defines how Journey Optimizer handles request throughput and failures, with the Enable throttling, Enable retry and Timeout settings.
* **Enable throttling**: Sets the maximum number of requests per second. Once the limit is reached, requests are queued and sent as soon as possible.
* **Enable retry**: Sets the maximum retry count for failed requests.
* **Timeout**: The maximum time to wait for a response from the endpoint before considering the request failed.
* **Authentication type**: The authentication method used for the channel: None (the request is sent without credentials), API Key (key name, value, and location: query parameter or header), Basic auth (username and password) or OAuth 2.0 (configure the payload for OAuth 2.0 authentication).
* **Payload**: The message structure sent to the endpoint when a profile qualifies in a campaign or journey. Its configuration defines which fields marketers can author and personalize.
* **Channel config** (payload field setting) *(product-specific)*: If enabled, the field appears in the channel configuration, allowing administrators to set different values per configuration (for example, a different sender ID per brand or region).
* **Required** (payload field setting): If enabled, the field must have a value when the channel is used in a campaign or journey.
* **Draft**, **Active**, **Archived**: The custom channel statuses used to filter the inventory. Save as draft saves your progress without making the channel available; Activate makes the channel available for use in channel configurations, campaigns and journeys; archiving an active channel removes it from all selection drop-downs.

**Guardrails:**

* The channel name must be unique, begin with a letter (A-Z), include only alpha-numeric characters or the special characters `_`, `.` and `-`, and should be greater than 1 character.
* The icon file must be no larger than 150KB (hard limit).
* Enable retry: enabled by default, maximum retry count 3 (default), configurable range 0–10.
* Enable throttling is disabled by default.
* Timeout: 5,000 milliseconds (default).
* After a channel is activated, only the following fields remain editable: name, description, icon, throttling and retry configuration. Endpoint URL, headers, query parameters, authentication and payload structure are locked.
* Modifying throttling or retry settings on an active channel takes effect immediately for all in-flight and future executions.
* The Type of a payload field is read-only, derived from the payload. Supported types: `string`, `integer`, `decimal`, `boolean`, `dateTime`, `dateTimeOnly`, `dateOnly`, `listObject`, `listString`, `listInteger`, `listDecimal`, `listBoolean`, `listDateTime`, `listDateTimeOnly`, `listDateOnly`.
* Missing required payload fields trigger a validation error that prevents activation.

**Prerequisites and permissions:**

* To access the Channel Builder and create and manage custom channels, you must have the View custom channels and Manage custom channels permissions granted.
* Your external messaging system must expose an HTTPS endpoint that Journey Optimizer can call via HTTP POST. The endpoint must accept the payload format your channel defines (JSON), support one of the authentication methods available in the Channel Builder, and return an HTTP 2xx response to acknowledge successful receipt of the request.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Channel Builder — variants: Channel builder (section name under Administration > Channels)
* Do not confuse: Import JSON Payload (upload a complete JSON payload file) ≠ Import JSON schema (upload a complete JSON schema file) ≠ Paste sample JSON payload (paste a representative JSON object from which Journey Optimizer infers a schema).

**FAQ:**

* **How can I create a custom channel?** You can create the channel manually in the Channel Builder or with the Channel Builder skill in Coworker.
* **What happens to existing journeys and campaigns when I archive an active channel?** Archiving an active channel removes it from all selection drop-downs (campaign action selector, journey actions palette, channel configurations and content templates). Existing journeys and campaigns that already use the channel continue to function normally.
* **When are API credentials generated for a custom channel?** When the authentication type is anything other than None, Journey Optimizer automatically generates an initial set of API credentials for the channel when it is activated. You can change these credentials and create new ones in the API credentials inventory.
* **Why do I provide authentication details in the Channel Builder if the credentials can be changed later?** The authentication details are needed to test the connection to your endpoint before activating the channel.
* **How do I confirm that the test connection worked?** Check your external system's logs to confirm that the request was received with the expected authentication and payload.
* **What icon is used if I do not upload one?** If no icon is uploaded, the default icon is used. The icon is displayed next to the channel name in the journey canvas.

**Examples:**

* Endpoint URL example: `https://api.my-messaging-provider.com/v1/messages`.
* Constant header examples: the `Content-Type` parameter with the value `application/json`, or the `Charset` parameter with the value `UTF-8`.
* Sample JSON payload with the fields `channelId` (for example `KakaoTalk08`), `title`, `body` and `image`, pasted with Paste sample JSON payload so that Journey Optimizer infers a schema.
* Nested payload fields are represented using dot notation, for example `image.id`.

**Related pages:**

* To create the channel with Coworker instead of the Channel Builder: [Channel Builder skill in Coworker](/help/using/channels/channels-coworker-skills.md)
* To manage the permissions required to access the Channel Builder: [Manage users and roles](/help/using/administration/permissions.md)
* To override variable values and set per-configuration field values in a channel configuration: [Create a channel configuration](/help/using/custom-channel/custom-channel-configuration.md)
* To configure OAuth 2.0 authentication: [Configure OAuth 2.0 authentication for custom channels](/help/using/custom-channel/custom-channel-oauth2.md)
* To change or create API credentials for a channel that uses authentication: [Set up API credentials](/help/using/custom-channel/custom-channel-api-credentials.md)
* To delegate a subdomain, required for link tracking: [Delegate a subdomain](/help/using/custom-channel/custom-channel-subdomains.md)

**Personas:**

* **admin:** Can create a custom channel in the Channel Builder with a name, an icon and an optional description. Can set the endpoint URL, headers and query parameters of the channel. Can enable throttling, enable retry with a maximum retry count from 0 to 10, and set the timeout in the Policy configuration section. Can select the authentication type of the channel, None, API Key, Basic auth or OAuth 2.0. Can define the payload and configure the Default value, Required and Channel config settings for each detected field. Can test the connection while the channel is in Draft status, then save it as draft or activate it. Can archive a channel from the custom channels inventory. The page states that after a channel is activated, only the name, description, icon, throttling and retry configuration remain editable. Where: "Create a custom channel".

**Onboarding:**

* **Level:** Experienced
* **First minimal step:** Go to Administration > Channels in the left navigation rail, then select Custom channels under the Channel builder section.
* **Success check:** Your external system's logs confirm that the request was received with the expected authentication and payload.
* **Next:** Once the custom channel is created, if the channel uses authentication: [Set up API credentials](/help/using/custom-channel/custom-channel-api-credentials.md); Once the custom channel is created, to complete the configuration: [Create a channel configuration](/help/using/custom-channel/custom-channel-configuration.md)

+++

<!-- ai-section-version: 1 | source-hash: 0141a6e6 -->
