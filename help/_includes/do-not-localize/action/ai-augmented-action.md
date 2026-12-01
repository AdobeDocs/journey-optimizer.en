---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how actions and custom actions let Journey Optimizer journeys connect to third-party systems through REST API calls, and where to view and configure actions.

**Intents:**

* Understand what actions are and how custom actions extend the built-in message capability of Journey Optimizer.
* Connect a third-party system that sends messages, such as Epsilon, Facebook, Adobe Developer or Firebase, by creating and configuring a custom action.
* Use an integration with Adobe Campaign v7 or v8, which is available upon request.
* View the action list or configure a new action: select Configurations in the ADMINISTRATION menu section, then select Manage in the Actions section.
* Find custom actions in a journey, in the Action category of the left palette.
* Troubleshoot a custom action.

**Glossary:**

* **Action** *(product-specific)*: A connection through which you deliver personalized, real-time experiences to customers, such as push notifications, email, mobile messages, or any other means of digital engagement you use in your business.
* **Custom action** *(product-specific)*: An additional action defined by technical users and made available to marketers. A custom action enables you to configure the connection of a third-party system to send messages or API calls. An action can be configured with any service from any provider that can be called through a REST API with a JSON-formatted payload. Custom actions are one of three building blocks of journey configuration, alongside Data Sources and Events.

**Prerequisites and permissions:**

* The configuration of custom actions must be performed by a technical user.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Adobe Campaign Classic (v7/v8) — Acronym: ACC — variants: Adobe Campaign v7, Adobe Campaign v8

**FAQ:**

* **What can an action be configured with?** Any service from any provider that can be called through a REST API with a JSON-formatted payload.
* **What do I need to send messages through a third-party system such as Epsilon or Firebase?** You need to create and configure a custom action.
* **Is an integration available for Adobe Campaign v7 or v8?** Yes. If you are using Adobe Campaign v7 or v8, an integration is available upon request.
* **Who must configure custom actions?** The configuration of custom actions must be performed by a technical user.
* **Where do custom actions appear once configured?** In the left palette of your journey, in the Action category.
* **Where can I view the action list?** Select Configurations in the ADMINISTRATION menu section. In the Actions section, select Manage to display the list of actions.

**Related pages:**

* To integrate with Adobe Campaign v7 or v8: [Integrate with Adobe Campaign v7/v8](/help/using/action/acc-action.md)
* To create and configure a custom action: [Configure your custom actions](/help/using/action/about-custom-action-configuration.md)
* For a complete overview and configuration checklist of Data Sources, Events, and Actions: [Configure journeys: Data Sources, Events, and Actions](/help/using/configuration/about-data-sources-events-actions.md)
* To learn more about the Action category of the journey palette: [Get started with journey activities](/help/using/building-journeys/about-journey-activities.md)
* For more information on the interface: [Navigate the interface](/help/using/start/user-interface.md)
* To use custom actions in your journeys: [Use custom actions](/help/using/building-journeys/using-custom-actions.md)
* To pass a collection in custom action parameters that is dynamically populated at runtime: [Pass collections into custom action parameters](/help/using/building-journeys/collections.md)
* To troubleshoot a custom action: [Custom action troubleshooting](/help/using/action/troubleshoot-custom-action.md)

**Personas:**

* **developer:** Can configure a custom action to connect a third-party system that sends messages or API calls. Can configure an action with any service from any provider that can be called through a REST API with a JSON-formatted payload. Where: "Get started with custom actions".
* **admin:** Can view the action list or configure a new action by selecting Configurations in the ADMINISTRATION menu section, then Manage in the Actions section. The page states that the configuration of custom actions must be performed by a technical user. Where: "FAQ".

**Onboarding:**

* **Level:** Experienced
* **First minimal step:** Select Configurations in the ADMINISTRATION menu section, then select Manage in the Actions section.
* **Success check:** The list of actions is displayed.

+++

<!-- ai-section-version: 1 | source-hash: 90c62ed0 -->
