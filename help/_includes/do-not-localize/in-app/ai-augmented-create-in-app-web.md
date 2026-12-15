---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to create a Web In-app message campaign in Adobe Journey Optimizer, from configuring the Web In-app channel to defining the audience, triggers, and content.

**Intents:**

* Set up the Web In-app channel by installing the Web SDK tag extension, customizing triggers, and creating a Web In-app configuration.
* Create a campaign with the Scheduled or API-triggered execution type and choose In-app message from the Actions drop-down.
* Define the campaign properties, the audience to target, and the identity namespace used to identify the individuals from the selected audience.
* Choose the events and criteria that trigger the Web In-app message, using conditions, traits, and groups.
* Choose the frequency of the trigger, and if needed the Day of the week or Time of day when the In-app message is displayed.
* Configure the campaign schedule and design the Web In-app message content.

**Glossary:**

* **Sent data to Platform** *(product-specific)*: A trigger of the Platform package, triggered when the website issues an Experience Event to send data to Adobe Experience Platform, usually the sendEvent command from the Web SDK.
* **Manual trigger** *(product-specific)*: A trigger of the Manual package with two associated data elements: a key, which is a constant that defines the data set (for example gender, color, price), and a value, which is a variable that belongs to the set (for example male/female, green, 100).
* **XDM event type** *(product-specific)*: A trait of the Platform package, triggered when the specified Event type is met.
* **XDM value** *(product-specific)*: A trait of the Platform package, triggered when the specified XDM value is met.
* **Rule builders**: Rule builders enable users to specify criteria and values that, when met, trigger a set of actions, such as sending an in-app message.
* **Everytime** *(product-specific)*: A trigger frequency that always shows the message when the events selected in the Show message if section occur.
* **Once** *(product-specific)*: A trigger frequency that only shows the message the first time the events selected in the Show message if section occur.
* **Until click through** *(product-specific)*: A trigger frequency that shows the message when the events selected in the Show message if section occur, until an interact event is sent by the SDK with an action of "clicked".
* **X number of times** *(product-specific)*: A trigger frequency that shows the message X times.

**Guardrails:**

* Custom upload (CSV) audiences are not supported for in-app messages.

**Terminology:**

* Canonical name: Web In-app message
* Canonical name: Experience Data Model — Acronym: XDM — variants: XDM
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Platform

**FAQ:**

* **Which types of triggers does Web In-app Messaging support?** Web In-app Messaging supports two types of triggers: Sent data to Platform and Manual triggers.
* **Which campaign execution types can I choose for a Web In-app message campaign?** You can choose Scheduled or API-triggered.
* **Can I target a custom upload (CSV) audience with an in-app message?** No. Custom upload (CSV) audiences are not supported for in-app messages.
* **How can I make the trigger consider multiple events or criteria?** Select Add condition. Choose the Or condition to add more Triggers and expand the rule, or the And condition to add a custom Trait and fine-tune the rule. Select Make group to group triggers together.
* **How often is the Web In-app message shown when it is active?** It depends on the trigger frequency you choose: Everytime, Once, Until click through, or X number of times.
* **Can I change the App configuration settings from the campaign?** Yes. In the Action menu, you can make changes to the settings previously configured as App configuration if necessary, or update your rule by selecting Edit Rule.

**Related pages:**

* To create or choose your Web In-app configuration: [In-app configuration](/help/using/in-app/inapp-configuration.md)
* To learn about campaign types and configure the campaign schedule: [Work with Action campaigns](/help/using/campaigns/create-campaign.md)
* To assign custom or core data usage labels with Manage access: [Object level access control](/help/using/administration/object-based-access.md)
* To define the audience to target from the available Adobe Experience Platform audiences: [Get started with audiences](/help/using/audience/about-audiences.md)
* For the custom upload (CSV) audience limitation: [Audience activation in Journey Optimizer](/help/using/audience/target-audiences.md)
* To choose the identity namespace: [Configure a unitary event](/help/using/event/about-creating.md)
* To configure a content experiment and create treatments: [Create a content experiment](/help/using/content-management/content-experiment.md)
* To design the Web In-app message content: [Design your In-app content](/help/using/in-app/design-in-app.md)
* To test and send the message: [Test and send your In-app message](/help/using/in-app/send-in-app.md)
* For reporting: [In-app report](/help/using/reports/campaign-global-report-cja-inapp.md)

**Personas:**

* **marketer:** Can create a Web In-app message campaign with the Scheduled or API-triggered execution type and choose In-app message from the Actions drop-down. Can enter the Title and the Description in the Properties section. Can select an audience from the Audience tab and choose the Identity namespace used to identify the individuals from the selected audience. Can select Edit triggers to choose the events and criteria that will trigger the message, and use Add condition, Or, And and Make group. Can choose Everytime, Once, Until click through or X number of times as the frequency of the trigger. Can choose, if needed, which Day of the week or Time of day the In-app message will be displayed. Can access the Content tab to start designing the Web In-app message. The page states that custom upload (CSV) audiences are not supported for in-app messages. Where: "Define your Web In-app message campaign".

**Onboarding:**

* **Level:** Beginner
* **First minimal step:** Install the Web SDK tag extension to support Web In-app Messaging.

+++

<!-- ai-section-version: 1 | source-hash: 15b7852a -->
