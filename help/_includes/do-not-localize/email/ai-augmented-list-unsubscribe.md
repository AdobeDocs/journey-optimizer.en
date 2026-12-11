---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to enable and configure the List-Unsubscribe header in an email channel configuration so recipients can opt out from their inbox with a mailto address or a one-click unsubscribe URL, and how to manage unsubscribe data externally with the Customer managed option and the decrypt API.

**Intents:**

* Enable or disable the Enable List-Unsubscribe option when configuring an email channel configuration.
* Choose which List unsubscribe header options to keep: Mailto (unsubscribe), One-click unsubscribe URL, or both.
* Select the Consent level (Channel or Identity) that applies when a user unsubscribes using the list unsubscribe URL.
* Manage consent outside of Adobe with the Customer managed option, a custom unsubscribe email address and your own one-click unsubscribe URL.
* Append custom attributes to custom endpoints with the URL tracking parameters section.
* Implement the decrypt API so an external consent system can decrypt the parameters sent by Adobe.

**Glossary:**

* **Enable List-Unsubscribe** *(product-specific)*: option that displays upon selecting a subdomain when configuring a new email channel configuration. It is enabled by default. When enabled, if supported by the recipients' email client, the email header includes a mailto and/or a URL that recipients can use to unsubscribe from your mailing list.
* **List-Unsubscribe header**: the email header that offers two options, Mailto (unsubscribe) and One-click unsubscribe URL, which are enabled by default unless you uncheck one or both.
* **Mailto (unsubscribe)** *(product-specific)*: the destination address where unsubscribe requests are routed to for auto-processing. The default Mailto (unsubscribe) address is displayed in the channel configuration, based on the selected subdomain. Clicking the Unsubscribe link sends a pre-filled email to the unsubscribe address specified.
* **One-click unsubscribe URL** *(product-specific)*: an unsubscribe link or button displayed next to the email sender information that lets recipients instantly opt out of your mailing lists with a single click. By default, it is the one-click opt-out URL generated for the List unsubscribe header, based on the selected subdomain. Clicking the Unsubscribe link directly unsubscribes the user.
* **Consent level** *(product-specific)*: drop-down list that sets whether the consent gets updated at the channel level or ID level when a user unsubscribes using the list unsubscribe URL in the email header.
    * **Channel**: the opt-out applies to all email addresses on the profile.
    * **Identity**: the opt-out applies only to the email address that received the message.
* **Customer managed** *(product-specific)*: option to select if you are managing consent outside of Adobe, to enter a custom unsubscribe email address and your own one-click unsubscribe URL.
* **URL tracking parameters** *(product-specific)*: section used to define custom attributes for your endpoints. All the URL tracking parameters you define are appended to the end of your custom endpoints, in addition to the default parameters.
* **Decrypt API**: the API that the external consent system needs to implement through Adobe Developer to decrypt the parameters sent by Adobe. Endpoint: https://platform.adobe.io/journey/imp/consent/decrypt (GET call).
* **params**: query parameter of the One-click unsubscribe URL GET call that contains the encrypted payload.
* **pid**: query parameter of the One-click unsubscribe URL GET call that contains the encrypted profile ID.
* **emailParams**: query parameter of the Mailto (unsubscribe) GET call; a string that contains the params (encrypted payload) and pid (encrypted profile ID) parameters.
* **emailParamsSub**: query parameter of the Mailto (unsubscribe) with custom attributes GET call; a string extracted from the subject of the email received at the Mailto address.
* **emailParamsBody**: query parameter of the Mailto (unsubscribe) with custom attributes GET call; a string extracted from the email body (if present) in the format unsubscribev1.xyz.
* **unsubscribeScope**: field of the consent responses; its value is **channel** or **id**. Consent responses can also include **campaignId**, **journeyVersionId** and **journeyActionId**; fields without a value are left out.

**Guardrails:**

* With the Customer managed option, the One-click Unsubscribe URL must be a POST URL.
* With the Customer managed option, Adobe is not storing any unsubscribe or consent data. There is no auto synchronization of consent data between the external system and Journey Optimizer; any synching must be initiated by the organization as a data transfer that pushes the consent data back into Journey Optimizer.
* By default, the value for the consent field is empty and treated as consent to receive your communications. You can modify this default value while onboarding, or use consent policies to override the default logic.
* Journey Optimizer does not currently append a specific tag to unsubscribe events triggered by the List unsubscribe feature. To differentiate List unsubscribe clicks from other unsubscribe actions, you must implement custom tagging externally, or leverage an external landing page for tracking.
* The order of UTM parameters appended to the URL is random and cannot be controlled. If your system requires parameters in a specific order, you need to parse and reorder them on your side.
* Access tokens expire, usually after 24 hours (see `expires_in`). Cache and reuse them rather than generating one per call.
* The values of the params, pid, emailParams, emailParamsSub and emailParamsBody parameters are opaque tokens. Pass them exactly as you received them (URL-encoded), and do not validate their format, because it may change.
* If you were using the previous implementation with emailParams, you need to use the new emailParamsSub and emailParamsBody parameters instead of emailParams for Mailto (unsubscribe) with custom attributes.

**Prerequisites and permissions:**

* For the decrypt API: an OAuth Server-to-Server credential from Adobe Developer Console, sent as `Authorization: Bearer <access token>`.
* For the decrypt API: the credential needs Profile write permission in the sandbox, otherwise the API returns 403.
* For the decrypt API: the headers x-api-key and x-gw-ims-org-id, in addition to the Authorization header.
* For custom attributes on endpoints (Limited Availability): contact your Adobe representative to gain access.
* For custom attributes on endpoints: the Customer managed option must be selected.

**Terminology:**

* Canonical name: List-Unsubscribe header — variants: List unsubscribe, List unsubscribe header.
* Canonical name: One-click unsubscribe URL — variants: One-click Unsubscribe URL, One-Click Unsubscribe URL, one-click list unsubscribe URL, list unsubscribe URL.
* Canonical name: Mailto (unsubscribe) — variants: Mailto list-unsubscribe feature, mailto.
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Experience Platform, Platform.
* Do not confuse: "One-click unsubscribe URL" (in the email header, set in the channel configuration) ≠ "one-click opt-out link" and "unsubscribe link" (inserted in the email body).
* Do not confuse: "emailParams" (Mailto (unsubscribe) GET call; the previous implementation when you use custom attributes) ≠ "emailParamsSub" and "emailParamsBody" (Mailto (unsubscribe) with custom attributes, Limited Availability).

**FAQ:**

* **Is the Enable List-Unsubscribe option enabled by default?** Yes. It displays upon selecting a subdomain when configuring a new email channel configuration, and it is enabled by default.
* **What happens when a recipient clicks the unsubscribe link in the email header?** With Mailto (unsubscribe), the unsubscribe request is sent to the default unsubscribe address based on the subdomain you configured. With One-click unsubscribe URL, the recipient is directly opted out, at the channel level or at the ID level depending on how the consent is set up.
* **Where is the opt-out recorded?** The corresponding profile is immediately opted out and this choice is updated in Experience Platform. When a user unsubscribes using the list unsubscribe URL in the email header, the consent gets updated in Journey Optimizer at the channel level or ID level, based on the Consent level.
* **Can I use my own unsubscribe address and URL?** Yes. If you are managing consent outside of Adobe, select the Customer managed option to enter a custom unsubscribe email address and your own one-click unsubscribe URL.
* **How do I append custom attributes to my custom endpoints?** Use the URL tracking parameters section. The parameters you define are appended to the end of your custom endpoints, in addition to the default parameters.
* **Why does the external consent system need the decrypt API?** When recipients click a custom unsubscribe link, the parameters appended to the consent update event are sent to the endpoint in an encrypted manner.

**Troubleshooting:**

* No one-click unsubscribe URL in the email header: the page states that no one-click unsubscribe URL is displayed if the Enable List-Unsubscribe option is disabled, or if the recipients' email client does not support this feature. Also, if the default One-click unsubscribe URL is unchecked and you do not add a one-click opt-out link into the message content, no URL is passed into the email header as part of the List unsubscribe header.
* An unsubscribe event is not yet reflected at the profile level: occasionally, unsubscribe events may take longer to reflect at the profile level due to downstream data processing; allow some time for the system to update.

**Examples:**

* One-click unsubscribe URL in Gmail: the one-click unsubscribe URL displays a link next to the email sender information.
* Body link used as header value: when Enable List-Unsubscribe is toggled on and the One-click Unsubscribe URL is unchecked, a one-click opt-out link added to a message created with this configuration is picked up by the List unsubscribe header and used as the one-click unsubscribe URL value.
* Mailto (unsubscribe) with custom attributes: the subject *unsubscribev1.abc* gives the emailParamsSub value *v1.abc*; the body string *unsubscribev1.xyz* gives the emailParamsBody value *v1.xyz*. API example: https://platform.adobe.io/journey/imp/consent/decrypt?emailParamsSub=v1.abc&emailParamsBody=v1.xyz
* Consent response sample (One-click unsubscribe URL): fields profileNameSpace, profileId, emailAddress, emailNameSpace, sandboxId, unsubscribeScope, channelType, timestamp and utm (for example utm_source AJO, utm_medium Email).

**Best practices:**

* Recommended: as not all email clients support the one-click unsubscribe link in the email header, also add a one-click opt-out link or an unsubscribe link into your email's body.
* Recommended: if you have toggled on the Enable List-Unsubscribe option, enable both methods, Mailto (unsubscribe) and One-Click Unsubscribe URL. Not all email clients support the HTTP method; offering the Mailto alternative can better protect your sender reputation and gives all recipients access to the unsubscribe functionality.

**Related pages:**

* To select a subdomain or set the email configuration settings: [selecting a subdomain](/help/using/email/email-settings.md)
* To learn more about consent levels and see an example: [Learn more about consent levels and see an example](/help/using/email/consent-level.md)
* To add an opt-out link in the email body or manage unsubscribe capabilities within your messages: [one-click opt-out link](/help/using/email/email-opt-out.md)
* To override the default consent logic: [consent policies](/help/using/action/consent.md)
* To set custom URL tracking for custom attributes: [Learn how to set custom URL tracking](/help/using/email/url-tracking.md)

**Personas:**

* **admin:** Can toggle on the Enable List-Unsubscribe option, keep Mailto (unsubscribe), One-click unsubscribe URL or both, and select the Consent level: Channel or Identity. The page states that if you disable this option, no one-click unsubscribe URL is displayed in the email header. Where: "Enable List unsubscribe".

**Onboarding:**

* **Level:** Experienced
* **First minimal step:** Select a subdomain when configuring a new email channel configuration, then keep the Enable List-Unsubscribe option enabled.
* **Success check:** If supported by the recipients' email client, the email header includes a mailto and/or a URL that recipients can use to unsubscribe.
* **Previous:** To select a subdomain from the list when configuring a new email channel configuration: [selecting a subdomain](/help/using/email/email-settings.md)
* **Next:** To also add a one-click opt-out link into your email's body, as not all email clients support the link in the email header: [one-click opt-out link](/help/using/email/email-opt-out.md); To learn more about consent levels and see an example: [Learn more about consent levels and see an example](/help/using/email/consent-level.md)

+++

<!-- ai-section-version: 1 | source-hash: 36342547 -->
