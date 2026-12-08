---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** The page explains how to enable and configure the List-Unsubscribe header in an email channel configuration so that recipients can opt out directly from their inbox using a mailto address or a one-click unsubscribe URL, and how to manage unsubscribe data externally with the Customer managed option.

**Intents:**

* Keep or disable the Enable List-Unsubscribe option when configuring a new email channel configuration.
* Keep or uncheck the Mailto (unsubscribe) address and the One-click unsubscribe URL offered by the List unsubscribe header.
* Select the Consent level from its drop-down list to update consent at the channel level or at the ID level when a user unsubscribes using the list unsubscribe URL in the header of an email.
* Select the Customer managed option to enter a custom unsubscribe email address and your own one-click unsubscribe URL when managing consent outside of Adobe.
* Define custom attributes appended to the consent event by using the URL tracking parameters section.
* Implement the decrypt API in the external consent system to decrypt the parameters sent by Adobe.

**Glossary:**

* **Enable List-Unsubscribe** *(product-specific)*: option that displays upon selecting a subdomain from the list when configuring a new email channel configuration. It is enabled by default. When it is enabled, if supported by the recipients' email client, the email header includes a mailto and/or a URL by default that recipients can use to unsubscribe from your mailing list.
* **Mailto (unsubscribe)** *(product-specific)*: the destination address where unsubscribe requests are routed to for auto-processing. By default, it is the Mailto (unsubscribe) address displayed in the channel configuration, based on the selected subdomain. With this option, clicking the Unsubscribe link sends a pre-filled email to the unsubscribe address specified.
* **One-click unsubscribe URL** *(product-specific)*: an unsubscribe link or button displayed next to the email sender information, which lets recipients instantly opt out of your mailing lists with a single click. When this feature is enabled, or if you inserted an unsubscription URL in your email body content, the recipient is directly opted out, either at the channel level or at the ID level (depending on how the consent is set up), when the recipient clicks the one-click unsubscribe URL.
* **Consent level** *(product-specific)*: setting selected from a drop-down list that determines whether the consent is updated in Adobe Journey Optimizer at the channel level or ID level when a user unsubscribes using the list unsubscribe URL in the header of an email. Channel: the opt-out applies to all email addresses on the profile. Identity: the opt-out applies only to the email address that received the message.
* **Consent schema**: the Experience Platform schema that handles consent in Journey Optimizer. By default, the value for the consent field is empty and treated as consent to receive your communications. You can modify this default value while onboarding, or use consent policies to override the default logic.
* **Customer managed** *(product-specific)*: option to select if you are managing consent outside of Adobe, to enter a custom unsubscribe email address and your own one-click unsubscribe URL.
* **URL tracking parameters** *(product-specific)*: section used to define custom attributes for your endpoints. With the Customer managed option selected, all the URL tracking parameters you define are appended to the end of your custom endpoints, in addition to the default parameters.
* **Decrypt API**: API whose GET call uses the endpoint `https://platform.adobe.io/journey/imp/consent/decrypt`; the GET call depends on the List unsubscribe option you are using. When your recipients click a custom unsubscribe link, the parameters appended to the consent update event are sent to the endpoint in an encrypted manner.
* **params** and **pid**: query parameters of the decrypt API GET call for the One-click unsubscribe URL option. params contains the encrypted payload and pid is the encrypted profile ID. These two parameters are included into the consent update event sent to the custom endpoints.
* **emailParams**: query parameter of the decrypt API GET call for the Mailto (unsubscribe) option, a string that contains the params (encrypted payload) and pid (encrypted profile ID) parameters.
* **emailParamsSub** and **emailParamsBody**: query parameters of the decrypt API GET call for the Mailto (unsubscribe) option with custom attributes (Limited Availability). emailParamsSub is a string extracted from the subject of the email received at the Mailto address. emailParamsBody is a string extracted from the email body (if present) in the format *unsubscribev1.xyz*.

**Guardrails:**

* To display the one-click unsubscribe URL in the email header, the recipients' email client must support this feature.
* If you disable the Enable List-Unsubscribe option, no one-click unsubscribe URL is displayed in the email header.
* When the Enable List-Unsubscribe option is toggled on and the One-click Unsubscribe URL feature is unchecked, if you add a one-click opt-out link to a message created using this configuration, the List unsubscribe header picks up that link from the body of the email and uses it as the one-click unsubscribe URL value.
* If you do not add a one-click opt-out link into your message content and the default One-click unsubscribe URL is unchecked in the channel configuration settings, no URL is passed into the email header as part of the List unsubscribe header.
* Occasionally, unsubscribe events may take longer to reflect at the profile level due to downstream data processing.
* Currently, Journey Optimizer does not append a specific tag to unsubscribe events triggered by the List unsubscribe feature. To differentiate List unsubscribe clicks from other unsubscribe actions, you must implement custom tagging externally, or leverage an external landing page for tracking.
* With the Customer managed option, the One-click Unsubscribe URL must be a POST URL.
* With the Customer managed option, Adobe is not storing any unsubscribe or consent data, and organizations are responsible for managing their consent data in the external system. There is no auto synchronization of consent data between the external system and Journey Optimizer: any syncing of consent data from the external system must be initiated by the organization as a data transfer to push the consent data back into Journey Optimizer.
* With the Customer managed option, the order of UTM parameters appended to your custom endpoint URL is random and cannot be controlled. If your system requires parameters in a specific order, you need to parse and reorder them on your side.
* The values of the decrypt API parameters params, pid, emailParams, emailParamsSub and emailParamsBody are opaque tokens: pass them exactly as received (URL-encoded) and do not validate their format, because it may change.

**Prerequisites and permissions:**

* Custom attributes appended to the consent event are available in Limited Availability. Contact your Adobe representative to gain access.
* Starting from October 2025, if using the Customer managed option for the Mailto (unsubscribe) endpoint, you can define custom attributes appended to the consent event; in this case, you need to use the emailParamsSub and emailParamsBody query parameters.
* The external consent system needs to implement the decrypt API through Adobe Developer to decrypt the parameters sent by Adobe.
* The decrypt API GET call has these header requirements: x-api-key, x-gw-ims-org-id, and Authorization (Bearer access token).
* The access token comes from an OAuth Server-to-Server credential created in Adobe Developer Console. Access tokens expire, usually after 24 hours (see expires_in), so cache and reuse them rather than generating one per call. The credential needs Profile write permission in the sandbox, otherwise the API returns 403.

**Terminology:**

* Canonical name: List-Unsubscribe header — variants: List unsubscribe header, List unsubscribe
* Canonical name: One-click unsubscribe URL — variants: One-click Unsubscribe URL, One-Click Unsubscribe URL, one-click list unsubscribe URL
* Canonical name: Mailto (unsubscribe) — variants: mailto, Mailto list-unsubscribe
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Experience Platform
* Do not confuse: "One-click unsubscribe URL" (in the email header) ≠ "one-click opt-out link" (inserted into the email body)

**FAQ:**

* **Is the Enable List-Unsubscribe option enabled by default?** Yes. It displays upon selecting a subdomain when configuring a new email channel configuration and is enabled by default. The Mailto (unsubscribe) and One-click unsubscribe URL options are also enabled by default unless you uncheck one or both.
* **What happens when a recipient clicks the opt-out link in the email header?** The unsubscribe request is processed accordingly: the corresponding profile is immediately opted out and this choice is updated in Experience Platform.
* **What is the difference between the Channel and Identity consent levels?** With Channel, the opt-out applies to all email addresses on the profile. With Identity, the opt-out applies only to the email address that received the message.
* **What happens if the One-click Unsubscribe URL is unchecked and the message contains a one-click opt-out link?** If the Enable List-Unsubscribe option is toggled on, the List unsubscribe header picks up the one-click opt-out link inserted in the body of the email and uses it as the one-click unsubscribe URL value.
* **Does Adobe store consent data with the Customer managed option?** No. With the Customer managed option, Adobe is not storing any unsubscribe or consent data, and there is no auto synchronization of consent data between the external system and Journey Optimizer.
* **How can I differentiate List unsubscribe clicks from other unsubscribe actions?** Journey Optimizer does not currently append a specific tag to these events. You must implement custom tagging externally, or leverage an external landing page for tracking.

**Examples:**

* In Gmail, the one-click unsubscribe URL displays as a link in the email header.
* Mailto (unsubscribe) with custom attributes: an emailParamsSub example is *unsubscribev1.abc*, with the parsed value *v1.abc*; for emailParamsBody, *unsubscribev1.xyz* gives the parsed value *v1.xyz*. API example: `https://platform.adobe.io/journey/imp/consent/decrypt?emailParamsSub=v1.abc&emailParamsBody=v1.xyz`.
* The consent response of the decrypt API includes the fields profileNameSpace, profileId, emailNameSpace, sandboxId, unsubscribeScope (channel or id), channelType (for example "email") and timestamp. It can also include campaignId, journeyVersionId and journeyActionId; fields without a value are left out. The emailAddress field is returned only for the One-click unsubscribe URL option, not for the Mailto (unsubscribe) options. In the One-click unsubscribe URL and Mailto (unsubscribe) with custom attributes samples, it also includes a utm array (for example utm_source "AJO" and utm_medium "Email").

**Best practices:**

* As not all email clients support the one-click list unsubscribe link in the email header, Adobe recommends you also add a one-click opt-out link or an unsubscribe link into your email's body.
* If you have toggled on the Enable List-Unsubscribe option, it is recommended to enable both methods, Mailto (unsubscribe) and One-Click Unsubscribe URL, because not all email clients support the HTTP method. With the Mailto list-unsubscribe feature as an alternative, your sender reputation can be better protected and all your recipients are able to have access to the unsubscribe functionality.

**Related pages:**

* To select a subdomain in the email channel configuration: [selecting a subdomain](/help/using/email/email-settings.md)
* For consent levels and an example: [Learn more about consent levels and see an example](/help/using/email/consent-level.md)
* To add a one-click opt-out link into the email body: [one-click opt-out link](/help/using/email/email-opt-out.md)
* To override the default consent logic: [consent policies](/help/using/action/consent.md)
* To define the URL tracking parameters appended to custom endpoints: [Learn how to set custom URL tracking](/help/using/email/url-tracking.md)

**Personas:**

* **admin:** Can keep or disable the Enable List-Unsubscribe option, which is enabled by default. Can uncheck one or both of the Mailto (unsubscribe) address and the One-click unsubscribe URL, which are enabled by default. Can select the Consent level from the corresponding drop-down list, either Channel or Identity. The page states that disabling the Enable List-Unsubscribe option means no one-click unsubscribe URL is displayed in the email header. Where: "Enable List unsubscribe".

**Onboarding:**

* **Level:** Experienced
* **First minimal step:** Select a subdomain from the list when configuring a new email channel configuration to display the Enable List-Unsubscribe option.
* **Success check:** If supported by the recipients' email client, the email header includes a mailto and/or a URL that recipients can use to unsubscribe from your mailing list.

+++

<!-- ai-section-version: 1 | source-hash: ce1a8779 -->
