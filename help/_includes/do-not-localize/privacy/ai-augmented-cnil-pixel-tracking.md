---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page describes the CNIL recommendation of April 14, 2026 on tracking pixels within emails and the Adobe Journey Optimizer controls, such as open tracking, link-level tracking, consent management, opt-out mechanisms and suppression, that may support customer compliance efforts.

**Intents:**

* Understand what the CNIL recommendation on email tracking pixels covers and when CNIL is expected to begin enforcement.
* Disable open tracking for a specific email by unchecking the Email opens option when creating the message in a journey or campaign.
* Have Journey Optimizer honor each recipient's open tracking consent at send time instead of disabling open tracking for an entire message.
* Set the tracking mode of each link in the Links panel of the Email Designer, for example Never, so that certain URLs are not tracked even when message-level tracking is enabled.
* Give recipients ways to opt out: one-click unsubscribe in the email header, a one-click opt-out link in the email body, and a preference center built with landing pages.
* Use consent policies and the suppression list to control which profiles receive communications.

**Glossary:**

* **CNIL:** *Commission Nationale de l'Informatique et des Libertés*, France's data protection authority, which published a recommendation on the use of tracking pixels within emails.
* **Email tracking pixel:** A 1x1 transparent image embedded in the HTML of an email. When the recipient's email client loads the image, the pixel pings a server that records data such as a timestamp, device type, email client, and sometimes an IP address for approximate location. The log is tied to the recipient's record, allowing marketers to see whether an email is opened.
* **Email type** *(product-specific)*: The classification of every email channel configuration as either Marketing or Transactional, set at the channel configuration level. It determines whether subscriber consent is required before sending and informs which consent checks are applied before delivery.
* **Marketing emails** *(product-specific)*: Promotional communications sent to opted-in subscribers. User consent is required. They respect suppression and opt-out preferences automatically.
* **Transactional emails** *(product-specific)*: Non-commercial communications, for example order confirmations or password resets. They can be sent to profiles who have unsubscribed from marketing communications, subject to applicable law.
* **Email opens** *(product-specific)*: A tracking option in the message properties panel that controls whether the open-tracking pixel is included in the email. When it is disabled, it prevents open tracking data from being collected for that delivery.
* **Click on email** *(product-specific)*: A tracking option in the message properties panel that controls whether link clicks are tracked.
* **Tracking modes for links** *(product-specific)*: Set for each link in the Links panel of the Email Designer. Tracked activates tracking on the URL. Opt out designates the URL as an opt-out or unsubscription URL. Mirror page designates the URL as a mirror page link. Never means tracking is never activated for the URL, regardless of message-level settings.
* **`consents.marketing.email.val`** *(product-specific)*: The primary email marketing consent field of the Adobe Experience Platform Consent and Preferences schema. A value of `y` indicates opt-in and `n` indicates opt-out.
* **Enable List-Unsubscribe** *(product-specific)*: An option of the email channel configuration. When it is turned on, a one-click unsubscribe URL and mailto address are automatically added to the email header, so recipients can opt out directly from their email client without clicking into the email body.
* **One-click opt-out link** *(product-specific)*: A link that authors insert in the email content using the Email Designer. When a recipient clicks it, their preference is updated immediately. Its scope is either Channel level (opts the profile out of all future email communications across the channel) or Identity level (opts out the specific email address used in the current message only).
* **Preference center** *(product-specific)*: A landing page built with the native landing page capability of Adobe Journey Optimizer, where subscribers can manage their communication and tracking preferences. Submitted choices are written back to their AEP profile attributes in the Consent and Preferences field group.
* **Consent policies** *(product-specific)*: Policies that organizations create and enforce so that only profiles meeting specific consent criteria receive communications. They can be associated with channel configurations via marketing actions.
* **Suppression list** *(product-specific)*: A list automatically managed by Adobe Journey Optimizer that includes email addresses resulting in hard bounces, soft bounces, or spam complaints. Profiles on the suppression list are excluded from future marketing sends.

**Guardrails:**

* The page is for informational purposes only. It is not legal advice and does not warrant compliance with applicable law. Each customer is responsible for determining and complying with their obligations under applicable law.
* CNIL provided a three-month period from the date of the recommendation for companies to inform email recipients of the presence of the tracking pixels, their purpose, and their right to opt out. CNIL is expected to begin enforcement activities after July 14, 2026.
* The Email opens option and the Click on email option are enabled by default.
* The Enable List-Unsubscribe option is enabled by default for new channel configurations.
* An empty value of `consents.marketing.email.val` is treated as consent by default. This default can be changed at onboarding.
* When authoring an email in a journey or campaign, authors must select a channel configuration whose email type matches the nature of the communication.

**Terminology:**

* Canonical name: Commission Nationale de l'Informatique et des Libertés — Acronym: CNIL — variants: France's data protection authority
* Canonical name: Adobe Experience Platform — Acronym: AEP
* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Email tracking pixel — variants: tracking pixel, open-tracking pixel, 1x1 pixel

**FAQ:**

* **When did CNIL publish its recommendation on tracking pixels within emails?** On April 14, 2026. CNIL is expected to begin enforcement activities after July 14, 2026.
* **How do I disable open tracking for a specific email?** Uncheck the Email opens option when creating your message. When disabled, the option prevents open tracking data from being collected for that delivery.
* **Can I respect each recipient's open tracking consent instead of disabling open tracking for the whole message?** Yes. You can have Journey Optimizer honor each recipient's open tracking consent at send time, without excluding them from an otherwise eligible email send.
* **What happens when a recipient opts out through one of the opt-out mechanisms?** The profile's `consents.marketing.email.val` attribute is updated to `n` in Adobe Experience Platform, and the profile is immediately excluded from future marketing email sends in journeys and campaigns. The opt-out information is stored in the AEP Consent Service Dataset, and Journey Optimizer performs a consent check at the channel level before each send, ensuring opted-out profiles do not receive marketing communications.
* **What does reporting show when Email opens tracking is disabled for a message?** Open data is not collected for that delivery. Reporting reflects clicks and other engagement signals only.
* **Can I manage suppression programmatically?** Yes. The Journey Optimizer Suppression REST API provides additional programmatic control over outgoing messages, enabling organizations to manage suppression and allowlist behavior via API.

**Examples:**

* For CNIL compliance scenarios, a preference center landing page can be linked from the email footer, distinct from the unsubscribe link, so that recipients can manage their tracking preferences independently of their subscription status.

**Best practices:**

* For in-scope organizations, review open tracking settings for all active journeys and campaigns before the enforcement date.

**Related pages:**

* To set the email type of a channel configuration: [channel configuration](/help/using/email/email-settings.md)
* To track your messages and manage tracking in the Email Designer: [Learn how to track your messages](/help/using/email/message-tracking.md)
* To honor each recipient's open tracking consent: [Learn how to honor email open tracking consent](/help/using/email/open-tracking-consent.md)
* To configure one-click unsubscribe in the email header: [Learn how to configure List-Unsubscribe](/help/using/email/list-unsubscribe.md)
* To add a one-click opt-out link in the email body: [Learn how to add a one-click opt-out link](/help/using/email/email-opt-out.md)
* To build a preference center: [Learn how to manage your customers' preferences](/help/using/action/preference-center.md)
* For opt-out management: [Learn more about opt-out management](/help/using/privacy/opt-out.md)
* To work with consent policies: [Learn how to work with consent policies](/help/using/action/consent.md)
* To manage the suppression list: [Learn how to manage the suppression list](/help/using/configuration/manage-suppression-list.md)
* For open and click metrics: [Live reports](/help/using/reports/live-report.md)
* For open and click metrics in Customer Journey Analytics: [Customer Journey Analytics reports](/help/using/reports/report-gs-cja.md)

**Personas:**

* **marketer:** Can disable open tracking for a specific email by unchecking the Email opens option when creating the message in a journey or campaign. Can set the tracking mode of each link individually in the Links panel of the Email Designer. Can insert a one-click opt-out link directly in the email content using the Email Designer. The page states that the Email opens option and the Click on email option are enabled by default. Where: "Open tracking controls".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Uncheck the Email opens option when creating your message to disable open tracking for that email.
* **Success check:** Open data is not collected for that delivery, and reporting reflects clicks and other engagement signals only.

+++

<!-- ai-section-version: 1 | source-hash: a40a7674 -->
