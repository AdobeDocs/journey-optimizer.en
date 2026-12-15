---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to configure Web SDK, through the Web SDK tag extension or the Web SDK JavaScript library, so that in-app messages from Adobe Journey Optimizer can be shown to users within a web application.

**Intents:**

* Enable the Enable personalization storage option in the Personalization section of the Web SDK tag extension configuration.
* Create a tag rule for the Sent data to Platform trigger, with the Core extension, the Library Loaded (Page Top) event type, and an Adobe Experience Platform Web SDK action of type Send event.
* Create a tag rule for manual triggers, with the Core extension, the Click event type set on a page element identified by a CSS selector, and an Adobe Experience Platform Web SDK action of type Evaluate rulesets.
* Define, in the Decision context section of the rule action, the Key/Value pairs used in the campaign configuration to qualify for the in-app message.
* Add the rule to the tag property library from Publishing Flow and select Save & Build to Development.
* Display web in-app messages directly from the Web SDK JavaScript library with the `sendEvent` or `evaluateRulesets` command.

**Glossary:**

* In-app messages: Notifications which you can send to users within your web application, guiding them to specific points of interest. They can be used for purposes such as promoting new features, presenting special offers, or facilitating user onboarding.
* Enable personalization storage *(product-specific)*: An option in the Personalization section of the Web SDK tag extension configuration. It allows the Web SDK to keep track of which experiences have been seen by the user across page loads.
* Triggers *(product-specific)*: Web In-app Messaging supports two types of triggers: sending data to Experience Platform, and manually triggering the messages.
* Decision context *(product-specific)*: A section of the rule action settings where you define the Key/Value pairs which you used in your campaign configuration, to qualify for the in-app message.
* `personalizationStorageEnabled` *(product-specific)*: A Web SDK configuration option. With `personalizationStorageEnabled: true`, the in-app message is triggered with the frequency defined in the campaign. With `personalizationStorageEnabled: false`, the in-app message is triggered on every page load.

**Guardrails:**

* If a login event is used as the trigger for the in-app message, you must select the Enabled - explicitly request the page scope and default surface option, even if you are not using a single-page application (SPA).

**Prerequisites and permissions:**

* The Web In-app messaging functionality requires the latest version of the Web SDK tag extension.
* When you configure Web In-app Messaging, you must include the directive `default-src  blob:;` in your CSP.
* To configure Web In-app Messaging with the Web SDK tag extension, the Web SDK tag extension is installed first.

**Terminology:**

* Canonical name: Single-page application — Acronym: SPA
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Experience Platform, Platform
* Canonical name: Sent data to Platform trigger — variants: Sending data to Experience Platform
* Canonical name: Manual triggers — variants: Manually triggering the messages
* Do not confuse: `sendEvent` (Web SDK automatically fetches the personalization content on page load) ≠ `evaluateRulesets` (shows the personalization content only after the user performs a specific action).

**FAQ:**

* **Which directive must be included in the CSP for Web In-app Messaging?** `default-src  blob:;`.
* **Which types of triggers does Web In-app Messaging support?** Two types: sending data to Experience Platform, and manually triggering the messages.
* **Which option must be selected when a login event is used as the trigger?** The Enabled - explicitly request the page scope and default surface option, even if you are not using a single-page application (SPA).
* **Can Web In-app Messaging be configured without the Web SDK tag extension?** Yes. As an alternative, you can configure Web In-app Messaging directly from the Web SDK JavaScript library.
* **How can in-app messages be shown on every page load?** Set `personalizationStorageEnabled: false` in the Web SDK configuration.
* **How can in-app messages be shown with the frequency defined in the campaign?** Set `personalizationStorageEnabled: true` in the Web SDK configuration.

**Examples:**

* Method 1, automatically fetch the personalization content on page load: `alloy("sendEvent", { renderDecisions: true, personalization: { surfaces: ['#welcome'] } });`
* Method 2, manually fetch the personalization content based on user action, where the content is displayed when a user clicks the Buy Now button: `alloy("evaluateRulesets", { renderDecisions: true, personalization: { decisionContext: { "userAction": "buy_now" } } });`

**Related pages:**

* For the frequency of the in-app message defined in the campaign: [Create a Web In-app message](/help/using/in-app/create-in-app-web.md#configure-inapp)

**Personas:**

* **developer:** Can use the `sendEvent` command with `renderDecisions: true` to have Web SDK automatically fetch the personalization content on page load. Can use the `evaluateRulesets` command with a `decisionContext` to show the personalization content only after the user performs a specific action. Can set `personalizationStorageEnabled: true` to trigger the in-app message with the frequency defined in the campaign. Can set `personalizationStorageEnabled: false` to trigger the in-app message on every page load. Where: "Configure Web In-app Messaging using the Web SDK JavaScript library".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Include the directive `default-src  blob:;` in your CSP.
* **Success check:** After you select Save & Build to Development, the configuration process is completed and your message is ready to be shown to your users.

+++

<!-- ai-section-version: 1 | source-hash: 596f13d4 -->
