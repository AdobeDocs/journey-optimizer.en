---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to record and honor your customers' channel and topic preferences in Journey Optimizer through consent policies, so that Journey Optimizer only targets customers based on their choices while respecting their consent.

**Intents:**

* Retrieve customers' consent to opt in or out for any native outbound channel.
* Ask customers which topics they wish to subscribe to.
* Define preference attributes at the profile level in a Profile-enabled dataset.
* Create a web page or a Journey Optimizer landing page to capture customers' preferences.
* Create a custom consent policy in Adobe Experience Platform based on preference attributes.
* Leverage the consent policy in journeys and campaigns through channel configurations or journey custom actions.

**Glossary:**

* **Consent policy** *(product-specific)*: a custom policy created in Adobe Experience Platform from the Privacy > Policies menu with the Consent policy type and a configured condition, and leveraged in Journey Optimizer through channel configurations or journey custom actions.
* **Preference attributes**: attributes defined with the Boolean operator at the profile level, captured in the schema of a Profile-enabled dataset and mapped to the unified customer profile.
* **Consent event**: the event triggered by each update a customer makes on the preference page, saved against the corresponding profile attributes (`true` for opted-in, `false` for opted-out) by ingesting the data into the Profile-enabled dataset schema.
* **Upper brand**: the brand level at which profile data, and therefore the collected preferences, are stored.

**Guardrails:**

* The supported channels for retrieving consent to opt in or out are Email, Push, Mobile messages and InApp.
* Consent takes precedence over preferences.
* Make sure that the domain of the landing page being used belongs to the upper brand and not to a sub-brand.

**Prerequisites and permissions:**

* This capability, and consent policies, are currently only available for organizations that have purchased the Adobe **Healthcare Shield** or **Privacy and Security Shield** add-on offerings.
* Preference attributes must be present in the profile data to make use of consent policies, so you must define them at the profile level (step 1 of the procedure).

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer.
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Experience Platform, Platform.
* Canonical name: Mobile message — variants: SMS.
* Canonical name: Adobe Experience Platform Web SDK.
* Do not confuse: "consent" ≠ "preferences". Consent is the opt-in or opt-out choice for receiving communications; preferences are the channels and topics a customer selects.
* Do not confuse: "web page" (built with the Adobe Experience Platform Web SDK) ≠ "landing page" (a Journey Optimizer landing page that includes forms). Both are methods to capture customers' preferences.

**FAQ:**

* **Who can use this capability?** Organizations that have purchased the Adobe Healthcare Shield or Privacy and Security Shield add-on offerings.
* **Which channels are supported for retrieving consent to opt in or out?** Email, Push, Mobile messages and InApp.
* **Which takes precedence, consent or preferences?** Consent takes precedence over preferences.
* **How can I capture my customers' preferences?** Create a web page using the Adobe Experience Platform Web SDK, or use a Journey Optimizer landing page that includes forms.
* **With the example policy, are customers who do not have the Newsletter_Email attribute targeted?** Yes. Only customers whose value is set to `false` are excluded.
* **How do I use the consent policy in Journey Optimizer?** Leverage it using channel configurations or journey custom actions, then use these in your journeys and campaigns.

**Examples:**

* Subscription topics: target customers through journeys and campaigns based on their preferences across *Newsletters*, *Offers*, and *New Product Launches*, with the preference attributes *Newsletter_Email*, *Offers_Push* and *New Product Launches* (Boolean, true/false).
* Channel consent: create a consent policy in Experience Platform to exclude customers who have not consented to receive communication for a given channel, then apply it in Journey Optimizer using an email channel configuration.
* Profile update: a user who agreed to receive push offers but does not want to receive email newsletters has the corresponding profile attributes updated accordingly.
* Consent policy condition, to send communications only to customers who have not opted out from receiving email newsletters: If Marketing action equals Email, Then Newsletter_Email does not exist false Or Newsletter_Email not equals false.
* Consent precedence: a customer whose preferred channel is email and who agreed to receive newsletters, but who opted out from receiving any communications, cannot be targeted by an email newsletter.

**Best practices:**

* To learn how consent and contact preferences can be collected, processed, and filtered in Experience Platform, you are recommended to read the Experience Platform documents listed on the page (consent schema field groups, the Consent and Preference field group, and custom preference fields).

**Related pages:**

* To learn about consent policies and how to apply them through channel configurations or journey custom actions: [consent policies](/help/using/action/consent.md)
* For the dataset whose schema captures the preference attributes: [dataset](/help/using/data/get-started-datasets.md)
* To learn about the profile the preference attributes are mapped to: [unified customer profile](/help/using/audience/get-started-profiles.md)
* To capture preferences with a Journey Optimizer landing page: [landing page](/help/using/landing-pages/create-lp.md)

**Personas:**

* **developer:** Can define preference attributes with the Boolean operator at the profile level, such as Newsletter_Email and Offers_Push, in a Profile-enabled dataset schema. The page states that each consent event is saved against the profile attributes, `true` for opted-in and `false` for opted-out. Where: "Record and honor preferences".
* **admin:** Can create a custom policy from the Privacy > Policies menu in Adobe Experience Platform, choose the Consent policy type and configure a condition. The page states that consent policies are currently only available for organizations that have purchased the Healthcare Shield or Privacy and Security Shield add-on offerings. Where: "Record and honor preferences".

**Onboarding:**

* **Level:** Experienced
* **First minimal step:** Define preference attributes with the Boolean operator at the profile level.
* **Success check:** The corresponding profile is updated with the preference attributes, `true` for opted-in and `false` for opted-out.
* **Next:** Once you have created the consent policy, to leverage it in Journey Optimizer using channel configurations or journey custom actions: [channel configurations](/help/using/action/consent.md)

+++

<!-- ai-section-version: 1 | source-hash: 4b77cc66 -->
