---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to set up and run the sample that retrieves content cards from Adobe Journey Optimizer and fetches and renders them entirely on the client side with the Adobe Experience Platform Web SDK.

**Intents:**

* Set up local SSL certificates with `mkcert`, install the dependencies with `npm install` and start the sample with `npm start`.
* Include and configure the Web SDK on the page using settings from the `.env` file in the sample folder.
* Fetch personalized content with the `sendEvent` command.
* Subscribe to content cards for a specific surface with the `subscribeRulesetItems` command.
* Manage the rendering of content cards and send `interact` and `display` events with the `contentCardsManager` object found in `script.js`.
* Display additional content cards through client-side trigger rules with the `evaluateRulesets` command and a `decisionContext`.
* Keep a content card hidden after the user dismisses it by sending a `dismiss` event with `collectEvent`.

**Glossary:**

* **personalizationStorageEnabled:** Option of the `configure` command. When it is set to `true`, previously qualified content cards are stored and continue to be displayed across user sessions.
* **subscribeRulesetItems:** Command that subscribes to content cards for a specific surface. Each time rulesets are evaluated, the callback receives a result object that contains `propositions` with content card data.
* **collectEvent:** Convenience function provided when the `subscribeRulesetItems` callback is invoked. It is used to send Experience Edge events to track interactions, displays, and other user actions.
* **Trigger rule:** Custom trigger of content cards, evaluated on the client side. When a trigger rule is met, additional content cards are displayed. *(product-specific)*
* **decisionContext:** Set by each button of the sample in the `personalization` option of the `evaluateRulesets` command to fulfill the rules defined for the respective campaigns.

**Prerequisites and permissions:**

* You need to install node and npm.
* The samples require locally signed SSL certificates to serve content over HTTPS.
* To use disqualification rules with content cards, Web SDK version 2.28.0 or later is required.
* To disqualify a content card when the user dismisses it without calling the `evaluateRulesets` command, Web SDK version 2.37.0 or later is required. With an earlier version, call `evaluateRulesets` after sending the `dismiss` event.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Platform
* Canonical name: Adobe Experience Platform Web SDK — variants: Web SDK
* Canonical name: Content cards — variants: Content Cards

**FAQ:**

* **Where are content cards fetched and rendered in this sample?** Entirely on the client side, with the Adobe Experience Platform Web SDK.
* **Why do additional content cards appear after interacting with the Deposit Funds or Share on social media buttons?** These cards are triggered by client-side conditions. The `evaluateRulesets` command is triggered when these buttons are selected, and each button specifies the relevant `decisionContext` to fulfill the rules defined for the respective campaigns.
* **How do previously qualified content cards continue to be displayed across user sessions?** The `personalizationStorageEnabled` option is set to `true` in the `configure` command.
* **Which Web SDK version is required to use disqualification rules with content cards?** Web SDK version 2.28.0 or later.
* **How do I keep a content card hidden after a user dismisses it?** Send a `dismiss` event for the card's proposition with `collectEvent`, for example `collectEvent("dismiss", [card.getProposition()])`. With Web SDK version 2.37.0 or later, this is enough when the delivery rules of the card disqualify it on dismiss. With an earlier version, also call the `evaluateRulesets` command after sending the `dismiss` event.
* **What happens when a content card is selected in this sample?** `collectEvent` sends an `interact` event. If the button on the content card is selected, the browser is directed to the `actionUrl` specified by the campaign.
* **Where do I open the sample once it is started?** Go to `https://localhost` in your web browser.

**Examples:**

* Upon the initial page load, the sample page displays its default state. Interacting with the Deposit Funds or Share on social media buttons makes additional content cards appear.
* The sample uses four different campaigns, one for each content card, all sharing the same surface: `web://alloy-samples.adobe.com/#content-cards-sample`. For two cards the trigger rule is None: the way to satisfy it is the `sendEvent` command, with no client side rule to satisfy.
* In the sample code, the click on `action-button-1` calls `evaluateRulesets` with the `decisionContext` `action: "deposit-funds"`, and the click on `action-button-2` calls it with `action: "social-media"`.
* Each card includes a `title`, `body`, `imageUrl`, and other custom data values, rendered based on the details defined for each campaign.
* A dismiss handler calls `collectEvent("dismiss", [card.getProposition()])` to record that the user dismissed a card.

**Personas:**

* **admin:** Can install node and npm, then set up local SSL certificates with `mkcert` to serve the sample over HTTPS. Can install the dependencies with `npm install`, start the sample with `npm start` and open `https://localhost` in a web browser. The page states that to use disqualification rules with content cards, Web SDK version 2.28.0 or later is required. Where: "Running the sample".

**Onboarding:**

* **Level:** Experienced
* **First minimal step:** Set up local SSL certificates for HTTPS by installing `mkcert` on your computer and running `mkcert -install`.
* **Success check:** Upon the initial page load, the page displays its default state. If you interact with the Deposit Funds or Share on social media buttons, additional content cards will appear.

+++

<!-- ai-section-version: 1 | source-hash: c4540667 -->
