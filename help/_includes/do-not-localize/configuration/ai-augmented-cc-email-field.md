---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** The page explains how to add a visible CC (carbon copy) field to emails sent by Journey Optimizer through journeys and campaigns, configured at the channel configuration level, how it differs from BCC, and its recommendations and limitations.

**Intents:**

* Enable the CC email option in an email channel configuration.
* Set the CC email field with a hardcoded value, a profile attribute or a contextual attribute.
* Use personalization in the CC email field.
* Add or change the CC field when editing an existing email channel configuration.
* Choose between CC and BCC for a copy of the email.

**Glossary:**

* **CC (carbon copy) field** *(product-specific)*: An optional field, configured at the channel configuration level, that sends a copy of the email to an additional address that is visible to the primary recipient.
* **Hardcoded value**: A CC email field value that can be a fixed email address.
* **Profile attribute**: A CC email field value taken from the profile, such as the relationship manager email address available in the profile.
* **Contextual attribute** *(product-specific)*: A CC email field value retrieved from the API payload, which must include the context variable `context.channel.email.ccvalues` with the CC address value passed as a string.

**Guardrails:**

* CC feature usage is counted against the number of messages you are licensed for (your entitled message volume).
* You can only define one email address in the CC email field.
* You can specify any external address in correct format, except an email address defined on a subdomain delegated to Adobe.
* If there are multiple values for the CC field, for example when using a profile attribute or expression that resolves to several addresses, only the first value is used for sending the email.
* If the CC value is invalid or missing at send time (for example an empty context variable), the CC copy is skipped; the primary recipient still receives the email.
* When you edit an existing email channel configuration and add or change the CC field, you can only use a hardcoded CC email address or a context variable (for API-triggered use).
* When editing an existing email channel configuration, you cannot add new profile attributes to the CC email field. You must create a new channel configuration.
* The CC email address is not checked against consent or suppression.
* Messages may be delivered to the CC email address before the target recipients.
* CC messages can be sent even though the original messages may have bounced.
* Opens, clicks, and other engagement from CC recipients are included in email reporting metrics.

**Applicability:**

* A contextual attribute (context variable) in the CC email field: applies to API-triggered campaigns only.
* A channel configuration with the CC set using a context variable, used in a journey or an action campaign: does not apply; the email is sent to the primary recipient only and no copy is sent to the CC address.

**Terminology:**

* Canonical name: Carbon copy — Acronym: CC
* Canonical name: CC email field — variants: CC field, CC email
* Canonical name: CC email address — variants: CC address
* Canonical name: Personally identifiable information — Acronym: PII
* Do not confuse: "CC" ≠ "BCC". The CC email field supports personalization; BCC does not.

**FAQ:**

* **When should I use BCC instead of CC?** If you need to keep copies where the address must not be visible to the recipient for archival or compliance purposes, use BCC instead of CC.
* **Are attachments sent to the CC address?** Yes. Any attachment included in the message is sent to both the primary recipient and the CC address.

**Examples:**

* Prohibited CC address: if you delegated the *marketing.luma.com* subdomain to Adobe, any address like *abc@marketing.luma.com* is prohibited.
* Personalized CC: use one channel configuration for many scenarios and send the copy to the right person per recipient, for example their relationship manager. For API-triggered campaigns, CC the address relevant to a specific event or transaction.

**Best practices:**

* Only enable CC where you need visible CC recipients, and check your contract for licensed volumes.
* Make sure the CC address has enough reception capacity to store all the emails that are sent using the current channel configuration.
* CC emails must be processed by a system capable of storing securely personally identifiable information (PII) when applicable. Make sure the CC address is correct and secure the access to messages.
* The inbox used for CC should be properly managed for space and delivery. If the inbox returns bounces, some emails may not be received.
* Do not open or select through the emails sent to the CC address, as it is taken into account in the total opens and clicks from the send analysis, which could cause miscalculations in reports.
* Do not mark messages as spam in the CC inbox, as it will impact all the other emails sent to this address.
* Do not select the unsubscribe link in the emails sent to the CC address, as you will immediately unsubscribe the To recipient of the email.
* Use CC in line with your sending practices and recipient expectations. Excessive use of CC can affect deliverability.

**Related pages:**

* For channel configurations, where the CC field is configured: channel configuration (configuration/channel-surfaces.md)
* For copies where the address must not be visible to the recipient: BCC (configuration/archiving-support.md)
* To configure the CC field: email channel configuration (email/email-settings.md)
* For attachments sent to the primary recipient and the CC address: attachment (email/pdf-attachments.md)
* To add or change the CC field in an existing configuration: edit an email configuration (configuration/channel-surfaces.md)
* For profile attributes that cannot be added when editing: profile attributes (personalization/personalization-build-expressions.md)
* To add new profile attributes to the CC email field: new channel configuration (configuration/channel-surfaces.md)
* For original messages that may have bounced: Suppression list (reports/suppression-list.md)
* For report miscalculations caused by CC opens and clicks: Get started with all time report (reports/report-gs-cja.md)
* To limit the deliverability impact of CC: deliverability best practices (reports/deliverability.md)

**Personas:**

* **admin:** Can enable the CC email option in the email channel configuration and set it with a hardcoded value, a profile attribute or a contextual attribute. Can specify any external address in correct format, except an email address defined on a subdomain delegated to Adobe. The page states that only one email address can be defined. Where: "Enable CC email".

**Onboarding:**

* **Level:** Experienced
* **First minimal step:** Configure the CC field in the email channel configuration.

+++

<!-- ai-section-version: 1 | source-hash: e3b786bd -->
