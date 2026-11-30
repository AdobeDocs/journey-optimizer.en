---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to stop email open tracking for individual recipients who opted out, while keeping it active for everyone else, by recording the preference on the customer profile in Adobe Experience Platform and turning on **[!UICONTROL Honor open tracking consent]** in email channel configurations.

**Intents:**

* Understand how channel-level and identity-level open tracking preferences are applied to a delivery
* Populate open tracking preferences in the `consents` object of customer profiles
* Verify that the merged profile contains the expected tracking values
* Enable **[!UICONTROL Honor open tracking consent]** in an email channel configuration
* Apply the option to existing transactional messages, campaigns, and journeys
* Validate the behavior with controlled test profiles before going live

**Glossary:**

* **Email open tracking consent**: A recipient-level preference that lets open tracking remain enabled for a campaign while being disabled for recipients who explicitly opted out. It does not affect the recipient's eligibility to receive the email *(product-specific)*
* **[!UICONTROL Honor open tracking consent]**: An option in the **[!UICONTROL Open tracking]** section of an email channel configuration. It is off by default *(product-specific)*
* **Consents and Preferences field group**: The field group of the **XDM Individual Profile** class that holds the `consents` object, including `tracking.email.open`. Adobe defines and maintains the field, including `tracking.email.open`, so you do not need to create custom fields
* **Channel-level preference**: A preference stored at `consents.tracking.email.open.val` that covers every email address on the profile
* **Identity-level preference**: A preference stored under `consents.idSpecific[namespace][emailAddress].tracking.email.open.val` that applies to one email address. The first key is an identity namespace known to Experience Platform Identity Service, and the second key is the identity value, such as an email address
* **`val`**: The required property of the `open` object when the object is present. `"n"` records an explicit opt-out and `"y"` records an explicit opt-in. Values must be lowercase
* **`time`**: An optional property holding the date and time, in ISO 8601 format, when the preference was collected or changed
* **`reason`**: An optional property holding the reason for the opt-out
* **Tracking preferences** versus **marketing preferences**: Two independent sets of fields. A marketing opt-in does not populate a tracking preference, and it does not count as one

**Guardrails:**

* **[!UICONTROL Honor open tracking consent]** is off by default.
* The option is not available for high-throughput transactional email configurations, and high-throughput transactional messaging is excluded.
* You need the **[!UICONTROL Manage messages presets]** permission to edit channel configurations.
* Only an explicit lowercase `"n"` disables open tracking. A `"y"`, a missing value, or any other value, such as `"dn"`, `"p"`, or `"u"`, leaves the existing open tracking behavior of the message unchanged.
* An explicit `"n"` at the channel level, or at the level of the identity selected for delivery, suppresses open tracking. An identity-level `"y"` never overrides a channel-level `"n"`.
* While the option is off, the tracking preferences have no effect on existing open tracking behavior. Turning the option on never enables open tracking for a message that already has it disabled.
* The feature controls email open tracking only. It does not affect click tracking, unsubscribe preferences, third-party tracking, or other remote images in an email.
* Allowing tracking does not make an ineligible message eligible, and denying tracking does not unsubscribe a recipient or exclude them from delivery.
* The preference is evaluated when a message is prepared for a supported delivery. A subsequent change does not modify emails that were already delivered, and it does not delete tracking data that was previously collected.
* The option relies on the preferences you populate on profiles. It does not collect or backfill those choices, and it does not create a preference center control.
* Turning the option off restores the previous open tracking behavior. It is not a way to enforce an opt-out.
* A missing value is not a recorded opt-in.
* For Orchestrated campaigns, the consent values must also be present in the profile data used for campaign execution.
* A preference set for one email address does not carry over to another address on the same profile.
* The time property by itself does not guarantee that a value wins a merge conflict.
* Transactional messages must be republished once after the option is turned on. Until they are republished, the open tracking consent is not honored for them.
* A marketing campaign send already in progress finishes with the previous setting. A marketing journey with a read audience run already in progress finishes with the previous setting, and the journey must be republished for future runs.

**Terminology:**

* Canonical name: Honor open tracking consent — variants: email open tracking consent, open tracking consent
* Canonical name: XDM Individual Profile — Acronym: XDM (Experience Data Model)
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Experience Platform
* Do not confuse: "channel-level" preference (whole profile) ≠ "identity-level" preference (one email address)
* Do not confuse: "tracking preferences" ≠ "marketing preferences"
* Do not confuse: "email open tracking" (controlled by this feature) ≠ click tracking, unsubscribe preferences, third-party tracking, and other remote images in an email (not affected)
* Do not confuse: "Marketing campaigns: scheduled" (no action needed) ≠ "Marketing campaigns: send already in progress" (finishes with the previous setting)
* Do not confuse: "Marketing journeys: event-based" (no action needed) ≠ "Marketing journeys: read audience" (republish for future runs)

**FAQ:**

* **Q: What does Honor open tracking consent do?** — When enabled, open tracking is turned off for recipients who recorded an explicit opt-out at the channel level or for the email address selected for delivery. Delivery of the email is not affected.
* **Q: Which value records an opt-out?** — A lowercase `"n"` in the `val` property. A `"y"`, a missing value, or any other value leaves the existing open tracking behavior of the message unchanged.
* **Q: Where is the preference stored?** — In the **Consents and Preferences** field group of the **XDM Individual Profile** class, under the `consents` object, at the channel level, the identity level, or both. You do not need to fill in both levels.
* **Q: What happens if the channel level is `"n"` and the identity level is `"y"`?** — Open tracking is suppressed, because an identity-level `"y"` never overrides a channel-level `"n"`.
* **Q: Do I need to edit my email activities in journeys and campaigns after enabling the option?** — No. You do not need to edit the email activities. For transactional messages, republish them once. For marketing journeys with a read audience, republish the journey for future runs.
* **Q: Does turning the option off enforce an opt-out?** — No. Turning the option off restores the previous open tracking behavior.

**Personas:**

* **admin:** Can turn on Honor open tracking consent in the Open tracking section of an email channel configuration, under Channels > General settings > Channel configurations. Editing channel configurations needs the Manage messages presets permission. The page states that the option is off by default and is not available for high-throughput transactional email configurations. Where: "Enable the option in email channel configurations".

**Onboarding:**

* **Level:** Experienced
* **First minimal step:** Populate the open tracking preferences on customer profiles in Adobe Experience Platform, at the channel level with consents.tracking.email.open.val or at the identity level, through your existing consent data ingestion process.
* **Success check:** Test profiles show the values at the new tracking paths, eligible messages are still delivered, and recipients who opted out have no active Journey Optimizer open tracking in the test messages.

+++

<!-- ai-section-version: 1 | source-hash: 98a74b53 -->
