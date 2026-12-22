---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page is a complete guide to journey orchestration in Adobe Journey Optimizer, covering how to design, manage, and refine multistep, multichannel customer journeys that adapt in real time.

**Intents:**

* Understand what journeys are in Adobe Journey Optimizer and what the journey designer provides.
* Review the key capabilities of journeys: real-time and batch delivery, contextual data, built-in actions, custom actions, the visual journey designer, reusable Journey Fragments, and testing and optimization.
* Find journey use cases and examples, such as welcoming new subscribers, optimizing email send times, ramping up deliveries, and targeting by weekday.
* Find learning resources to create and manage journeys, configure and use journey activities, master expression creation and conditions, troubleshoot and monitor journeys, and test and publish journeys.
* Find additional resources on journey error codes, alerts for journey monitoring, troubleshooting, journey tutorials, and journey guardrails and limitations.

**Glossary:**

* **Journey** *(product-specific)*: in Adobe Journey Optimizer, a personalized, multistep customer journey that adapts in real time to the behavior and needs of your audience.
* **Journey designer** *(product-specific)*: the Journey Optimizer journey designer provides everything marketers and journey practitioners need to orchestrate multi-step 1:1 journeys across channels. It includes a drag-and-drop canvas to orchestrate each step of the journey, define the target audience, and include the messages, offers, and content across channels that target audience members see based on behavior, contextual data, and business events.
* **Unitary delivery** *(product-specific)*: real-time delivery triggered when an event is received. Journeys can also deliver in batch using Adobe Experience Platform audiences.
* **Contextual data**: data stored in events or data sources, used in Journey Optimizer to build real-time orchestration use cases.
* **Built-in channel actions** *(product-specific)*: actions provided by the journey designer to send messages designed in Journey Optimizer across email, push, mobile message, and more. Built-in channel actions support outbound messages, such as emails, push notifications, and mobile message, as well as inbound channels, including mobile apps, websites, and code-based experiences built directly within Journey Optimizer.
* **Custom actions** *(product-specific)*: actions you create if you are using a third-party system to send your messages or connect to external APIs. Custom actions allow third-party systems to be integrated into journeys directly from the journey designer.
* **Journey Fragments** *(product-specific)*: a set of journey activities, such as an eligibility check or channel routing logic, that you build once and reuse across journeys.
* **Send-time optimization** *(product-specific)*: an advanced feature to optimize delivery. AI-powered send-time optimization is used to deliver emails when each customer is most likely to engage.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Platform
* Canonical name: Send-Time Optimization — Acronym: STO — variants: send-time optimization
* Synonyms: "journey designer" = "visual journey designer"

**FAQ:**

* **Can journeys deliver messages in real time and in batch?** Yes. Journeys can send real-time unitary delivery triggered when an event is received, or deliver in batch using Adobe Experience Platform audiences.
* **Which data can journeys leverage?** Journeys can leverage contextual data from events, information from Adobe Experience Platform, or data from third-party API services.
* **Can marketers send real-time triggered messages from the journey designer?** Yes. From within the journey designer, marketers can send real-time triggered 1:1 messages through any channel when an event occurs.
* **How do I build multistep use cases in the journey designer?** With the journey designer, drag and drop an entry event or a read audience activity, add conditions and send personalized messages.
* **Can I use a third-party system to send messages in a journey?** Yes. Journey Optimizer includes custom actions to allow third-party systems to be integrated into journeys directly from the journey designer.
* **What should I do before publishing a journey?** Validate your journey configuration, resolve any errors, and test before publishing.

**Examples:**

* **Welcome email (journeys):** when a customer subscribes to a service, a welcome email can be triggered, encouraging the customer to log into the app for the first time and set their preferences. Actions like completing the purchase, opening the email, and logging into the app can be used to advance new customers through their journeys.
* **Welcome new subscribers (journey use case):** send a personalized welcome journey when customers subscribe to your service, guiding them through onboarding steps.
* **Ramp up deliveries (journey use case):** gradually increase message volume to warm up your sending reputation and avoid deliverability issues.
* **Target by weekday (journey use case):** send different content based on the day of the week customers enter your journey.

**Related pages:**

* To create and design a first journey: [Create your first journey](/help/using/building-journeys/journey-gs.md)
* To learn about journey entry: [Learn about journey entry](/help/using/building-journeys/entry-management.md)
* To work with data sources: [Work with data sources](/help/using/datasource/about-data-sources.md)
* To send messages with built-in channel actions: [Send messages in journeys](/help/using/building-journeys/journey-action.md)
* To configure custom actions: [Configure custom actions](/help/using/action/about-custom-action-configuration.md)
* To integrate third-party systems into journeys from the journey designer: [custom actions](/help/using/building-journeys/using-custom-actions.md)
* To understand the journey canvas and palette: [Learn the designer](/help/using/building-journeys/using-the-journey-designer.md)
* To reuse a set of journey activities across journeys: [Learn about Journey Fragments](/help/using/building-journeys/journey-fragments.md)
* To validate a journey configuration: [Validate your journey configuration](/help/using/building-journeys/publish-journey.md)
* To test and publish journeys: [Test and publish journeys](/help/using/building-journeys/testing-the-journey.md)
* For end-to-end journey use cases: [Discover all use cases](/help/using/building-journeys/jo-use-cases.md)
* To trigger a welcome email when a customer subscribes to a service: [trigger a welcome email](/help/using/building-journeys/message-to-subscribers-uc.md)
* To optimize email send times: [Send time optimization](/help/using/building-journeys/send-time-optimization.md)
* To ramp up deliveries: [Ramp up your deliveries](/help/using/building-journeys/ramp-up-deliveries-uc.md)
* To target by weekday: [Send emails only on weekdays](/help/using/building-journeys/weekday-email-uc.md)
* For frequently asked questions about journey building, troubleshooting, and best practices: [View FAQ](/help/using/building-journeys/journey-faq.md)
* For journey workflow steps: [Journey workflow steps](/help/using/building-journeys/journey.md)
* For journey error codes and troubleshooting steps: [Error codes reference](/help/using/building-journeys/error-codes-reference.md)
* To set up alerts for journey monitoring: [Alerts](/help/using/reports/alerts.md)
* For common journey issues and solutions: [Troubleshooting](/help/using/building-journeys/troubleshooting.md)
* To check guardrails and limitations: [Journey guardrails & limitations](/help/using/start/guardrails.md)

**Personas:**

* **marketer:** Can send real-time unitary delivery triggered when an event is received, or deliver in batch using Adobe Experience Platform audiences. Can leverage contextual data from events, information from Adobe Experience Platform, or data from third-party API services. Can drag and drop an entry event or a read audience activity in the journey designer, add conditions and send personalized messages. Can use built-in channel actions to send messages designed in Journey Optimizer across email, push, mobile message, and more. Can create custom actions if using a third-party system to send messages or connect to external APIs. Can build a set of journey activities once, such as an eligibility check or channel routing logic, and reuse them across journeys with Journey Fragments. Can validate the journey configuration, then test before publishing, and monitor performance and optimize delivery with advanced features like send-time optimization. Where: "Key capabilities".

**Onboarding:**

* **Level:** Beginner, Intermediate
* **First minimal step:** In the journey designer, drag and drop an entry event or a read audience activity.
* **Next:** To understand the journey canvas, palette, and how to design customer journeys using the visual interface: [Learn the designer](/help/using/building-journeys/using-the-journey-designer.md); To test a journey before publishing it: [Test and publish journeys](/help/using/building-journeys/testing-the-journey.md)

+++

<!-- ai-section-version: 1 | source-hash: f9850681 -->
