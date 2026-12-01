---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how marketers apply configured external integrations to personalize email, mobile message, and push content, chain one API call to another, and use Adobe Target Delivery API responses in message content.

**Intents:**

* Add a configured integration to campaign content from Add personalization in Text or HTML Components, then Open integrations in the Integrations section.
* Set the `required` field of the Integrations helper to define how failures or missing data interact with default content.
* Assign static values or profile attributes to integration attributes, then insert integration fields into content with the add icon.
* Chain integrations so the response of one call feeds path segments, headers, or query parameters of the next call in the same message.
* Fetch an Adobe Target Delivery API response with `externalDataLookup`, extract an mbox with `valueAtPath`, and parse JSON mbox content with `parseJson`.
* Render HTML mbox content from Adobe Target directly with triple braces.

**Glossary:**

* **Pills mode** *(product-specific)*: The mode you enable in the personalization editor to unlock the advanced integration menu. In the Pills experience, you can map first-call output directly to second-call input without a `Let` statement.
* **`required` field** *(product-specific)*: A field of the Integrations helper that defines how failures or missing data interact with default content. `required=true` is the default. With `required=false`, the result variable is set to `null` and rendering continues; use default text, fallbacks, or conditional logic in your template so profiles do not receive empty content when the integration does not return data.
* **Integration attributes** *(product-specific)*: Attributes specified during integration configuration, to which you assign either static values, which remain constant, or profile attributes, which dynamically pull information from user profiles.
* **Integration chaining** *(product-specific)*: Mapping one API call to another so that the results of one call feed the next, for example path segments, headers, or query parameters. The calls run in order in the same message.
* **`Let` function**: A helper from the Helper function menu that you can add, optionally, to bind a named variable to an integration response, for example the reservation response.
* **`externalDataLookup`** *(product-specific)*: The helper used to call your configured Target integration. `integrationName` is set to the Name of that integration, and `result` names the template variable that holds the full Delivery API payload.
* **`valueAtPath`** *(product-specific)*: A helper that extracts an element from an array by its 0-based index (`idx` parameter, optional) and assigns it to a template variable (`result` parameter). The path to the array is positional, with no keyword. Available since release 2025.9.0.
* **`parseJson`** *(product-specific)*: A helper that converts a raw JSON string (`jsonStr` parameter, the path to the string field containing valid JSON) into a structured object stored in the `result` variable, whose fields can then be accessed directly in the template. Available since 2026.6.0.
* **`prefetch.mboxes`**: The array that the Target Delivery API returns. Each mbox includes an `options` object with `content` and `type` fields; the `type` value determines how you use `content` in your template.

**Guardrails:**

* You can add up to 3 integrations per Fragment and up to 5 on the message. Integrations that come only from fragments do not count toward the 5.
* Journey Optimizer Fragments are available with Integrations but support outbound channels only.
* Once a fragment is published, adding and saving new integrations is disabled to avoid impact on existing journeys and campaigns.
* Tokens in your template must use only fields the administrator exposed in the integration configuration (Response payload). A token that references a field that was not exposed is rejected in the editor; you cannot reference properties that were not exposed in configuration.
* PQL expressions cannot be used as the path of `valueAtPath`.

**Prerequisites and permissions:**

* Before you use external integrations in your content, confirm an administrator has configured and activated each integration (endpoint, authentication, policies, response payload, and activation).
* To chain integrations, make sure that an administrator has configured and activated every integration you need.
* To chain integrations, make sure that variable path placeholders, headers, and query parameters are set up in the integration configuration with marketer-facing labels.
* To chain integrations, make sure that the administrator exposed the response fields you need in the Response payload of each integration, so they appear when authoring.
* To use Adobe Target Recommendations in your content, the Target Delivery API has already been configured as an integration.

**Terminology:**

* Canonical name: Adobe Target — Acronym: AT — variants: Target
* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Target Delivery API — variants: Delivery API
* Canonical name: Pills mode — variants: Pills experience

**FAQ:**

* **How many integrations can I add to my content?** Up to 3 integrations per Fragment and up to 5 on the message. Integrations that come only from fragments do not count toward the 5.
* **Can I add integrations to a fragment that is already published?** No. Once a fragment is published, adding and saving new integrations is disabled to avoid impact on existing journeys and campaigns.
* **What happens when an integration returns no data?** With `required=true` (the default), rendering stops for that message and the send is excluded with `ExternalDataLookupExclusion`. With `required=false`, the result variable is set to `null` and rendering continues.
* **Do I need a `Let` statement to map one integration call to another?** No. In the Pills experience, you can map first-call output directly to second-call input. If you used `Let`, you can map through that variable instead.
* **In what order do chained integrations run?** On Simulation or send, Journey Optimizer runs integrations in order: the first call uses your configured profile context, and its result builds the second request. Whether a given integration runs at simulation or send time depends on your setup and channel.
* **Do I need `parseJson` for an HTML mbox?** No. When `type` is `html`, the `content` field is a ready-to-render HTML string: fetch and extract the mbox, then render `content` directly.

**Troubleshooting:**

* **Send excluded with `ExternalDataLookupExclusion`:** With `required=true`, a failure or missing data stops rendering for that message. The send is excluded with `ExternalDataLookupExclusion`, and that exclusion is recorded in the message feedback dataset.
* **Rendering throws an exception in `valueAtPath`:** The `idx` value is out of bounds. Guard invalid indexes with `{%#if idx >= 0 and idx < count(targetResponse.prefetch.mboxes)%}` when the index may be invalid.
* **`parseJson` result is `null`:** The JSON string is invalid or the reference is null; no rendering error is thrown. Test with your actual Target response to confirm the content is valid JSON.
* **HTML content renders as raw tag strings:** Double braces `{{...}}` escape HTML entities. Use triple braces `{{{...}}}` to render HTML content as-is.

**Examples:**

* Exposed fields: `{{weatherResponse.temperature}}` is valid when `temperature` is exposed; `{{weatherResponse.humidity}}` is rejected in the editor if `humidity` was not exposed.
* Integration chaining: a reservation integration returns a flight number from the booking of the profile, then a flight information integration uses that number for live status (delays, destination). You map the inputs of the second integration to the response of the first call.
* Adobe Target JSON content: `{{externalDataLookup integrationName="target_recommendations" result="targetResponse"}}`, then `{{valueAtPath targetResponse.prefetch.mboxes idx=0 result="summerOffer"}}`, then `{{parseJson jsonStr=summerOffer.options.content result="summerOfferContent"}}`, then fields such as `{{summerOfferContent.strategy}}` in dot notation. The example placeholder `target_recommendations` is replaced by the Name of your Target integration.
* Adobe Target HTML content: after `externalDataLookup` and `valueAtPath`, render `{{{summerOffer.options.content}}}` and skip `parseJson`.

**Related pages:**

* To have an administrator configure and activate integrations (endpoint, authentication, policies, response payload, and activation): Work with Integrations (integrations/integrations.md)
* For the integration attributes specified during configuration: configuration (integrations/integrations.md)
* For the Text or HTML Components where you add personalization: Use Email Designer content components (email/content-components.md)
* For the Target Delivery API configuration sample: Adobe Target Recommendations (integrations/vendor-integration.md)

**Personas:**

* **marketer:** Can add a configured integration from Add personalization in Text or HTML Components, then select it from Open integrations in the Integrations section. Can assign static values or profile attributes to integration attributes, then insert integration fields into content with the add icon. The page states that up to 3 integrations can be added per Fragment and up to 5 on the message. Where: "Apply integration personalization to your content".

**Onboarding:**

* **Level:** Beginner
* **First minimal step:** Access your campaign content and select Add personalization from your Text or HTML Components.
* **Success check:** Your integration personalization is now successfully applied to your content.
* **Previous:** Before you use external integrations in your content, confirm an administrator has configured and activated each integration: Work with Integrations (integrations/integrations.md)

+++

<!-- ai-section-version: 1 | source-hash: 18cabcf8 -->
