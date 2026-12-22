---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page gives client-side, server-side, and hybrid implementation samples for fetching, displaying, and tracking code-based experience content in your application, and explains how to debug Edge Network API calls with Adobe Experience Platform Assurance.

**Intents:**

* Fetch the content published on the edge by code-based experience journeys and campaigns in a Web SDK implementation, with the `sendEvent` command and a surface URI.
* In a client-side Web SDK implementation, track code-based experience content with display events (`decisioning.propositionDisplay`) and interaction events (`decisioning.propositionInteract`) sent with the `sendEvent` command.
* In a server-side implementation, fetch personalization content with a `POST` request to the interactive data collection endpoint of the Edge Network API, with the `kndctr_` cookies included in the `meta>state>entries` array.
* Find resources for a hybrid implementation: the Adobe Tech Blog article and the SDK documentation on hybrid personalization.
* Debug Edge Network API calls for code-based experiences with Adobe Experience Platform Assurance by including the Assurance session ID as a validation token header.

**Glossary:**

* **`kndctr_AdobeOrg_identity` cookie** *(product-specific)*: A cookie that contains user identity details.
* **`kndctr_AdobeOrg_cluster` cookie** *(product-specific)*: A cookie that indicates which experience edge cluster should be used to fulfill requests.
* **`tokens` field in `propositionAction`** *(product-specific)*: A field that is critical for accurate tracking and attribution in Adobe Journey Optimizer Decisioning. The tokens enable proper click attribution for decisioning activities, accurate reporting of user interactions with decision content, and optimization of offer performance based on user engagement. They are typically found in `proposition.items[0].characteristics.tokens`.
* **`x-adobe-aep-validation-token` header** *(product-specific)*: The header that carries your Assurance session ID to route your Edge Network API requests through the Assurance session.
* **Edge Delivery view** *(product-specific)*: The Assurance session view that shows Edge Network API requests and responses in real-time, including request payloads, response content, personalization propositions, and error messages.

**Guardrails:**

* In a client-side Web SDK implementation, code-based experience items should be manually applied by the implementation code to update the DOM based on the decision. The sample uses `applyPersonalization`, a helper function defined in the sample application, not a Web SDK command.
* For code-based experience journeys and campaigns, display events must manually be sent to indicate when the content has been displayed.
* Display events require both `eventType` and `propositionEventType` (`display: 1`). If either is missing, the display counter does not increment.
* Tokens are optional in display events. Without `propositionAction.tokens`, the display is recorded for all the items of the decision. To record only some of the items, pass the `tokens` of the displayed items.
* For code-based experience journeys and campaigns, interaction events must manually be sent to indicate when a user has interacted with the content.
* The `tokens` field in `propositionAction` should always be included when tracking user interactions with decision content.
* In a server-side implementation, the application server must handle the storing and sending of the identity and cluster cookies during the request lifecycle.

**Terminology:**

* Canonical name: Adobe Experience Platform — Acronym: AEP
* Canonical name: Web SDK — variants: AEP Web SDK
* Canonical name: Mobile SDK — variants: AEP Mobile SDK
* Canonical name: Edge Network API — variants: AEP Edge Network API, edge network API
* Canonical name: Adobe Experience Platform Assurance — variants: Assurance
* Do not confuse: "display event" (`decisioning.propositionDisplay`) ≠ "interaction event" (`decisioning.propositionInteract`)

**FAQ:**

* **Which SDKs can a client-side implementation use?** One of the AEP client SDKs: AEP Web SDK or AEP Mobile SDK. The steps to implement the code-based channel using Mobile SDK are described in a Mobile SDK tutorial, and sample implementations for mobile use cases are available for an iOS app and an Android app.
* **Who stores and sends the identity and cluster cookies?** In a client-side implementation, the Web SDK handles the storing and sending of these cookies automatically during the request lifecycle. In a server-side implementation, the application server must handle it.
* **Who makes the interact requests to get propositions and send display notifications?** In a client-side implementation, the Web SDK, using the `sendEvent` command. In a server-side implementation, the application server, calling the Adobe Experience Platform API.
* **How are the cookies included in a server-side request?** The cookies previously stored by the browser prefixed with `kndctr_` (if available) are included with the request in the `meta>state>entries` array. When the HTML response is returned, the identity and cluster cookies are set on the response by the application server.
* **Why include the `tokens` field when sending interaction events?** The tokens enable proper click attribution for decisioning activities, accurate reporting of user interactions with decision content, and optimization of offer performance based on user engagement.
* **How do I see my Edge Network API requests in Assurance?** Get your Assurance session ID from an active Adobe Experience Platform Assurance session, or create one using the Assurance API, and add it in the `x-adobe-aep-validation-token` header. Then open your Assurance session and select the Edge Delivery view.

**Examples:**

* Client-side fetch with the Web SDK: `alloy("sendEvent", { renderDecisions: true, personalization: { surfaces: ["#sample-json-content"] } })`, followed by `applyPersonalization("#sample-json-content")`.
* Server-side fetch: a `POST` request to `https://edge.adobedc.net/ee/v2/interact?dataStreamId=abc&requestId=123` with the event type `decisioning.propositionFetch` and the surfaces `web://localhost/` and `web://localhost/#sample-json-content`. The sample app uses helper methods (aepEdgeClient.js) to simplify building and sending requests to the API.
* Server-side display event: in the sample, the notification is sent server-side during the request lifecycle, with `aepEdgeClient.interact`, the event type `decisioning.propositionDisplay`, and `propositionEventType` set to `display: 1`.
* Assurance debugging: a `curl` request to `https://edge.adobedc.net/ee/v1/interact?configId={DATASTREAM_ID}&requestId={REQUEST_ID}` with the header `x-adobe-aep-validation-token: {ASSURANCE_SESSION_ID}`.

**Related pages:**

* To configure the Web SDK for code-based experiences and decisioning: [Decisioning in code-based experience implementations](/help/using/code-based/code-based-decisioning-implementations.md#tutorials)
* For the surface URI to specify in the `sendEvent` command: [surface URI](/help/using/code-based/code-based-surface.md)

**Personas:**

* **developer:** Can fetch the content published on the edge by code-based experience journeys and campaigns with the Web SDK `sendEvent` command and a surface URI. Can send display events with the `decisioning.propositionDisplay` event type and interaction events with the `decisioning.propositionInteract` event type. Can fetch personalization content server-side with a `POST` request to the interactive data collection endpoint, with the `kndctr_` cookies in the `meta>state>entries` array. Can add the `x-adobe-aep-validation-token` header with an Assurance session ID to debug Edge Network API calls. The page states that the `tokens` field in `propositionAction` should always be included when tracking user interactions with decision content. Where: "Code-based implementation methods samples".

**Onboarding:**

* **Level:** Experienced
* **First minimal step:** Use the `sendEvent` command and specify the surface URI to fetch personalization content.
* **Success check:** When directly using the Edge Network API, the Edge Delivery view of your Assurance session shows Edge Network API requests and responses in real-time.

+++

<!-- ai-section-version: 1 | source-hash: 64dc4a47 -->
