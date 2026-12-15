---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to create an In-app message in Adobe Journey Optimizer and add it to a journey or a campaign, including configuring triggers and display frequency.

**Intents:**

* Add an In-app message to a journey with an Action activity that has In-app selected as the action type.
* Add an In-app message to a Scheduled - Marketing or API-triggered - Marketing/Transactional campaign.
* Choose the events and criteria that trigger an In-app message with Edit triggers, using Add condition, the Or and And conditions, and Make group.
* Choose the display frequency of an In-app message: Everytime, Once, Until click through or X number of times.
* Enable Re-evaluate before display to fetch the latest campaign data from the server before the In-app message is shown.
* Add one or more inbound actions to an In-app message in a journey with Add action.

**Glossary:**

* **Trigger** *(product-specific)*: The event that launches the check, such as the app opening or a button click (the "when"). Triggers are grouped in packages such as Platform, Core tracking, Application lifecycle and Places.
* **Trait** *(product-specific)*: A filter, that is, a condition that must be satisfied before the In-app message displays, such as "the loyalty level of the user is Gold" (the "if"). Traits are added with the And condition.
* **Re-evaluate before display** *(product-specific)*: An option that fetches the latest campaign data from the server before the message is shown. The SDK verifies that the campaign is still active and that its targeting rules have not changed, so users do not see outdated content or messages from closed campaigns.
* **Everytime**: A frequency setting that always shows the message when the events selected in the Show message if section occur.
* **Once**: In a journey, the message appears only once per user session and stays visible across all windows or activities until closed; to limit it to a certain screen or make it dismiss automatically, use custom logic with the messaging delegate. In a campaign, the message is shown only the first time the events selected in the Show message if section occur.
* **Until click through**: A frequency setting that shows the message when the events selected in the Show message if section occur until an interact event is sent by the SDK with an action of "clicked".
* **X number of times**: A frequency setting that shows the message X times. In a journey, the number of times is entered in the Times to display field.
* **Scheduled - Marketing** *(product-specific)*: A campaign type that executes the campaign immediately or on a specified date. Scheduled campaigns are aimed at sending marketing messages and are configured and executed from the user interface.
* **API-triggered - Marketing/Transactional** *(product-specific)*: A campaign type that executes the campaign using an API call. API-triggered campaigns are aimed at sending either marketing or transactional messages, that is, messages sent out following an action performed by an individual, such as a password reset or a cart purchase.

**Guardrails:**

* In-app messages are not impacted by the user's choice to opt-in or opt-out of push notifications at the operating system.
* When a profile reaches the end of their journey, any in-app messages displayed to them automatically expire. A 3-day Wait activity is automatically added after the Action activity with In-app selected, to ensure proper timing.
* In a journey, frequency settings also apply to test profiles after the journey is published.
* Custom upload (CSV) audiences are not supported for in-app messages.
* Legacy native channel activities (Email, Push, Mobile message, In-app, Web, Code-based experience, and Content Card) are deprecated as of the March 2026 release. Existing journeys that use these activities continue to work without any changes, and no migration is required.

**Terminology:**

* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Platform
* Canonical name: Point of Interest — Acronym: POI

**FAQ:**

* **Are In-app messages affected by the push notification opt-in or opt-out at the operating system?** No. In-app messages are not impacted by the user's choice to opt-in or opt-out of push notifications at the operating system.
* **Why is a Wait activity added after the In-app message in a journey?** Any in-app messages displayed to a profile automatically expire when the profile reaches the end of the journey, so a 3-day Wait activity is automatically added to ensure proper timing.
* **Can a Custom upload (CSV) audience be used for in-app messages?** No. Custom upload (CSV) audiences are not supported for in-app messages.
* **What is the difference between a trigger and a trait?** A trigger is the event that launches the check (the "when"). A trait is a condition that must be satisfied before the message displays (the "if"), added with the And condition.
* **Do frequency settings apply to test profiles?** In a journey, frequency settings also apply to test profiles after the journey is published.
* **How long should I wait after a push notification before showing an in-app message?** Use a Wait activity to allow the in-app message payload time to propagate. Typically a 5–15 minute wait is recommended, but exact times can vary depending on payload complexity and personalization needs.

**Best practices:**

* Recommendation: Enable Re-evaluate before display for time-sensitive campaigns.
* Recommendation: To show an in-app message shortly after sending a push notification, use a Wait activity. Typically a 5–15 minute wait is recommended, but exact times can vary depending on payload complexity and personalization needs.

**Related pages:**

* To learn more about adding the Action activity to a journey: [Action activity](/help/using/building-journeys/journey-action.md)
* For the Wait activity automatically added after the In-app message: [Wait activity](/help/using/building-journeys/wait-activity.md#auto-wait-node)
* To select or create the in-app configuration: [In-app configuration](/help/using/in-app/inapp-configuration.md)
* To create the In-app content and choose triggers: [Design In-app message](/help/using/in-app/design-in-app.md)
* To add one or more inbound actions to the In-app message: [Add multiple inbound actions](/help/using/delivery/multiple-inbound-actions.md)
* To complete the journey flow with additional actions or events: [Get started with journey activities](/help/using/building-journeys/about-journey-activities.md)
* To create, configure and publish a journey: [Create your first journey](/help/using/building-journeys/journey-gs.md)
* To assign custom or core data usage labels with Manage access: [Object level access control](/help/using/administration/object-based-access.md)
* To define the audience to target from Adobe Experience Platform audiences: [Get started with audiences](/help/using/audience/about-audiences.md)
* For audience guardrails, including Custom upload (CSV) audiences: [Audience activation in Journey Optimizer, Guardrails & limitations](/help/using/audience/target-audiences.md#guardrails)
* To choose the identity namespace: [Configure a unitary event, Select the identity type](/help/using/event/about-creating.md#select-the-namespace)
* To configure a content experiment and create treatments: [Create a content experiment](/help/using/content-management/content-experiment.md)
* To create, configure and activate a campaign: [Get started with campaigns](/help/using/campaigns/get-started-with-campaigns.md)
* To test and send the In-app message: [Test and send your In-app message](/help/using/in-app/send-in-app.md)
* For In-app reporting: [In-app report](/help/using/reports/campaign-global-report-cja-inapp.md)

**Personas:**

* **marketer:** Can add an In-app message to a journey with an Action activity that has In-app selected as the action type, or to a campaign. Can choose the events and criteria that trigger the message with Edit triggers, using Add condition, the Or and And conditions, and Make group. Can choose Everytime, Once, Until click through or X number of times as the frequency of the trigger. Can enable Re-evaluate before display to fetch the latest campaign data from the server before the message is shown. Can add one or more inbound actions to an In-app message in a journey with Add action. The page states that Custom upload (CSV) audiences are not supported for in-app messages. Where: "Create an In-app message".

**Onboarding:**

* **Level:** Beginner
* **First minimal step:** Open your journey, then add an Action activity and select In-app as the action type.

+++

<!-- ai-section-version: 1 | source-hash: 966c120c -->
