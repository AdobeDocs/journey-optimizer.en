---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** The page explains how to add unsubscribe options to emails sent from journeys or campaigns: a one-click unsubscribe URL in the email header, a one-click opt-out link in the email content, or a link to an opt-out landing page (two-step opt-out).

**Intents:**

* Add a one-click unsubscribe URL in the email header with the Enable List-Unsubscribe option at the channel configuration level.
* Insert a link of type One click Opt-out into the email content, enter the URL of the confirmation landing page, and select the Channel or Identity opt-out level.
* Add an unsubscribe link to an opt-out landing page by selecting Landing page from the Type drop-down list, or External Opt-out/Unsubscription for an external landing page.
* Implement the Subscription API call so that recipients who submit their choice from an external landing page are opted out.
* Check in Experience Platform, in the Attributes tab of a profile, that the value for choice has changed to no.
* Understand the sequence of events of the landing page opt-out flow.
* Compare the three opt-out methods (one-click unsubscribe URL in the email header, one-click opt-out link in the email content, two-step opt-out through a landing page) and where each one is set.

**Glossary:**

* **One-step opt-out** *(product-specific)*: An auto-generated one-click unsubscribe URL and mailto address in the email header, configured in the email configuration settings, or a one-click opt-out URL included in the email body.
* **One-click list unsubscribe URL** *(product-specific)*: An unsubscribe link or button displayed next to the email sender information that lets recipients instantly opt out of your mailing lists with a single click.
* **One click Opt-out** *(product-specific)*: The type of link to select to insert a one-click opt-out link into the email content. You enter the URL of the landing page where the user is redirected once unsubscribed, which confirms that opting out was successful.
* **Channel (opt-out level)** *(product-specific)*: The opt-out applies to future messages sent to the profile's target (email address) for the current channel. If several targets are associated with a profile, the opt-out applies to all targets (email addresses) in the profile for that channel.
* **Identity (opt-out level)** *(product-specific)*: The opt-out applies to future messages sent to the specific target (email address) being used for the current message.
* **Compare opt-out methods** *(product-specific)*: A table on the page that compares the three methods. One-click unsubscribe URL in the email header: recipients opt out with a single click from a link or button displayed next to the sender information; set with the Enable List-Unsubscribe option in the channel configuration. One-click opt-out link in the email content: recipients opt out with one click from a link in the email body, then land on a confirmation page of your choice; set with the One click Opt-out link type in the Email Designer. Two-step opt-out through a landing page: recipients click the opt-out link, then confirm their unsubscription on a landing page that you create and publish; set with an unsubscription link in your message that points to your landing page.
* **Two-step opt-out**: The standard opt-out mechanism. The subscriber clicks the opt-out link in an email, then is redirected to an opt-out landing page to confirm their unsubscription.
* **Subscription API call** *(product-specific)*: A POST call implemented through Adobe Developer to update the corresponding profiles' preferences when recipients submit their choice from an external landing page. Endpoint: `https://platform.adobe.io/journey/imp/consent/preferences`.
* **params**: Query parameter of the Subscription API call that contains the encrypted payload. It is included into the third-party landing page URL sent to the recipient.
* **pid**: Query parameter of the Subscription API call that contains the encrypted profile ID. It is included into the third-party landing page URL sent to the recipient.
* **Landing page opt-out flow**: The events expected to occur in order for the flow to complete successfully: Click (the recipient clicks the unsubscribe link in the email), Visit (the landing page loads and is displayed), Submit (the recipient submits the opt-out form by clicking the unsubscribe button on the landing page), Unsubscribe (the system processes the request and redirects the recipient to a confirmation message screen), and Consent update (the profile data is updated with the consent in profile attributes through the API call, which excludes the profile from future email sends).

**Guardrails:**

* When sending messages from journeys or campaigns, you must always ensure that customers can unsubscribe from future communications.
* All marketing messages must include an opt-out link. This is not required for transactional messages. The message category, Marketing or Transactional, is defined at the channel configuration level and when creating the message.
* In the landing page opt-out flow, clicking the unsubscribe link in the email only opens the landing page. The recipient must submit the form by clicking the opt-out button in the landing page to complete the unsubscription and update their profile consent.
* Occasionally, unsubscribe events may take longer to reflect at the profile level due to downstream data processing.

**Prerequisites and permissions:**

* To set up a two-step opt-out mechanism, you must create your own unsubscription landing pages: you must create and publish an opt-out landing page, and add an unsubscription link in your email messages with a link to the landing page.
* The first landing page is linked from your message and must contain a call-to-action button. A confirmation message should display when the user clicks the button.
* With an external landing page, you must implement the Subscription API call so that the information is sent to Adobe Journey Optimizer when a recipient has unsubscribed.
* Header requirements of the Subscription API call: x-api-key, x-gw-ims-org-id, x-sandbox-name, and authorization (user token from your technical account).

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Experience Platform
* Canonical name: Opt-out link — variants: unsubscribe link, unsubscription link
* Canonical name: List-Unsubscribe — variants: List unsubscribe

**FAQ:**

* **Do transactional messages need an opt-out link?** No. All marketing messages must include an opt-out link; this is not required for transactional messages.
* **What happens to profiles once they unsubscribe?** Once unsubscribed, the profiles are automatically removed from the audience of future marketing messages.
* **How can I check that a profile's choice has been updated?** In Experience Platform, browse to that profile. In the Attributes tab, the value for choice has changed to no.
* **Which URL is used for the unsubscribe link in the email header when the email content has a one-click opt-out link?** If you enabled the List-Unsubscribe option at the channel configuration level and have the default One-click unsubscribe URL option unchecked, the landing page URL entered for the one-click opt-out link is also used when users click the unsubscribe link in the email header.
* **Does clicking the unsubscribe link complete a two-step opt-out?** No. Clicking the unsubscribe link in the email only opens the landing page. The recipient must submit the form by clicking the opt-out button in the landing page.
* **Can I personalize the links of a one-click opt-out link?** Yes. When you enter the URL of the landing page for a one-click opt-out link, you can personalize your links.

**Troubleshooting:**

* **A step of the landing page opt-out flow is missing or occurs out of order:** This may indicate an issue with the opt-out implementation that should be investigated.

**Examples:**

* Request body of the Subscription API call: a `marketing` array with one object where `"type": "email"`, `"choice": "no"` and `"scope": "channel"`.

**Related pages:**

* For privacy and opt-out management: [Learn more about privacy & opt-out management](/help/using/privacy/opt-out.md)
* To define the message category at the channel configuration level: [channel configuration](/help/using/email/email-settings.md)
* To manage the List unsubscribe option: [Configure List unsubscribe](/help/using/email/list-unsubscribe.md)
* To insert a link in the email content: [insert a link](/help/using/email/message-tracking.md)
* For personalized URLs: [Personalization syntax](/help/using/personalization/personalization-syntax.md)
* For consent levels and how to choose one: [Learn more about consent levels and how to choose one](/help/using/email/consent-level.md)
* To create a landing page in Adobe Journey Optimizer to manage unsubscriptions: [Landing page use cases](/help/using/landing-pages/lp-use-cases.md)

**Personas:**

* **marketer:** Can insert a link of type One click Opt-out into the email content and select the Channel or Identity opt-out level. Can add a link of type Landing page and select an opt-out landing page, or select External Opt-out/Unsubscription for an external landing page. The page states that all marketing messages must include an opt-out link. Where: "Email opt-out management".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Access your email content and insert a link.
* **Success check:** In Experience Platform, in the Attributes tab of the profile, the value for choice has changed to no.

+++

<!-- ai-section-version: 2 | source-hash: 8d1f0d83 -->
