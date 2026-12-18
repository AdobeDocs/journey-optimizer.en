---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** Set up credentials, get an access token, and send a first read-only request to a Journey Optimizer API to confirm that your setup works before you build an integration.

**Intents:**

* Create a project in Adobe Developer Console and add the Journey Optimizer API with the OAuth Server-to-Server method.
* Request an access token with your client ID and client secret.
* Send a read-only request that lists journeys with the Journeys API.
* Read the paginated response and retrieve the next set of results.
* Fix common errors such as `401`, `400`, a permission error, or empty `results`.
* Move from the read-only call to the call your integration needs.

**Glossary:**

* **OAuth Server-to-Server** *(product-specific)*: The method to use when you add the Journey Optimizer API to your Adobe Developer Console project.
* **Access token**: The `access_token` value returned by the token request, used as `{ACCESS_TOKEN}` in the `Authorization: Bearer` header.
* **Product profile**: The profile linked to your project, to which an administrator adds the permissions that the endpoint needs.
* **`x-sandbox-name` header**: The request header that names the sandbox the API call runs against.
* **API-triggered campaign** *(product-specific)*: The campaign you create to send a message, such as an order confirmation, from your own system. You then call the Interactive Message Execution API.

**Guardrails:**

* Access tokens expire after 24 hours.
* API calls run against one sandbox.

**Prerequisites and permissions:**

* Access to Adobe Developer Console in your organization.
* An administrator who can add permissions to a product profile in the Adobe Admin Console.
* The name of the sandbox you want to work in.
* The permissions that the endpoint needs, added to the product profile linked to your project. For example, the Journeys API requires Journey Manage and Journey View on the target sandbox.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer.
* Synonyms: "API key" = "client ID" (copied from the project and used as `{API_KEY}` and in the `x-api-key` header).
* Do not confuse: the OAuth Server-to-Server method ≠ the JWT method (deprecated).
* Do not confuse: the `page` parameter (the set of results to retrieve, starting at 0) ≠ the `pageSize` parameter (limits the number of results).

**FAQ:**

* **How do I know that my setup works?** A `200` response with a JSON body confirms that your credentials, permissions, and sandbox are set correctly.
* **What do I do when a call returns a `401` error?** Request a new token, because access tokens expire after 24 hours, and check the `Authorization` header.
* **How do I retrieve the next set of results?** Add `page` to the request. The `page` value starts at 0.
* **How do I return only some properties?** Use `fields` to return only some properties.
* **Can I send the request without curl?** Yes. You can send it from the interactive console on the API reference page, or use the Journey public API Postman collection.
* **Can I test my credentials without a Journey Optimizer endpoint?** Yes. See Test access credentials in the Experience Platform authentication documentation.

**Troubleshooting:**

* `401`: The access token is missing, malformed, or expired. Generate a new token and check the `Authorization` header.
* Permission error: The product profile does not include the permission the endpoint needs, or the integration is not linked to the profile. Ask your administrator to check the product profile permissions on the target sandbox.
* `400`: A query parameter is invalid, for example `filter` or `pageSize`. Check the query string against the Journeys API reference.
* Empty `results`: The sandbox has no journeys, or the filter matches none. Check the `x-sandbox-name` value and the `filter` parameter.

**Examples:**

* Read-only request (Journeys API): `GET https://platform.adobe.io/ajo/journey?pageSize=5` with the `Authorization`, `x-api-key`, `x-gw-ims-org-id`, `x-sandbox-name` and `Content-Type` headers.
* Response (Journeys API): a paginated list with `results` (each journey with `id`, `name`, `version`, `type`, `status`, `imsOrgId`, `sandboxName`), `page`, `limit` and `pages`.

**Best practices:**

* Use a development sandbox for your first call.
* Start with a request that only reads data.

**Related pages:**

* To find the API for your task, or for errors returned by a specific API: [Work with Journey Optimizer APIs](/help/using/configuration/ajo-apis.md)
* For error code meanings: [Error codes reference](/help/using/building-journeys/error-codes-reference.md)
* To send a message from your own system: [API-triggered campaign](/help/using/campaigns/api-triggered-campaigns.md)
* For the transactional messages use case: [Send transactional messages](/help/using/start/onboarding-hub.md)
* For SDKs, events, and custom actions: [Get started for developers](/help/using/start/path/developer.md)

**Personas:**

* **developer:** Can send a read-only request that lists journeys with the Journeys API, using the `Authorization`, `x-api-key`, `x-gw-ims-org-id` and `x-sandbox-name` headers. Can limit the number of results with `pageSize`, retrieve the next set of results with `page`, and return only some properties with `fields`. Where: "Step 3: Send a read-only request".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** In Adobe Developer Console, create a project and add the Journey Optimizer API to it with the OAuth Server-to-Server method.
* **Success check:** A `200` response with a JSON body confirms that your credentials, permissions, and sandbox are set correctly.
* **Next:** To find the API for your task: [Work with Journey Optimizer APIs](/help/using/configuration/ajo-apis.md); For SDKs, events, and custom actions: [Get started for developers](/help/using/start/path/developer.md)

+++

<!-- ai-section-version: 1 | source-hash: ac133ce6 -->
