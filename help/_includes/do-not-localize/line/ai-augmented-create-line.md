---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to add a LINE message to a journey or a campaign and how to define its content by editing JSON content, with personalization and dynamic content.

**Intents:**

* Add a LINE message to a journey: drag and drop an Action activity from the Actions section of the palette, select LINE as the action type, provide the label, description and category, then choose the message configuration.
* Add a LINE message to a campaign: create a campaign from the Campaigns menu, select the campaign type, define the audience and identity namespace, then choose LINE in the Actions section and select or create a new configuration.
* Specify in the Actions tracking section of a campaign if you want to track clicks on links in your LINE message.
* Edit the JSON content of a LINE message from Edit content and Edit code, and use the personalization editor to define content, add personalization and dynamic content with any attribute, such as the profile name or city, and define conditional rules.
* Preview the LINE message content and personalized content with Simulate content.
* Measure the impact of a sent LINE message within the Campaign or Journey reports.

**Glossary:**

* **Text:** LINE message type used to send plain or formatted text messages.
* **Stickers:** LINE message type that incorporates LINE's native stickers to add character and expressiveness.
* **Images:** LINE message type used to attach images to enhance visual appeal.
* **Videos:** LINE message type used to share video content for dynamic communication.
* **Locations:** LINE message type used to send location information with maps.
* **Templates:** LINE message type that uses predefined templates for consistent messaging.
* **Flex Messages** *(product-specific)*: LINE message type used to create complex layouts with rich content, using JSON-based Flex Messages.
* **Scheduled - Marketing:** campaign type that executes the campaign immediately or on a specified date. Scheduled campaigns are aimed at sending marketing messages and are configured and executed from the user interface.
* **API-triggered - Marketing/Transactional:** campaign type that executes the campaign using an API call. API-triggered campaigns are aimed at sending either marketing or transactional messages.
* **Transactional messages:** messages sent out following an action performed by an individual, for example a password reset or a cart purchase.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Platform

**FAQ:**

* **Which message types does Adobe Journey Optimizer support for LINE?** Text, Stickers, Images, Videos, Locations, Templates and Flex Messages.
* **How are LINE message types configured?** By editing the JSON content directly, which allows for dynamic and personalized messaging strategies.
* **Which configuration is selected by default when adding a LINE message to a journey?** The configuration field is pre-filled, by default, with the last configuration used for that channel by the user.
* **Which frequencies can be chosen for a LINE message in a campaign?** From the Action triggers menu, the Frequency can be Once, Daily, Weekly or Monthly.
* **Where can the impact of a sent LINE message be measured?** Within the Campaign or Journey reports.

**Related pages:**

* To learn more about adding an Action activity to a journey: [Action activity](/help/using/building-journeys/journey-action.md)
* For more information on how to configure a journey: [Create your first journey](/help/using/building-journeys/journey-gs.md)
* To define the audience to target in a campaign: [About Adobe Experience Platform audiences](/help/using/audience/about-audiences.md)
* To choose the identity namespace of a campaign: [Configure a unitary event](/help/using/event/about-creating.md#select-the-namespace)
* To learn more about LINE configuration: [Configure the LINE channel](/help/using/line/line-configuration.md)
* To configure a content experiment and create treatments: [Create a Content Experiment](/help/using/content-management/content-experiment.md)
* To configure the Schedule of a campaign: [Create an Action campaign](/help/using/campaigns/create-campaign.md#schedule)
* To choose the Frequency from the Action triggers menu: [Schedule the Action campaign](/help/using/campaigns/campaign-schedule.md)
* To learn more about personalization in the personalization editor: [personalization](/help/using/personalization/personalize.md)
* To learn more about dynamic content in the personalization editor: [dynamic content](/help/using/personalization/get-started-dynamic-content.md)
* To preview with Simulate content, validate and send a LINE message: [Preview, validate, and send your LINE message](/help/using/line/send-line.md)
* For more on reporting: [Campaign report](/help/using/reports/campaign-global-report-cja.md)

**Personas:**

* **marketer:** Can add a LINE message to a journey with an Action activity from the palette, selecting LINE as the action type. Can add a LINE message to a campaign by choosing LINE in the Actions section and selecting or creating a new configuration. Can specify in the Actions tracking section of a campaign whether to track clicks on links in the LINE message. Can edit the JSON content from Edit content and Edit code, and use the personalization editor to add personalization and dynamic content. Can preview the LINE message content and personalized content with Simulate content. Can measure the impact of a sent LINE message within the Campaign or Journey reports. Where: "Intents".

**Onboarding:**

* **Level:** Beginner
* **First minimal step:** Open your journey, then drag and drop an Action activity from the Actions section of the palette.

+++

<!-- ai-section-version: 1 | source-hash: 993abe27 -->
