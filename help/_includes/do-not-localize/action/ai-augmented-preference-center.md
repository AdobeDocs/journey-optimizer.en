---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to record and honor your customers' channel and topic preferences through consent policies, so that Journey Optimizer only targets customers based on their choices while respecting their consent.

**Intents:**

* Create a consent policy in Experience Platform to exclude customers who have not consented to receive communication for a given channel, then apply it in Journey Optimizer using an email channel configuration.
* Define preference attributes with the Boolean operator at the profile level for subscription topics such as Newsletters, Offers and New Product Launches.
* Create a page to capture your customers' preferences, either a web page built with the Adobe Experience Platform Web SDK or a Journey Optimizer landing page that includes forms.
* Create a custom policy in Adobe Experience Platform from the Privacy > Policies menu, choose the Consent policy type and configure a condition.
* Leverage the consent policy in Journey Optimizer using channel configurations or journey custom actions, and use them in your journeys and campaigns to make sure your customers' preferences are honored.

**Glossary:**

* **Preference attributes:** Attributes defined with the Boolean operator at the profile level (for example Newsletter_Email, Offers_Push and New Product Launches). They are captured in the schema of a Profile-enabled dataset and mapped to the unified customer profile.
* **Consent event:** Event triggered by each action of a customer who updates their preferences by selecting or deselecting checkboxes on the page created to capture their preferences. It is saved against the corresponding profile attributes (`true` for opted-in, `false` for opted-out) by ingesting the data into the Profile-enabled dataset schema.
* **Consent policy** *(product-specific)*: A custom policy of the Consent policy type created in Adobe Experience Platform, for example to exclude customers who have not consented to receive communication for a given channel.

**Guardrails:**

* Consent takes precedence over preferences: if a customer opted out from receiving any communications from you, they cannot be targeted by an email newsletter that you are sending, even if their preferred channel is email and they agreed to receive newsletters.
* For retrieving your customers' consent to opt in or out for a native outbound channel, the supported channels are Email, Push, Mobile messages and InApp.
* When you use a Journey Optimizer landing page to capture preferences, make sure that the domain of the landing page belongs to the upper brand and not to a sub-brand, because the preferences collected are stored in the profile data, which is at the upper-brand level.

**Prerequisites and permissions:**

* This capability, and consent policies, are currently only available for organizations that have purchased the Adobe Healthcare Shield or Privacy and Security Shield add-on offerings.
* To make use of consent policies, preference attributes must be present in the profile data, which is why you must define these attributes at the profile level.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Experience Platform, Platform
* Canonical name: Mobile message — variants: Mobile messages, SMS

**FAQ:**

* **Which channels are supported for retrieving customers' consent to opt in or out?** The supported channels are Email, Push, Mobile messages and InApp.
* **Can a customer who opted out from receiving any communications be targeted by an email newsletter?** No. Consent takes precedence over preferences, even if the customer indicated that their preferred channel is email and that they agreed to receive newsletters.
* **How can I capture my customers' preferences?** Create a web page using the Adobe Experience Platform Web SDK, or use a Journey Optimizer landing page that includes forms to capture your customers' preferences through profile data.
* **What happens when a customer updates their preferences on the page?** Each action triggers a consent event that is saved against the corresponding profile attributes (`true` for opted-in, `false` for opted-out) by ingesting the data into the Profile-enabled dataset schema.
* **How do I leverage a consent policy in Journey Optimizer?** Use channel configurations or journey custom actions, then use these channel configurations or custom actions in your journeys and campaigns.
* **Who can use this capability?** Organizations that have purchased the Adobe Healthcare Shield or Privacy and Security Shield add-on offerings.

**Examples:**

* Subscription topics Newsletters, Offers and New Product Launches with the preference attributes Newsletter_Email - Boolean (true/false), Offers_Push - Boolean (True/False) and New Product Launches - Boolean (True/False).
* To send communications only to your customers who have not opted out from receiving email newsletters, create a custom policy with the condition: If Marketing action equals Email, Then Newsletter_Email does not exist false Or Newsletter_Email not equals false. Customers who do not have the Newsletter_Email attribute are also targeted; only customers whose value is set to `false` are excluded.

**Related pages:**

* To learn about consent policies: [consent policies](/help/using/action/consent.md)
* To apply a consent policy using an email channel configuration: [channel configurations](/help/using/action/consent.md#surface-marketing-actions)
* To leverage a consent policy using journey custom actions: [journey custom actions](/help/using/action/consent.md#journey-custom-actions)
* For the Profile-enabled dataset that captures preference attributes: [dataset](/help/using/data/get-started-datasets.md)
* For the unified customer profile that preference attributes are mapped to: [unified customer profile](/help/using/audience/get-started-profiles.md)
* To capture preferences with a Journey Optimizer landing page: [landing page](/help/using/landing-pages/create-lp.md)
* To capture preferences with forms on a landing page: [Create and use forms for your landing pages](/help/using/landing-pages/lp-forms.md)

**Personas:**

* **developer:** Can define preference attributes with the Boolean operator at the profile level, for example Newsletter_Email, Offers_Push and New Product Launches. Can capture these attributes in the schema of a Profile-enabled dataset mapped to the unified customer profile. Where: "Record and honor preferences".
* **admin:** Can create a custom policy in Adobe Experience Platform from the Privacy > Policies menu, choose the Consent policy type and configure a condition. Can leverage the consent policy in Journey Optimizer using channel configurations or journey custom actions. The page states that consent policies are currently only available for organizations that have purchased the Adobe Healthcare Shield or Privacy and Security Shield add-on offerings. Where: "Record and honor preferences".

**Onboarding:**

* **Level:** Experienced
* **First minimal step:** Define preference attributes with the Boolean operator at the profile level.
* **Next:** Once you have created the consent policy, to leverage it in Journey Optimizer using channel configurations: [channel configurations](/help/using/action/consent.md); Once you have created the consent policy, to leverage it in Journey Optimizer using journey custom actions: [journey custom actions](/help/using/action/consent.md)

+++

<!-- ai-section-version: 1 | source-hash: 65b9ec3a -->
