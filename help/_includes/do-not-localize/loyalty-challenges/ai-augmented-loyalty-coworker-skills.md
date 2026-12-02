---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page presents the Loyalty capabilities of Coworker in Adobe Journey Optimizer (Loyalty Challenge Management, Loyalty Insights and Loyalty Opportunities), with their key use cases and sample prompts.

**Intents:**

* Create and manage loyalty challenges in Coworker using natural language prompts, defining challenge audiences, actions, timing, and rewards.
* Analyze loyalty points granted, earned, and redeemed over specific periods, and compare loyalty point activities across loyalty tiers and programs, with Loyalty Insights.
* Analyze order revenue and loyalty discount trends by tier and program, and daily, weekly, and monthly program performance metrics, with Loyalty Insights.
* Request challenge opportunities with Loyalty Opportunities and narrow them to a specific goal, such as increasing member spend, winning back inactive members, improving underperforming challenges, promoting products or categories, addressing points expiry, or onboarding new members.
* Pass an opportunity to the Loyalty Challenge Management skill to create or edit a live challenge without leaving the conversation.

**Glossary:**

* **Loyalty Challenge Management** *(product-specific)*: The skill that enables Journey Optimizer users to create and manage loyalty challenges in Coworker using natural language prompts.
* **Loyalty Insights** *(product-specific)*: The skill that enables Journey Optimizer users to analyze and query loyalty program performance data using natural language. It provides insights into loyalty points, member tiers, redemptions, and revenue metrics.
* **Loyalty Opportunities** *(product-specific)*: The capability that enables marketers to request grounded, specific challenge opportunities through natural language conversations in CX Coworker. Opportunities use loyalty program trends and performance data.

**Guardrails:**

* Loyalty skills are available in Coworker for eligible organizations.
* Customers with a Loyalty license can access the loyalty skills, even if they do not have an additional Coworker license.
* For Loyalty Challenge Management, challenge deletion is currently not supported.
* For Loyalty Challenge Management, full content authoring automation for challenge messaging in all cases is currently not supported.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Coworker — variants: CX Coworker

**FAQ:**

* **Can customers without a Coworker license use the loyalty skills?** Customers with a Loyalty license can access the loyalty skills, even if they do not have an additional Coworker license.
* **Can Coworker delete a loyalty challenge?** No. Challenge deletion is currently not supported.
* **What does Loyalty Insights provide insights into?** Loyalty points, member tiers, redemptions, and revenue metrics.
* **How do I review an opportunity and its rationale?** Open the Opportunities tab and select View details to review the proposed challenge and its rationale.
* **How do I implement an opportunity as a live challenge?** Select Create with AI to pass the opportunity to the Loyalty Challenge Management skill, then continue the conversation to provide missing details and create or edit the challenge without leaving Coworker Chat.
* **What should I do after a challenge is created or edited from an opportunity?** Review the challenge details and journey in challenge authoring before publishing.

**Examples:**

* Loyalty Challenge Management, daily action challenge: "Help me create a challenge for matcha lovers that requires them to come into the store every day this week and buy a matcha drink. Their reward should be an extra 200 points if they complete the challenge. Call it "Mad about Matcha", use SKU matcha-001, start it Monday next week, Eastern timezone."
* Loyalty Challenge Management, cumulative activity threshold challenge: "Create a challenge called "Spend &amp; Earn Summer" for cardholders where members earn a $50 statement credit once they spend $1,500 on their credit card during the third quarter. Start it July 1, Eastern timezone."
* Loyalty Insights, loyalty points analysis: "How many loyalty points were gained by members in each loyalty tier during August 2026?"
* Loyalty Insights, program performance insights: "Show me the loyalty program performance report for Q3 2026."
* Loyalty Opportunities, focus opportunities on a goal: "Show me opportunities to address points expiry."

**Best practices:**

* Prompting best practices for loyalty challenges:
  * Name it: give the challenge a clear, memorable title in quotes.
  * Specify the audience: who qualifies, for example all members, a tier, a segment, new enrollees, cardholders, or subscribers.
  * Define the action and how much: what members must do, and the frequency, threshold, or sequence that counts as completion.
  * Set the time window: a start date (and end date if fixed-duration) plus the timezone.
  * State the reward: points, miles, statement credits, status extensions, vouchers, or perks granted on completion.
  * Reference the qualifying event: the specific SKU, product, account action, or engagement event the challenge tracks.

**Related pages:**

* For an overview of Coworker skills across Journeys, Loyalty, Content Management, and Decisioning in Journey Optimizer: [Coworker skills for Journey Optimizer](/help/using/start/ai-features.md#cx-coworker-skills)
* For comprehensive documentation on creating, configuring, and managing loyalty challenges, including detailed setup instructions: [Loyalty Challenges guide](/help/using/loyalty-challenges/get-started.md)

**Personas:**

* **marketer:** Can request grounded, specific challenge opportunities through natural language conversations in CX Coworker. Can narrow opportunities to a specific goal, such as increasing member spend, winning back inactive members, or addressing points expiry. Can open the Opportunities tab and select View details to review the proposed challenge and its rationale. Can select Create with AI to pass the opportunity to the Loyalty Challenge Management skill. Can continue the conversation to provide missing details and create or edit the challenge without leaving Coworker Chat. Can review the challenge details and journey in challenge authoring before publishing. Where: "Loyalty Opportunities".

**Onboarding:**

* **Level:** Beginner
* **First minimal step:** Ask what you should do to improve your loyalty program, or request an overview of recommended challenges.
* **Success check:** Coworker surfaces grounded, specific challenge opportunities based on loyalty program trends and performance data.

+++

<!-- ai-section-version: 1 | source-hash: 4efa4da1 -->
