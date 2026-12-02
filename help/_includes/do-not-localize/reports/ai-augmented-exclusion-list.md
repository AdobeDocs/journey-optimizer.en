---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how the Exclusions metric is counted in campaign reports and lists the exclusion reasons that prevent messages from being sent, with their error codes and channels.

**Intents:**

* Understand how the Exclusions metric is counted in campaign reports.
* Identify an exclusion reason with its error code, channel and explanation.
* Find the field that stores the exclusion reason in the message feedback events.
* Find the fields of the message feedback events in the AJO schemas.

**Glossary:**

* **Exclusions** *(product-specific)*: in campaign reports, the metric calculated as Unique Exclusions + Duplicate Exclude Events. When a profile is excluded multiple times, each event is counted in the Exclusions total.
* **Exclusion reason** *(product-specific)*: stored in the `messageExclusion.reason` field of the message feedback events. In the Exclusion reasons list, the channel of an exclusion reason is All Channels, DirectMail, Email, InApp, Push, SMS or Web.

**Guardrails:**

* When using a production certificate, the `pushNotificationDetails.platform` attribute in the user profile must be set to `apns`; when using a sandbox certificate, set it to `apnsSandbox`. A mismatch between the platform attribute and the certificate type triggers the PushNoValidTokenFoundForApps exclusion.
* The UnsubscribeLinkNotValid exclusion (error code 050081, Email) is generated when the List-Unsubscribe mailTo subject length is greater than the RFC limit of 998 characters.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO
* Synonyms: "Duplicate Exclude Events" = "duplicate exclusion events"

**FAQ:**

* **Why can the sum of Delivered and Exclusions exceed the targeted audience size in campaign reports?** Duplicate exclusion events are included in the Exclusions count: when a profile is excluded multiple times, each event is counted. This behavior is expected.
* **Where is the exclusion reason stored?** In the `messageExclusion.reason` field of the message feedback events.
* **Which exclusion reason is generated when delivery of a message results in violation of control rules?** ExcludedForControlRules (error code 050002, All Channels).
* **What triggers the PushNoValidTokenFoundForApps exclusion?** It is generated when no valid token is found for the targeted apps in the configuration. A mismatch between the `pushNotificationDetails.platform` attribute and the certificate type also triggers it.
* **What happens when one or more PDF attachments of an email encounter a permanent resolution or retrieval failure?** The AttachmentResolutionFailed exclusion (error code 050083, Email) is generated, and the affected email is excluded and is not sent.

**Troubleshooting:**

* In campaign reports, the sum of Delivered and Exclusions exceeds the original targeted audience size: duplicate exclusion events are included in the Exclusions count. This behavior is expected and reflects the way exclusion events are tracked.
* ExcludedForControlRules (error code 050002, All Channels): generated when delivery of the current message results in violation of control rules, for example the number of emails allowed in one month.
* ExperimentationHoldoutExclusion (error code 050018, All Channels): generated when the qualified Treatment for an Experiment is "Holdout".
* RuntimeDispatchError (error code 050301, All Channels): generic exclusion event for any Runtime dispatch error.
* RuntimeRenderingError (error code 050302, All Channels): generic exclusion event for any Runtime rendering error.
* EmailNoConsent (error code 050101, Email): generated when the user has opted out of receiving Marketing emails.
* EmailSuppressed (error code 050102, Email): generated when the target email is suppressed.
* DomainSuppressed (error code 050105, Email): generated when the domain of the targeted email is suppressed.
* EmailNotAllowed (error code 050103, Email): generated when the allowed list is enabled and the targeted email is excluded from the allowed list.
* NotAllowed (error code 050108, Email): generated when the allowed list is enabled and the targeted email is excluded from the allowed list.
* AttachmentResolutionFailed (error code 050083, Email): generated when one or more PDF attachments encounter a permanent resolution or retrieval failure. The affected email is excluded and is not sent.
* PushNoTokenFoundInProfile (error code 050030, Push): generated when the profile does not have push tokens.
* PushNoValidTokenFoundForApps (error code 050031, Push): generated when no valid token is found for the targeted apps in the configuration.
* PushNoConsent (error code 050111, Push): generated when the user has opted out of marketing push notifications.
* SMSNoConsent (error code 050104, SMS): generated when the user has opted out of marketing SMS.

**Examples:**

* Campaign report example: targeted audience 94,000 profiles; Delivered 69,000; Exclusions 37,000 (includes duplicate exclude events); total (Delivered + Exclusions) 106,000.

**Related pages:**

* To query the exclusions of a send: [Exclusion reporting](/help/using/configuration/allow-list.md)

**Personas:**

* **marketer:** Can read the Exclusions metric in campaign reports, where each exclusion event is counted when a profile is excluded multiple times. Can look up an exclusion reason with its error code, channel and explanation in the Exclusion reasons list. Can find the exclusion reason in the `messageExclusion.reason` field of the message feedback events. The page states that the sum of Delivered and Exclusions may exceed the original targeted audience size, and that this behavior is expected. Where: "How exclusions are counted in Campaign reports".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Look up the exclusion reason, its error code and its channel in the Exclusion reasons list.
* **Next:** To query the exclusions of a send: [Exclusion reporting](/help/using/configuration/allow-list.md)

+++

<!-- ai-section-version: 1 | source-hash: 6eb22dc8 -->
