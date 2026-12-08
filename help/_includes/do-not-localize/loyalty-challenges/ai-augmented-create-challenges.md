---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to create, configure, publish, and launch a loyalty challenge in Adobe Journey Optimizer, from its settings, structure, content, and messaging to the generation and publication of its journey.

**Intents:**

* Create a Standard, Streak, Sequential, or Bring your own data challenge from the Challenges tab of Loyalty Challenges by selecting Create Challenge.
* Configure the challenge details, audience, schedule, rules, and custom metadata in the Settings tab.
* Add tasks from the Tasks Inventory and configure reward delivery, the reward provider, and reward amounts in the Structure tab.
* Represent the challenge with a Content card or Code-based experience action in the Content tab, and add Launch, In-progress, and End messages in the Messaging tab.
* Publish the challenge, or select Generate Journey to publish the challenge and create its journey, then publish the generated journey.

**Glossary:**

* **Standard** *(product-specific)*: Challenge type in which customers complete any specified number of tasks in any order (for example, complete 3 out of 5 available tasks).
* **Streak** *(product-specific)*: Challenge type in which customers complete the same task multiple times consecutively (for example, make a purchase on 7 consecutive days).
* **Sequential** *(product-specific)*: Challenge type in which customers complete tasks in a defined order (for example, Purchase, then Review, then Share).
* **Bring your own data** *(product-specific)*: Challenge type in which the challenge framework, such as tasks and rewards, is assembled from your Loyalty Challenges data integration. Settings, Content, and Messaging are configured the same way as for other challenge types.
* **Challenge ID**: A unique identifier assigned when the challenge is created. The copy control lets you reference this ID in APIs or external systems.
* **Advanced scheduling**: When enabled, lets you configure Enrollment, Progress tracking, and Completion requirements separately from the challenge dates.
* **Tasks**: The specific actions customers must complete to earn rewards. Task types are purchase, spend, or custom event.
* **Streak length**: The number of consecutive days the task completion requirement of a Streak challenge must be met.
* **Rewards**: The loyalty points or benefits customers receive for completing challenges.
* **Reward provider**: Your loyalty solution that manages customer points and rewards. Reward providers are created in the Loyalty configurations menu before you author challenges.
* **Opt-in method**: Defines whether customers join the challenge manually or through an event trigger.
* **Launch, In-progress, End**: The lifecycle stages of the Messaging tab. Launch announces the challenge and invites participants to join, In-progress keeps participants engaged and completing tasks, and End celebrates completion and notifies participants of their rewards.
* **Custom metadata**: Key/value pairs added to a challenge for tracking or integration with external systems.

**Guardrails:**

* Challenge start and end dates are optional while you work on a draft, but they are required to publish the challenge.
* The Deliver rewards at task completion milestones as challenge progress is made option is only available for challenges requiring more than one task.
* When the Within a number of days after opt-in option is selected and a Challenge end date is also set, each member's deadline is whichever comes first: the challenge end date or their opt-in date plus the configured number of days.
* No journey is generated for challenges configured with No end date, since journeys cannot run longer than 90 days. The challenge itself still runs correctly and members can still opt in and complete tasks.
* Any changes to the challenge must be made in the Loyalty Challenge editor and require you to generate a new journey. Any work done directly on the existing challenge journey will be lost if you make changes to the challenge.
* If the generated journey starts with a Read Audience activity, add a 60-minute Wait activity between it and the content card before publishing the journey. Otherwise, some members may not receive the card.
* The Bring your own data challenge type is currently available to a restricted set of organizations.

**Applicability:**

* Configuring the structure (tasks and rewards): does not apply to Bring your own data challenges. When this type is selected, the Structure tab is read-only.
* Complete in a single transaction: applies to Standard challenges only.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Platform
* Canonical name: point of sale — Acronym: POS — variants: point of sale (POS)
* Canonical name: challenge editor — variants: Loyalty Challenge editor
* Do not confuse: "Publish Challenge" ≠ "Generate Journey". Publish Challenge, available in the ... menu, publishes the challenge without generating a journey, so that you can test, preview, and simulate the challenge experience; customers will not receive the challenge until you generate and publish a journey. Generate Journey automatically publishes the challenge and creates the journey that orchestrates the challenge delivery to customers.

**FAQ:**

* **Do I need to save my challenge?** No. Your changes are saved automatically a couple of seconds after you stop editing.
* **What happens if a required field is missing when I publish the challenge or generate the journey?** An inline notification lists what is missing, the tabs that contain missing information display a red dot, and the missing fields are highlighted in an error state. Complete these fields, then publish or generate the journey again.
* **Where can I find the generated journey?** The journey appears in Draft status with the name format "Journey: [Challenge Name]". You can access it from the confirmation message (Open Journey), from the Journey column link in the challenges inventory, or by name in the journeys inventory.
* **Do I need to edit the generated journey before publishing it?** If it starts with a Read Audience activity, add a 60-minute Wait activity between it and the content card. Otherwise, some members may not receive the card.
* **When does the generated journey start?** Once published, the journey starts automatically on your specified challenge start date.
* **Which time zone applies when tasks count during specific hours of the day?** The Start time and End time use the point of sale (POS) or the customer's local time zone.

**Examples:**

* Within a number of days after opt-in: with a value of 10, a member who opts in on October 1 has a deadline of October 11, and a member who opts in on October 5 has a deadline of October 15. If the challenge ends on October 12, the member who opts in on October 5 must complete it by October 12.
* Deliver rewards when challenge is completed: award 100 points after completing all 5 tasks.
* Deliver rewards at task completion milestones as challenge progress is made: award 10 points after task 1, 20 points after task 2, and 50 points after task 3. With 10 tasks, you might reward only tasks 1, 5, and 10.
* Streak length: set to 7 days for a "7-day purchase streak".

**Best practices:**

* Messaging is optional but recommended to maximize customer engagement.

**Related pages:**

* To work with Adobe Experience Platform audiences: [Learn how to work with audiences](/help/using/audience/about-audiences.md)
* To create an event mapping for event-based opt-in: [Learn how to configure event mappings](/help/using/loyalty-challenges/loyalty-admin.md#event-mappings)
* To create and configure tasks: [Learn how to create and configure tasks](/help/using/loyalty-challenges/create-tasks.md)
* To configure reward providers: [Learn how to configure reward providers](/help/using/loyalty-challenges/loyalty-admin.md#reward-providers)
* For a Content card action in the Content tab: [Learn more about content cards](/help/using/content-card/create-content-card.md)
* To personalize the card content with challenge metadata: [Learn more about personalizing challenge content](/help/using/content-card/design-content-card.md#personalize-challenge-content)
* For a Code-based experience action in the Content tab: [Learn more about code-based experiences](/help/using/code-based/create-code-based.md)
* For the In-app channel in challenge messaging: [About in-app messages](/help/using/in-app/get-started-in-app.md)
* To design an in-app message: [Design an in-app message](/help/using/in-app/design-in-app.md)
* For the Email channel in challenge messaging: [About email](/help/using/email/get-started-email.md)
* To design email content: [Design email content](/help/using/email/get-started-email-design.md)
* For the Push notification channel in challenge messaging: [About push notifications](/help/using/push/get-started-push.md)
* To design a push notification: [Design a push notification](/help/using/push/design-push.md)
* For the Content card channel in challenge messaging: [About content cards](/help/using/content-card/get-started-content-card.md)
* To design a content card: [Design a content card](/help/using/content-card/design-content-card.md)
* For the Code-based experience channel in challenge messaging: [About code-based experiences](/help/using/code-based/get-started-code-based.md)
* For the Custom action channel in challenge messaging: [About custom actions](/help/using/action/about-custom-action-configuration.md)
* To publish the generated journey: [Learn how to publish a journey](/help/using/building-journeys/publish-journey.md)
* To monitor program KPIs, challenge results, and task-level metrics: [Loyalty performance](/help/using/loyalty-challenges/loyalty-performance.md)
* To monitor message delivery: [journey report](/help/using/reports/journey-global-report-cja.md)

**Personas:**

* **marketer:** Can create a Standard, Streak, Sequential, or Bring your own data challenge by selecting Create Challenge in the Challenges tab of Loyalty Challenges. Can configure the Settings, Structure, Content, and Messaging tabs of the challenge editor. Can publish the challenge, or select Generate Journey to publish the challenge and create its journey, then publish the generated journey. The page states that challenge start and end dates are optional while you work on a draft, but they are required to publish the challenge. Where: "Intents".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Navigate to Loyalty Challenges in Journey Optimizer, select the Challenges tab and select Create Challenge.
* **Success check:** After you publish the challenge, you are redirected to the challenges inventory and the challenge appears with a Published status.
* **Previous:** Reward providers are created in the Loyalty configurations menu before you author challenges: [Learn how to configure reward providers](/help/using/loyalty-challenges/loyalty-admin.md)
* **Next:** Open the generated journey, which appears in Draft status, and publish it: [Learn how to publish a journey](/help/using/building-journeys/publish-journey.md); Once your challenge is live, monitor program KPIs, challenge results, and task-level metrics: [Loyalty performance](/help/using/loyalty-challenges/loyalty-performance.md)

+++

<!-- ai-section-version: 1 | source-hash: 52361a4a -->
