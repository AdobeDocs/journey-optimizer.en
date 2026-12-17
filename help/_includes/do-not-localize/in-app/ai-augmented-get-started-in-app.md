---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** The In-app messaging channel in Adobe Journey Optimizer lets you engage app users with notifications that promote features, offers, and onboarding.

**Intents:**

* Understand what In-app messages are and how they differ from content cards.
* Identify use cases where In-app messages work best, such as feature announcements, onboarding tips, and upsell or cross-sell offers.
* Identify situations where another channel should be considered instead of In-app messages.
* Find where to configure the In-app channel, create an In-app message, design In-app content, and access In-app reports.

**Glossary:**

* **In-app message** *(product-specific)*: A notification sent to users within your app that guides them to specific points of interest. In-app messages are temporary overlays, such as modals or banners, that display on top of the current screen when a trigger fires.
* **Content card** *(product-specific)*: A persistent message displayed inline in your app, for example in a feed or inbox, until the user dismisses it or your delivery rules hide it.
* **Banner blindness**: The situation where users start ignoring messages that appear too often.

**Guardrails:**

* In-app messages depend on an active session: when the user is not actively using the app, the message will never be displayed.
* Custom upload (CSV) audiences are not supported for In-app messages.
* In-app messages are available in journeys and in action campaigns (Marketing) only.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: In-app message — variants: In-app notification
* Canonical name: In-app channel — variants: In-app messaging channel, In-app messaging

**FAQ:**

* **What can In-app messages be used for?** They can be used for different purposes, such as promoting new features, presenting special offers, or facilitating user onboarding.
* **Do In-app messages depend on push tokens or on opt-in status for other channels?** No. In-app messages have no dependency on push tokens or external delivery services, and work entirely within the app, independent of opt-in status for other channels.
* **What can I configure when creating In-app notifications?** You can configure experience options, including the message layout and display, text, and button options.

**Examples:**

* Feature announcements and onboarding tips, which reach users while they are actively in an app session.
* Highlighting a feature right after a user visits a related screen, as In-app messages can be triggered based on in-app behavior or location.
* Time-sensitive prompts shown during the current session.
* Reaching users who have opted out of push notifications.
* Upsell or cross-sell offers and survey prompts, delivered at a moment of active attention.
* Personalized onboarding flows for different user segments, with layout, text, and buttons tailored to specific audiences.
* Banners or modals that align with the app's UI.

**Best practices:**

* In-app messages work best when you want to guide or influence users while they are already engaged with your app.
* Consider another channel when the message is a critical or time-sensitive issue that requires reaching users outside the app, such as an outage or security alert.
* Consider another channel when the communication is regulatory or legal and requires a read confirmation that In-app messages cannot provide.
* Consider another channel when the goal is account reactivation or a win-back campaign for inactive users who are unlikely to open the app.
* Consider another channel when the message is a high-volume transactional update, such as an order confirmation, that is better suited to email or mobile message.
* Consider another channel when overuse could lead to banner blindness.
* Consider another channel when users may be offline or without app connectivity when the In-app message is meant to be delivered.

**Related pages:**

* To configure the In-app channel: [Configure the In-app channel](/help/using/in-app/inapp-configuration.md)
* To create an In-app message: [Create an In-app message](/help/using/in-app/create-in-app.md)
* To design In-app content: [Design your In-app content](/help/using/in-app/design-in-app.md)
* To access In-app reports: [Access In-app reports](/help/using/reports/campaign-global-report-cja-inapp.md)
* To create and deliver In-app messages for web applications: [In-app for web](/help/using/in-app/create-in-app-web.md)
* For persistent messages displayed inline in your app: [content cards](/help/rp_landing_pages/content-card-landing-page.md)
* For the guardrails on custom upload (CSV) audiences: [Audience activation in Journey Optimizer](/help/using/audience/target-audiences.md#guardrails)
* For the full list of channels by journey and campaign type: [Channels in journeys & campaigns](/help/using/channels/gs-channels.md)

**Personas:**

* **marketer:** Can use Journey Optimizer to create In-app notifications and configure experience options, including the message layout and display, text, and button options. The page states that custom upload (CSV) audiences are not supported for In-app messages. Where: "FAQ".

**Onboarding:**

* **Level:** Beginner
* **First minimal step:** Use Journey Optimizer to create In-app notifications, and configure experience options, including the message layout and display, text, and button options.

+++

<!-- ai-section-version: 1 | source-hash: 7d015b4e -->
