---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** Journey Optimizer lets you define personalized values for subdomains, headers and URL tracking parameters when creating email configurations, and lets you view and check these settings in a campaign or a journey.

**Intents:**

* Set up dynamic subdomains in an email channel configuration, each associated with a condition defined in the personalization editor (for example `Country` equals `US`).
* Personalize the header parameters of an email configuration with profile attributes and helper functions.
* Personalize URL tracking parameters with profile attributes, in addition to contextual attributes.
* Display the configuration details of a configuration with personalized settings from a campaign or a journey.
* Check an email that uses a personalized configuration for errors with the dynamic settings, using a test profile.

**Glossary:**

* **Dynamic subdomains** *(product-specific)*: Several sending subdomains set up in a single email configuration, each one selected based on a condition that you define using the personalization editor. Once one or more dynamic subdomains are added, all URLs (resource URL, mirror page URL and tracking URL), the unsubscribe URL, and the From email and Error email suffixes are populated based on the resolved dynamic subdomain for the configuration.
* **Delivery settings** *(product-specific)*: The window opened with View configuration details, which displays all the configuration settings, including the dynamic subdomains and personalized header parameters. All information on this screen is read-only.
* **Simulate content** *(product-specific)*: Tests content variations with sample input data or AI auto-generation.
* **Simulate content (AEP profiles)** *(product-specific)*: Selected from the Simulate content dropdown to preview the content with test profiles.

**Guardrails:**

* You can add up to 50 dynamic subdomains in an email configuration.
* Certain subdomains are currently unavailable for selection as a dynamic subdomain due to pending feedback loop registration, which may take up to 10 business days.
* All Header parameters and optional Sender headers fields can be personalized, except the Error email prefix field.
* When editing an email configuration, you cannot add new profile attributes to header parameters; you must create a new channel configuration instead.
* In the personalization editor for header parameters, you can only select Profile attributes and Helper functions.
* Sender email, when set, is a full address and is not built from the dynamic subdomain suffix.
* If you set up dynamic subdomains and then disable the Dynamic Subdomain option, all dynamic values are removed. Select a subdomain and submit the configuration for the changes to take effect.

**Terminology:**

* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Platform
* Canonical name: email channel configuration — variants: email configuration, channel configuration, configuration

**FAQ:**

* **How many dynamic subdomains can I add to an email configuration?** You can add up to 50 items.
* **Why can I not select some subdomains as dynamic subdomains?** Certain subdomains are currently unavailable due to pending feedback loop registration, which may take up to 10 business days. Once complete, you can choose from all available subdomains.
* **Which header fields can be personalized?** All Header parameters and optional Sender headers fields, except the Error email prefix field.
* **Can I add new profile attributes to header parameters when editing an email configuration?** No. You must create a new channel configuration instead.
* **What happens to the personalized URL tracking parameter when the email is sent?** It is automatically appended to the end of the URL, and you can capture it in web analytics tools or in performance reports.
* **What happens if I disable the Dynamic Subdomain option after setting up dynamic subdomains?** All dynamic values are removed. Select a subdomain and submit the configuration for the changes to take effect.

**Troubleshooting:**

* **The subdomain did not resolve for the selected test profile:** For example, the configuration uses several sending subdomains corresponding to different countries, but the selected profile has no value defined for the `Country` attribute, or the attribute is set to `France` but this value is not associated with any subdomain in that configuration. The email is not sent to the selected test profile.
* **The selected profile has no associated values for one or more header parameters:** The email is not sent to the selected test profile. To avoid this type of error, make sure the header parameters you define use personalized attributes with values for most of your profiles. Missing values can impact your email deliverability.
* When an error is displayed during the preview with a test profile, select View configuration details and check the Delivery settings screen for the error details.

**Examples:**

* Dynamic subdomains: with legal constraints to send messages from a dedicated email address per country, set up one subdomain specific to US, one specific to UK, and so on, then create a single configuration with several sending subdomains instead of multiple configurations. All recipients based in the US receive messages using the subdomain selected for the condition `Country` equals `US`.
* Header personalization for multiple brands: a single configuration with personalized values for the email headers makes sure that emails from each brand use the correct From names and emails, and that the Reply to names and emails correspond to the correct brand.
* Header personalization in a journey: for emails sent on behalf of a relationship manager whose details are stored in the customer profile, the email header (sender name, sender email, reply to address) can be personalized with the relationship manager's parameters, taken from the profile attributes.

**Related pages:**

* To set up the subdomains to use for sending emails before creating a configuration: [Subdomain delegation in Journey Optimizer](/help/using/configuration/about-subdomain-delegation.md)
* To create, edit or submit a channel configuration: [Set up channel configurations](/help/using/configuration/channel-surfaces.md)
* To define conditions and select attributes: [personalization editor](/help/using/personalization/personalization-build-expressions.md)
* For feedback loop registration and deliverability: [feedback loop](/help/using/reports/deliverability.md)
* To define all other email settings, including the unsubscribe URL: [email settings](/help/using/email/email-settings.md)
* To define header parameters: [Configure email header parameters](/help/using/email/header-parameters.md)
* For the URL tracking parameters section: [Configure URL tracking](/help/using/email/url-tracking.md)
* To simulate content variations with sample input data: [Learn how to simulate content variations](/help/using/test-approve/simulate-sample-input.md)
* To select a test profile for the preview: [test profile](/help/using/content-management/test-profiles.md)
* To create an email campaign: [campaign](/help/using/campaigns/create-campaign.md)
* To create a journey: [journey](/help/using/building-journeys/journey-gs.md)

**Personas:**

* **admin:** Can enable the Dynamic Subdomain option in the Subdomain section of an email channel configuration and add up to 50 dynamic subdomains. Can personalize all Header parameters and optional Sender headers fields, except the Error email prefix field. Can personalize URL tracking parameters with profile attributes, in addition to contextual attributes. The page states that new profile attributes cannot be added to header parameters when editing an email configuration. Where: "Guardrails".

**Onboarding:**

* **Level:** Experienced
* **First minimal step:** Before creating a configuration, set up the subdomains you want to use for sending emails according to your use case.
* **Success check:** The Delivery settings window displays all the configuration settings, including the dynamic subdomains and personalized header parameters.
* **Next:** To define all other email settings after adding dynamic subdomains: [email settings](/help/using/email/email-settings.md)

+++

<!-- ai-section-version: 1 | source-hash: 367969e2 -->
