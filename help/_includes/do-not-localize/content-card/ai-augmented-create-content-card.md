---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to author a content card and define its content as part of a journey or a campaign, including its design and the additional delivery rules that control when it is shown, dismissed, or permanently hidden.

**Intents:**

* Add a content card to a journey with an Action activity, selecting Card as the action type.
* Add a content card to a Scheduled - Marketing or API-triggered - Marketing/Transactional campaign by selecting the Content card action.
* Select or create the content card configuration, and select an Inbox configuration that defines the inbox surface for the content card.
* Enable additional delivery rules and use Edit rules to define when the message should be shown, dismissed, or permanently hidden, based on events and traits.
* In a campaign, test the content of the message with Create experiment.
* In a journey, add one or more inbound actions to the content card with Add action.

**Glossary:**

* **Content card** *(product-specific)*: An inbound, in-app experience that displays personalized content, such as promotions, announcements, or recommendations, directly within a dedicated surface of a mobile app. Unlike interruptive messages, it remains available in the app until the user dismisses it or delivery rules hide it.
* **Additional delivery rules** *(product-specific)*: Rules, defined with Edit rules once the Enable additional delivery rules option is enabled, that define when the message should be shown, dismissed, or permanently hidden.
* **Inbox configuration** *(product-specific)*: The configuration that defines the inbox surface for the content card.
* **Or condition**: In the delivery rules, adds more Triggers to further expand the rule.
* **And condition**: In the delivery rules, adds Traits to better fine-tune the rule.
* **Scheduled - Marketing** *(product-specific)*: A campaign type executed immediately or on a specified date, aimed at sending marketing messages, and configured and executed from the user interface.
* **API-triggered - Marketing/Transactional** *(product-specific)*: A campaign type executed using an API call, aimed at sending either marketing or transactional messages (messages sent out following an action performed by an individual, such as a password reset or a cart purchase).

**Guardrails:**

* Legacy native channel activities (Email, Push, Mobile message, In-app, Web, Code-based experience, and Content Card) are deprecated as of the March 2026 release. Existing journeys using these activities continue to work without any changes, and no migration is required.
* In a journey, as Card is an inbound experience activity, it comes with a 3-day Wait activity.
* By default, the close button hides the card. To add more functionality, dismissal or disqualification rules can be defined manually.

**Prerequisites and permissions:**

* Disqualification rules require Web SDK version 2.28.0 or later.
* With Web SDK version 2.37.0 or later, when the delivery rules of a card disqualify it on dismiss, sending the dismiss event is enough to apply the rule. With an earlier version, the `evaluateRulesets` command must also be called after sending the dismiss event.

**Terminology:**

* Canonical name: Content card — variants: content cards, Content Card, Card (the action type selected in a journey)
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Platform

**FAQ:**

* **How do I add a content card to a journey?** Choose an Action activity, select Card as the action type, enter a Label, then use the Configure action button to select or create the content card configuration.
* **Does a content card in a journey come with a Wait activity?** Yes. As Card is an inbound experience activity, it comes with a 3-day Wait activity.
* **What hides a content card by default?** The close button hides the card. You can manually define dismissal or disqualification rules to add more functionality.
* **Do I need to call `evaluateRulesets` when a user dismisses a web content card?** Not with Web SDK version 2.37.0 or later: sending the dismiss event is enough when the delivery rules of the card disqualify it on dismiss. With an earlier version, call `evaluateRulesets` after sending the dismiss event.
* **Which events can I select with Add condition in the delivery rules?** Events from the Send data to Platform, Core tracking and Application lifecycle packages, for example Application launch, Track action or Collect PII.
* **Which traits can I add with the And condition?** Traits from the Device info and Application lifecycle packages, for example Locale, OS version, Day of week or Launches.
* **Do existing journeys that use the legacy Content Card activity need a migration?** No. Existing journeys using the deprecated legacy native channel activities continue to work without any changes, and no migration is required.

**Related pages:**

* To create, configure and publish a journey: [Create your first journey](/help/using/building-journeys/journey-gs.md)
* To learn more about the activity used to add a content card to a journey: [Action activity](/help/using/building-journeys/journey-action.md)
* For the Wait activity that comes with Card: [Wait activity](/help/using/building-journeys/wait-activity.md#auto-wait-node)
* To select or create the content card configuration: [Content card configuration](/help/using/content-card/content-card-configuration.md)
* To select the inbox surface for the content card: [Inbox configuration](/help/using/inbox/inbox-configuration.md)
* To design the content of the card: [Design content cards](/help/using/content-card/design-content-card.md)
* To add one or more inbound actions to a content card: [Add multiple inbound actions](/help/using/delivery/multiple-inbound-actions.md)
* To complete the journey flow with additional actions or events: [Get started with journey activities](/help/using/building-journeys/about-journey-activities.md)
* To create a campaign: [Create an Action campaign](/help/using/campaigns/create-campaign.md)
* To trigger a campaign using APIs: [Learn how to trigger a campaign using APIs](/help/using/campaigns/api-triggered-campaigns.md)
* To select the campaign audience: [Learn more about audiences](/help/using/audience/about-audiences.md)
* To choose the identity namespace: [Learn more about namespaces](/help/using/event/about-creating.md#select-the-namespace)
* To test the content of a campaign message: [Learn more about content experiment](/help/using/content-management/content-experiment.md)

**Personas:**

* **marketer:** Can add a content card to a journey with an Action activity, select Card as the action type, and enter a Label. Can select the Configure action button, then select or create the content card configuration and select an Inbox configuration. Can add a content card to a Scheduled - Marketing or API-triggered - Marketing/Transactional campaign by selecting the Content card action. Can enable the Enable additional delivery rules option and select Edit rules to define when the message should be shown, dismissed, or permanently hidden. Can start designing the content with Edit content. The page states that as Card is an inbound experience activity, it comes with a 3-day Wait activity. Where: "Create content cards".

**Onboarding:**

* **Level:** Beginner
* **First minimal step:** Open your journey, then choose an Action activity.

+++

<!-- ai-section-version: 1 | source-hash: 78610a85 -->
