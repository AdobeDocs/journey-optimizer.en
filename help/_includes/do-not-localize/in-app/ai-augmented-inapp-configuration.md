---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to set up the delivery prerequisites, create an In-app channel configuration and meet the reporting prerequisites to send In-app messages in journeys and campaigns with Adobe Journey Optimizer.

**Intents:**

* Set up the Adobe Experience Platform Data Collection datastream and the default merge policy so that In-app messages are delivered correctly.
* Create an In-app message channel configuration from the Channels > General settings > Channel configurations menu.
* Define the In-app configuration settings per platform: a Page URL or a Pages matching rule for Web, and an App id for iOS and Android.
* Associate consent policies with the messages that use the configuration by selecting Marketing action(s).
* Enable reporting for the In-app channel by including the dataset used in your In-app implementation datastream in your reporting configuration and adding the required field groups to your dataset schema.

**Glossary:**

* **Pages matching rule** *(product-specific)*: An App configuration for Web that targets multiple pages that follow the same pattern, built in the Edit configuration rule window with criteria for the Domain and Page fields.
* **Active-On-Edge Merge Policy** *(product-specific)*: An option of the default merge policy in Adobe Experience Platform. This merge policy is used by Journey Optimizer inbound channels to correctly activate and publish inbound campaigns on the edge.
* **Marketing action** *(product-specific)*: Selected in the channel configuration to associate consent policies with the messages using this configuration. All consent policies associated with the marketing action are leveraged in order to respect the preferences of your customers.
* **Manage access**: Lets you assign custom or core data usage labels to the configuration.

**Guardrails:**

* Configuration names must begin with a letter (A-Z) and can only contain alphanumeric characters. Underscore `_`, dot `.` and hyphen `-` characters can also be used.
* The use of `context.datastream` attributes is currently supported only for Web channel campaigns in Journey Optimizer. Attempting to use `context.datastream` in In-App messages results in validation errors such as `Invalid syntax Missing schema field: 'datastream`.
* For iOS and Android platforms, delivery is based solely on the app ID. If both apps share the same app ID, content is delivered to both, regardless of the platform selected in the Channel configuration.
* To restrict In-app messages delivery to a specific platform, you must implement device-specific rules within your journey or campaign logic.

**Prerequisites and permissions:**

* Make sure you have the correct permissions on Journey Optimizer campaigns, even if you plan to only use In-app messages in journeys. Campaign permissions are still required.
* In Adobe Experience Platform Data Collection, make sure you have a datastream defined with the Adobe Experience Platform Edge and Adobe Journey Optimizer option enabled under the Adobe Experience Platform service. This ensures that Journey Optimizer inbound events are correctly handled by the Adobe Experience Platform Edge.
* In Adobe Experience Platform, make sure you have the default merge policy with the Active-On-Edge Merge Policy option enabled, by selecting a policy under the Customer > Profiles > Merge Policies menu.
* When using a custom Dataset preference merge policy, make sure to add the Journey Inbound dataset within the specified merge policy.
* To enable reporting for the In-app channel, make sure the dataset used in your In-app implementation datastream is also included in your reporting configuration.
* If you are not using the pre-defined field groups `AEP Web SDK ExperienceEvent` and `Consumer Experience Event` for your dataset schema, make sure to add the field groups `Experience Event - Proposition Interactions`, `Application Details`, `Commerce Details` and `Web Details`. Journey Optimizer reporting needs them to track which campaigns and journeys each profile is participating in.

**Applicability:**

* Adding the required field groups is additive only: it applies to pages where a campaign or journey is running and leaves all other tracking untouched.
* The dataset is used read-only by the Journey Optimizer reporting system and does not affect data collection or data ingestion.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Experience Platform, Platform
* Canonical name: Time-to-live — Acronym: TTL — variants: Time-To-Live
* Canonical name: Object level access control — Acronym: OLAC — variants: Object Level Access Control
* Canonical name: In-app message — variants: In-App message, In-app messaging

**FAQ:**

* **Do I need campaign permissions if I only use In-app messages in journeys?** Yes. Campaign permissions are still required, even if you plan to only use In-app messages in journeys.
* **Can I use `context.datastream` attributes in In-app messages?** No. They are currently supported only for Web channel campaigns, and using them in In-App messages results in validation errors such as `Invalid syntax Missing schema field: 'datastream`.
* **Why are In-app messages delivered to both my iOS and Android apps?** For iOS and Android, delivery is based solely on the app ID, so apps that share the same app ID both receive the content, regardless of the platform selected.
* **Why does app data not display in my In-app reports?** When configuring reporting, if you add a dataset that is not present in your app datastream, app data will not display in your reports.
* **Where does a Pages matching rule appear after I save it?** The rule is displayed in the Create campaign screen.

**Troubleshooting:**

* To troubleshoot the delivery of Journey Optimizer mobile experiences, you can use the Edge Delivery view within Adobe Experience Platform Assurance. This view enables you to inspect request calls in detail, verify whether the expected edge calls occur as anticipated, examine profile data (including identity maps, segment memberships and consent settings), and review the activities the request qualified for and those it did not.

**Examples:**

* Pages matching rule for Web: to edit elements that are displayed on all the sales product pages of the Luma website, select Domain > Starts with > luma and Page > Contains > sales.

**Best practices:**

* When targeting pseudonymous profiles (unauthenticated visitors) with In-app messages, consider setting a Time-To-Live (TTL) for automatic profile deletion to manage your engageable profile count and associated costs.

**Related pages:**

* For the campaign permissions required before starting: [Get started with campaigns](/help/using/campaigns/get-started-with-campaigns.md)
* To create, configure and send your first In-app message: [Create an In-app message](/help/using/in-app/create-in-app.md)
* For profile management of pseudonymous profiles with inbound channels: [Journey Optimizer guardrails and limitations](/help/using/start/guardrails.md)
* To assign data usage labels to the configuration: [Learn more about Object Level Access Control (OLAC)](/help/using/administration/object-based-access.md)
* To associate consent policies through marketing actions: [Work with consent policies](/help/using/action/consent.md)
* For the dataset used in your In-app implementation: [Get Started with datasets](/help/using/data/get-started-datasets.md)
* To add datasets for reporting: [Learn more about reporting configuration](/help/using/reports/reporting-configuration.md)
* To create a campaign: [Create a campaign](/help/using/campaigns/create-campaign.md)
* To design an In-app message: [Design In-app message](/help/using/in-app/design-in-app.md)
* For In-app reporting: [In-app report](/help/using/reports/campaign-global-report-cja-inapp.md)

**Personas:**

* **admin:** Can create an In-app message channel configuration from the Channels > General settings > Channel configurations menu, with a name and an optional description. Can assign custom or core data usage labels to the configuration by selecting Manage access. Can select Marketing action(s) to associate consent policies to the messages using this configuration. Can select the platform, then enter a Page URL or create a Pages matching rule for Web. Can enter an App id for iOS and Android. Can enable the Adobe Journey Optimizer option in a Data Collection datastream and the Active-On-Edge Merge Policy option on the default merge policy. Can include the dataset used in the In-app implementation datastream in the reporting configuration to enable reporting for the In-app channel. The page states that for iOS and Android platforms, delivery is based solely on the app ID. Where: "Create an In-app configuration".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Make sure you have the correct permissions on Journey Optimizer campaigns before starting.
* **Success check:** You can now select your configuration when creating your In-app message.

+++

<!-- ai-section-version: 1 | source-hash: 70651014 -->
