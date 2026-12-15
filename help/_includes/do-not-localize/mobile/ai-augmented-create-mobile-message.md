---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to add a Mobile message to a journey or a campaign in Adobe Journey Optimizer, select or create a Mobile message configuration, and define the content of text (SMS), rich communication (RCS) and multimedia (MMS) messages.

**Intents:**

* Add a Mobile message to a journey with an Action activity, selecting Mobile message as the action type and entering a Label to identify the action in the journey canvas.
* Select or create the Mobile message configuration to use, from the Actions tab in a journey or after choosing Mobile message with Add action in a campaign.
* In a journey, apply capping rules to the Mobile message by selecting a rule set in the Business rules drop-down list.
* Create a Mobile message campaign: choose the campaign type, edit the Title and Description in the Properties section, define the audience and the Identity namespace, and set the Schedule.
* In a campaign, create a content experiment with Create experiment and specify in the Actions tracking section if you want to track clicks on links in your Mobile message.
* Design the content of the Mobile message with Edit content in a journey or from the Content tab in a campaign.

**Glossary:**

* **Label:** In a journey, the text you enter to identify your action in the journey canvas.
* **Business rules:** In a journey, the drop-down list where you select a rule set to apply capping rules to the Mobile message.
* **Scheduled - Marketing:** A campaign type executed immediately or on a specified date. Scheduled campaigns are aimed at sending marketing messages and are configured and executed from the user interface.
* **API-triggered - Marketing/Transactional:** A campaign type executed using an API call. API-triggered campaigns are aimed at sending either marketing or transactional messages.
* **Transactional messages:** Messages sent out following an action performed by an individual, for example a password reset or a cart purchase.
* **Actions tracking:** In a campaign, the section where you specify if you want to track clicks on links in your Mobile message.
* **Identity namespace:** In a campaign, the field where you choose the namespace used to identify the individuals from the selected audience.

**Guardrails:**

* RCS is not a HIPAA-Ready Service and must not be used to collect, store, or process any sensitive personal data, including permitted health data, for example personal health information, that your organization may otherwise be permitted to process in Journey Optimizer.
* In accordance with the industry standards and regulations, all SMS/RCS/MMS marketing messages must contain a way for the recipients to easily unsubscribe.
* Legacy native channel activities (Email, Push, SMS, In-app, Web, Code-based experience, and Content Card) are deprecated as of the March 2026 release. Existing journeys using these activities continue to work without any changes, and no migration is required.

**Terminology:**

* Canonical name: Mobile message — variants: SMS
* Canonical name: Text message — Acronym: SMS
* Canonical name: Rich communication message — Acronym: RCS
* Canonical name: Multimedia message — Acronym: MMS
* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Platform

**FAQ:**

* **How do I add a Mobile message to a journey?** Drag and drop an Action activity from the Actions section of the palette, select Mobile message as the action type, select Configure action, select or create the Mobile message configuration, and select Edit content to create your content.
* **Can I still use the SMS activity in journeys?** Legacy native channel activities, including SMS, are deprecated as of the March 2026 release. Existing journeys using these activities continue to work without any changes, and no migration is required.
* **Which campaign types are described for a Mobile message campaign?** Scheduled - Marketing, executed immediately or on a specified date, and API-triggered - Marketing/Transactional, executed using an API call.
* **Which frequencies can I choose for a Mobile message campaign?** From the Action triggers menu, you can choose the Frequency of your Mobile message: Once, Daily, Weekly or Month.
* **How can recipients unsubscribe from Mobile messages?** SMS recipients can reply with opt-in and opt-out keywords.
* **Can I test a Mobile message before sending it?** Yes. Adobe Journey Optimizer offers capabilities to test your Mobile messages before sending, so that you can check the rendering, personalization attributes, and all other settings.

**Related pages:**

* To manage opt-out: [Learn how to manage opt-out](/help/using/privacy/opt-out.md)
* To learn about the Action activity: [Action activity](/help/using/building-journeys/journey-action.md)
* To select or create the Mobile message configuration: [Configure Mobile message channel](/help/using/mobile/mobile-configuration.md)
* To apply capping rules with a rule set: [Work with rule sets](/help/using/conflict-prioritization/channel-capping.md)
* To create the content of the Mobile message: [Design a mobile message](/help/using/mobile/design-mobile.md)
* To complete the journey flow with additional actions or events: [Get started with journey activities](/help/using/building-journeys/about-journey-activities.md)
* To create, configure and publish a journey: [Create your first journey](/help/using/building-journeys/journey-gs.md)
* To configure a content experiment in a campaign: [Create a Content Experiment](/help/using/content-management/content-experiment.md)
* To define the audience of a campaign: [About Adobe Experience Platform audiences](/help/using/audience/about-audiences.md)
* To choose the identity namespace: [Configure a unitary event](/help/using/event/about-creating.md)
* To configure the schedule of a campaign: [Schedule the Action campaign](/help/using/campaigns/campaign-schedule.md)
* To create, configure and activate a campaign: [Get started with campaigns](/help/using/campaigns/get-started-with-campaigns.md)
* To add a message in a campaign: [Add a message in a campaign](/help/using/campaigns/create-campaign.md)
* To preview, test and send the message: [Preview, test and send your Mobile message](/help/using/mobile/send-mobile-message.md)
* For Mobile message reporting: [Mobile message reports](/help/using/reports/journey-global-report-cja-sms.md)

**Personas:**

* **marketer:** Can add a Mobile message to a journey with an Action activity, selecting Mobile message as the action type and entering a Label. Can select or create the Mobile message configuration to use from the Actions tab. Can apply capping rules by selecting a rule set in the Business rules drop-down list. Can select Edit content and create the content of the Mobile message. Can create a Mobile message campaign of type Scheduled - Marketing or API-triggered - Marketing/Transactional. Can define the campaign audience, the Identity namespace, the Schedule and the Frequency of the Mobile message. The page states that all SMS/RCS/MMS marketing messages must contain a way for the recipients to easily unsubscribe. Where: "Add a Mobile message".

**Onboarding:**

* **Level:** Beginner
* **First minimal step:** Open your journey, then drag and drop an Action activity from the Actions section of the palette.

+++

<!-- ai-section-version: 1 | source-hash: 60c2435f -->
