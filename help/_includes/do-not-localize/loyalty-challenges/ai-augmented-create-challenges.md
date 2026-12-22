---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to create a loyalty challenge in Adobe Journey Optimizer, configure its settings, structure, content, and messaging, publish it, and generate and publish the journey that delivers it to customers.

**Intents:**

* Create a Standard, Streak, Sequential, or Bring your own data challenge from the Challenges tab of Loyalty Challenges.
* Define who can participate, when the challenge runs, how members opt in, and how many times the challenge can be completed in the Settings tab.
* Add tasks, specify when the challenge is considered completed, and configure rewards in the Structure tab.
* Represent the challenge with a content card or a code-based experience, and add Launch, In-progress, and End messages.
* Publish the challenge, generate its journey, and publish the generated journey.

**Glossary:**

* **Standard** *(product-specific)*: Challenge type where customers complete any specified number of tasks in any order.
* **Streak** *(product-specific)*: Challenge type where customers complete the same task multiple times consecutively. Streak length is the number of consecutive days the requirement must be met.
* **Sequential** *(product-specific)*: Challenge type where customers complete tasks in a defined order. With Customer completes a specific number of tasks, customers must complete the tasks in the exact order you define, and missing or skipping a task breaks the sequence.
* **Bring your own data** *(product-specific)*: Challenge type where the challenge framework, such as tasks and rewards, is assembled from your Loyalty Challenges data integration. Settings, Content, and Messaging are configured the same way as other challenge types.
* **Challenge ID** *(product-specific)*: A unique identifier assigned when the challenge is created. Use the copy control to reference it in APIs or external systems.
* **Require challenge completion** *(product-specific)*: Option under Challenge prerequisites that restricts eligibility to members who have already completed one or more selected challenges.
* **Advanced scheduling** *(product-specific)*: Option that configures enrollment, progress tracking, and completion requirements separately from the challenge dates.
* **During specific hours of the day** *(product-specific)*: Option that restricts task progress to a daily window set with Start time and End time. These hours use the point of sale (POS) or the customer's local time zone.
* **Tasks Inventory** *(product-specific)*: The list that opens when you select Add task, from which you select one or more tasks or create a new task.
* **Reward provider** *(product-specific)*: Your loyalty solution that manages customer points and rewards.
* **Reward delivery** *(product-specific)*: Drop-down that sets when rewards are delivered: Deliver rewards when challenge is completed, or Deliver rewards at task completion milestones as challenge progress is made.
* **Launch, In-progress, End** *(product-specific)*: The challenge lifecycle stages of the Messaging tab: announce the challenge and invite participants to join, keep participants engaged and completing tasks, and celebrate completion and notify participants of their rewards.

**Guardrails:**

* Challenge start and end dates are optional while you work on a draft, but they are required to publish the challenge.
* The Bring your own data challenge type is currently available to a restricted set of organizations.
* Deliver rewards at task completion milestones as challenge progress is made is only available for challenges requiring more than one task.
* If you set both a Challenge end date and Within a number of days after opt-in, each member's deadline is whichever comes first: the challenge end date or their opt-in date plus the configured number of days.
* No journey is generated for challenges configured with No end date, since journeys cannot run longer than 90 days (hard limit). The challenge itself still runs correctly and members can still opt in and complete tasks.
* Any changes to the challenge must be made in the Loyalty Challenge editor and will require you to generate a new journey.

**Prerequisites and permissions:**

* Reward providers are created in the Loyalty configurations menu before you author challenges.

**Applicability:**

* Structure tab (tasks and rewards): does not apply to Bring your own data challenges, where the Structure tab is read-only.
* Complete in a single transaction: applies to Standard challenges only.

**Terminology:**

* Canonical name: challenge editor — variants: Loyalty Challenge editor.
* Canonical name: Adobe Journey Optimizer — Acronym: AJO.
* Canonical name: Adobe Experience Platform — Acronym: AEP.
* Canonical name: point of sale — Acronym: POS.
* Do not confuse: "Publish Challenge" ≠ "Generate Journey". Publish Challenge publishes the challenge without generating a journey, and customers will not receive the challenge until you generate and publish a journey. Generate Journey automatically publishes the challenge and creates the journey that orchestrates challenge delivery.
* Do not confuse: the challenge "Published" status (in the challenges inventory) ≠ the generated journey "Draft" status (before you publish the journey).
* Do not confuse: "Task completion requirement" (Structure tab, when the challenge is considered completed) ≠ "Completion requirements" (Settings tab, task-counting hours and completion deadline, or Complete in a single transaction).
* Do not confuse: "Opt-in opens" and "Opt-in closes" (Enrollment, when members can opt in) ≠ "Progress starts counting" (Progress tracking, when task completions begin counting toward challenge progress).
* Do not confuse: the Content tab (how the challenge is represented where loyalty members access challenges and track their progress) ≠ the Messaging tab (messages for the Launch, In-progress, and End stages).

**FAQ:**

* **Do I need to save my changes?** No. Your changes are saved automatically a couple of seconds after you stop editing.
* **What happens if I select No end date?** No journey is generated, since journeys cannot run longer than 90 days. The challenge still runs correctly and members can still opt in and complete tasks.
* **Can I edit the generated journey directly?** Changes to the challenge must be made in the Loyalty Challenge editor and require you to generate a new journey. Any work done directly on the existing challenge journey is lost if you make changes to the challenge.
* **Where can I access the generated journey?** From the confirmation message (Open Journey), from the Journey column link in the challenges inventory, or by name in the journeys inventory. Its name format is "Journey: [Challenge Name]".
* **When does the generated journey start?** Once published, the journey starts automatically on your specified challenge start date.
* **Can I reward only some tasks?** Yes. With Deliver rewards at task completion milestones, toggle on the reward option only for the tasks where you want to deliver a reward.

**Troubleshooting:**

* **A required field is missing when you publish the challenge or generate the journey:** An inline notification lists what is missing, the tabs that contain missing information display a red dot, and the missing fields are highlighted in an error state. Complete these fields, then publish or generate the journey again.
* **Some members may not receive the card:** If the generated journey starts with a Read Audience activity, add a 60-minute Wait activity between it and the content card before you publish the journey.

**Examples:**

* Standard challenge: complete 3 out of 5 available tasks.
* Streak challenge: make a purchase on 7 consecutive days, with Streak length set to 7 days for a "7-day purchase streak".
* Sequential challenge: Purchase → Review → Share, completed in this sequence.
* Days after opt-in set to 10: a member who opts in on October 1 has a deadline of October 11, and a member who opts in on October 5 has a deadline of October 15. If the challenge ends on October 12, the member who opts in on October 5 must complete it by October 12.
* Reward delivery: award 100 points after completing all 5 tasks, or award 10 points after task 1, 20 points after task 2, and 50 points after task 3. With 10 tasks, you might reward only tasks 1, 5, and 10.

**Best practices:**

* Messaging is optional but recommended to maximize customer engagement.

**Related pages:**

* To limit the challenge to an Adobe Experience Platform audience: [Learn how to work with audiences](/help/using/audience/about-audiences.md)
* To create event mappings and reward providers: [Learn how to configure event mappings](/help/using/loyalty-challenges/loyalty-admin.md)
* To create and configure tasks: [Learn how to create and configure tasks](/help/using/loyalty-challenges/create-tasks.md)
* To represent the challenge as a content card: [Learn more about content cards](/help/using/content-card/create-content-card.md)
* To personalize the card with challenge metadata: [Learn more about personalizing challenge content](/help/using/content-card/design-content-card.md)
* To deliver challenge content through a custom implementation: [Learn more about code-based experiences](/help/using/code-based/create-code-based.md)
* For in-app messages: [About in-app messages](/help/using/in-app/get-started-in-app.md)
* To design an in-app message: [Design an in-app message](/help/using/in-app/design-in-app.md)
* For email messages: [About email](/help/using/email/get-started-email.md)
* To design email content: [Design email content](/help/using/email/get-started-email-design.md)
* For push notifications: [About push notifications](/help/using/push/get-started-push.md)
* To design a push notification: [Design a push notification](/help/using/push/design-push.md)
* For content card messages: [About content cards](/help/rp_landing_pages/content-card-landing-page.md)
* For code-based experience messages: [About code-based experiences](/help/using/code-based/get-started-code-based.md)
* To trigger an external system or custom endpoint: [About custom actions](/help/using/action/about-custom-action-configuration.md)
* To add a wait after a Read Audience activity: [Wait](/help/using/building-journeys/wait-activity.md)
* To publish the generated journey: [Learn how to publish a journey](/help/using/building-journeys/publish-journey.md)
* To monitor program KPIs, challenge results, and task-level metrics: [Loyalty performance](/help/using/loyalty-challenges/loyalty-performance.md)
* To monitor message delivery: [journey report](/help/using/reports/journey-global-report-cja.md)
* To create loyalty challenges with the Loyalty Challenge Management skill: [Coworker for Loyalty](/help/using/loyalty-challenges/loyalty-coworker-skills.md)

**Personas:**

* **marketer:** Can create a Standard, Streak, Sequential, or Bring your own data challenge, configure its Settings, Content, and Messaging tabs, publish it, and generate its journey. For all types except Bring your own data, can add tasks and configure rewards in the Structure tab. The page states that challenge start and end dates are required to publish the challenge. Where: "Create challenges".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Navigate to Loyalty Challenges, select the Challenges tab, and select Create Challenge.
* **Success check:** You are redirected to the challenges inventory, where the challenge appears with a Published status.
* **Previous:** Reward providers are created in the Loyalty configurations menu before you author challenges: [Learn how to configure reward providers](/help/using/loyalty-challenges/loyalty-admin.md)
* **Next:** To publish the generated journey, which appears in Draft status: [Learn how to publish a journey](/help/using/building-journeys/publish-journey.md); Once your challenge is live, to monitor program KPIs, challenge results, and task-level metrics: [Loyalty performance](/help/using/loyalty-challenges/loyalty-performance.md)

+++

<!-- ai-section-version: 1 | source-hash: 9da15559 -->
