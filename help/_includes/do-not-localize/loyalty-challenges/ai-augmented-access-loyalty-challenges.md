---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to access Loyalty Challenges in Journey Optimizer, review the Challenges and Tasks inventories, explore the details page of a challenge, and view, edit, duplicate or delete challenges and reusable tasks.

**Intents:**

* Access Loyalty Challenges by selecting Loyalty Challenge under the Journey management section of Journey Optimizer.
* Review the State, Tasks, Journey, Status and Start/End Date (UTC) of each challenge in the Challenges tab.
* View, edit, duplicate or delete a challenge from the Challenges tab.
* Open the details page of a challenge to review its Challenge summary, Tasks and Rewards, and its Key metrics.
* Browse reusable tasks in the Tasks tab and view, edit, duplicate or delete a task.

**Glossary:**

* **Loyalty Challenges interface** *(product-specific)*: A centralized location to view, manage, and organize all your challenges and tasks. It provides access to two main inventories, Challenges and Tasks.
* **Challenges inventory** *(product-specific)*: The Challenges tab, which displays all challenges sorted by last modified date, with the most recently modified challenges appearing first.
* **Tasks inventory** *(product-specific)*: The Tasks tab, which displays all reusable tasks that can be used across multiple challenges. Tasks created there become available for selection when creating or editing any challenge.
* **Auto-generated journey** *(product-specific)*: The journey associated with a challenge that delivers the challenge. The Journey column of the Challenges tab links to it.
* **Challenge details page** *(product-specific)*: The page that opens when you select a challenge name in the Challenges inventory. It brings together the challenge configuration and performance so you can review a specific challenge without opening its editor.
* **Key metrics** *(product-specific)*: The area of the challenge details page that displays total revenue, enrollment, completion rate, and total completions, with trend sparklines and percentage changes.
* **Task Activity** *(product-specific)*: The type of activity of a task (Purchase, Spend), shown in the Tasks tab.

**Guardrails:**

* Reverting a published challenge to draft cannot be undone. Consider the impact on your active journey before proceeding.
* When you open a published challenge for editing and revert it to Draft state, any customizations made directly to the auto-generated journey will be lost.
* You can delete a challenge even when it is published. Consider the impact before deleting.
* You can delete a task even when it is used in one or more challenges. Consider the impact on challenges that reference the task before deleting.

**Prerequisites and permissions:**

* The View Loyalty Insights permission (`loyalty-insights.read`) controls access to the Key metrics and Trends sections of the challenge details page. These sections are shown only to users with this permission.

**Terminology:**

* Canonical name: Challenges inventory — variants: Challenges tab
* Canonical name: Tasks inventory — variants: Tasks tab
* Do not confuse: "State" (the current state of the challenge, Draft or Published) ≠ "Status" (the current status of the auto-generated journey that delivers the challenge)

**FAQ:**

* **How do I access Loyalty Challenges?** Navigate to Journey Optimizer and select Loyalty Challenge under the Journey management section.
* **What does duplicating a challenge create?** A copy of the challenge with all tasks, content, and messaging intact.
* **How do I edit a published challenge?** Select the challenge name to open its details page. You first need to revert the challenge to Draft state, and your changes are saved automatically. After making your changes, publish the challenge again, then publish the associated journey.
* **Can I delete a published challenge?** Yes. You can delete a challenge even when it is published; consider the impact before deleting.
* **Can I delete a task that is used in challenges?** Yes. You can delete a task even when it is used in one or more challenges; consider the impact on challenges that reference the task.
* **Who can see the Key metrics and Trends sections?** Only users with the View Loyalty Insights permission (`loyalty-insights.read`).

**Related pages:**

* To launch a challenge after editing it: [Learn how to launch a challenge](/help/using/loyalty-challenges/create-challenges.md#launch)
* To explore challenge performance in more detail: [Learn more about loyalty performance reports](/help/using/loyalty-challenges/loyalty-performance.md#reports-view)
* For the permission that controls access to Key metrics and Trends: [Learn more about Loyalty Challenges permissions](/help/using/loyalty-challenges/loyalty-permissions.md#loyalty-permissions)

**Personas:**

* **marketer:** Can access Loyalty Challenges by selecting Loyalty Challenge under the Journey management section of Journey Optimizer. Can view, edit, duplicate or delete a challenge from the Challenges tab. Can open the details page of a challenge to review its Challenge summary, Tasks and Rewards. Can browse reusable tasks in the Tasks tab and view, edit, duplicate or delete a task. Where: "Intents".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Navigate to Journey Optimizer and select Loyalty Challenge under the Journey management section.
* **Success check:** The Challenges tab displays all challenges sorted by last modified date, with the most recently modified challenges appearing first.
* **Next:** After making your changes to a published challenge, publish the challenge again, then publish the associated journey: [Learn how to launch a challenge](/help/using/loyalty-challenges/create-challenges.md)

+++

<!-- ai-section-version: 1 | source-hash: f1b0115b -->
