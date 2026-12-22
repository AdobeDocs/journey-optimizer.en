---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page gives an overview of Loyalty Challenges in Journey Optimizer, the challenge types, how the program works across setup, authoring and monitoring, the prerequisites, and where to find the documentation to set up, create, launch, and measure challenges.

**Intents:**

* Understand what Loyalty Challenges are and which challenge types you can create.
* Choose between Standard, Streak, Sequential, and Bring your own data challenges.
* Understand the three phases of the program: set up the program, author and launch challenges, monitor performance.
* Check the permissions, program configuration, and audience needed before creating a challenge.
* Find the pages and APIs to access, create, configure, and measure challenges.

**Glossary:**

* **Loyalty Challenges** *(product-specific)*: a feature to create engaging, gamified loyalty programs that reward customers for specific actions, such as making purchases, writing reviews, engaging on social media, and referring friends.
* **Standard challenge** *(product-specific)*: customers complete any specified number of tasks in any order.
* **Streak challenge** *(product-specific)*: customers complete the same task multiple times consecutively.
* **Sequential challenge** *(product-specific)*: customers complete tasks in a defined order.
* **Bring your own data challenge** *(product-specific)*: a challenge type with restricted availability. The challenge framework (tasks and rewards) is assembled from your Loyalty Challenges data integration; you configure Settings, Content, and Messaging as you would for any other challenge type.
* **Tasks** *(product-specific)*: the actions that customers complete for challenges.
* **Rewards** *(product-specific)*: you can configure rewards to deliver points at task milestones or upon full completion to maintain engagement.
* **Program foundations** *(product-specific)*: reward providers, event mappings that map customer actions to task completions, product inventory, and exclusion lists.
* **Loyalty configurations** *(product-specific)*: the menu where administrators configure reward providers, event mappings, product inventory, exclusions, and global settings.
* **Loyalty role** *(product-specific)*: a role that grants access to Loyalty Challenges. Default roles are available for administrators, practitioners, and analysts in the Prod sandbox.
* **Auto-built journey** *(product-specific)*: the journey that marketers generate after they publish the challenge. Publishing it makes the challenge live.
* **Content card / code-based experience**: the two ways marketers can optionally surface a challenge on member-facing interfaces.
* **Built-in reporting dashboards**: once a challenge is live, they provide challenge-level metrics: audience funnel performance, task completion rates, reward issuance, and revenue impact.
* **AI-powered insights engine**: surfaces contextual recommendations to help optimize program performance.

**Prerequisites and permissions:**

* You must be assigned to a Loyalty role. For non-Prod sandboxes, your administrator must create a custom role with the required Loyalty permissions.
* Before challenges can be authored, an administrator configures the program foundations. Marketers who only create challenges do not need access to the Loyalty configurations menu.
* Ensure the target audience you need exists in Adobe Experience Platform before creating your challenge. During challenge configuration, you select the audience that defines which customers are eligible to participate.

**Terminology:**

* Canonical name: Loyalty Challenges — variants: loyalty challenges.
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Experience Platform.
* Roles named on the page: administrator (admin), practitioner (the page also says "marketers" for the people who create challenges), analyst.
* Do not confuse: "publish the challenge" ≠ "publish the auto-built journey".
* Do not confuse: "Standard challenge" (tasks in any order) ≠ "Sequential challenge" (tasks in a defined order).

**FAQ:**

* **What types of challenges can I create?** Standard, Streak, Sequential, and Bring your own data (restricted availability) challenges.
* **What do I configure when I create a challenge?** Select a type (Standard, Streak, Sequential, or Bring your own data), configure settings (audience, schedule, rules), and define tasks and rewards.
* **How can I surface a challenge to members?** Optionally, on member-facing interfaces using a content card or code-based experience. Marketers can also set up channel notifications for key moments across the challenge lifecycle.
* **How does a challenge go live?** Marketers publish the challenge, generate the auto-built journey, and publish it to make the challenge live.
* **Do I need access to the Loyalty configurations menu to create challenges?** No. Marketers who only create challenges do not need access to this menu.
* **Can I create challenges with natural language prompts?** Yes. You can also create and manage loyalty challenges using Loyalty Challenge Management in Coworker skills for loyalty.

**Troubleshooting:**

* **Cannot access the feature or need additional permissions:** contact your administrator.
* **The Loyalty configurations menu is not visible in the left navigation:** contact your administrator.

**Examples:**

* Standard challenge: "Summer Wellness Challenge" - complete 3 out of 5 tasks: buy health products, share on social media, refer a friend, write a review, or attend a virtual event.
* Streak challenge: "Coffee Lover's Week" - purchase coffee products for 7 consecutive days to unlock a free drink reward.
* Sequential challenge: "New Member Journey" - sign up for emails, make your first purchase, write a product review, refer a friend (complete in this exact order).

**Best practices:**

* Use a Standard challenge when you want flexibility and multiple paths to completion.
* Use a Streak challenge to encourage consistent, repeated behavior over time.
* Use a Sequential challenge to guide customers through a specific journey or onboarding process.

**Related pages:**

* To access the inventory and manage challenges and tasks: [Access & manage challenges and tasks](/help/using/loyalty-challenges/access-loyalty-challenges.md)
* To build and configure a challenge: [Learn how to create challenges](/help/using/loyalty-challenges/create-challenges.md)
* To define the tasks customers complete for challenges: [Create tasks](/help/using/loyalty-challenges/create-tasks.md)
* To set up reward providers, event mappings, and org settings: [Learn how to configure loyalty challenges](/help/using/loyalty-challenges/loyalty-admin.md)
* To configure Loyalty Challenges permissions: [Learn how to configure Loyalty Challenges permissions](/help/using/loyalty-challenges/loyalty-permissions.md)
* To track program KPIs, challenge results, and task metrics: [Explore Loyalty performance](/help/using/loyalty-challenges/loyalty-performance.md)
* To create challenges with natural language prompts: [Coworker skills for loyalty](/help/using/loyalty-challenges/loyalty-coworker-skills.md)
* To work with audiences: [Learn how to work with audiences](/help/using/audience/about-audiences.md)
* To see Loyalty Challenges in action: [interactive demo](/help/using/loyalty-challenges/loyalty-challenges-demo.md)

**Personas:**

* **marketer:** Can create challenges by selecting a type (Standard, Streak, Sequential, or Bring your own data), configuring settings (audience, schedule, rules), and defining tasks and rewards. Can optionally surface the challenge on member-facing interfaces using a content card or code-based experience, and set up channel notifications for key moments across the challenge lifecycle. Can publish the challenge, generate the auto-built journey, and publish it to make the challenge live. The page states that marketers who only create challenges do not need access to the Loyalty configurations menu. Where: "How it works".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Ensure the target audience you need exists in Adobe Experience Platform before creating your challenge.
* **Success check:** Once a challenge is live, built-in reporting dashboards provide challenge-level metrics: audience funnel performance, task completion rates, reward issuance, and revenue impact.
* **Previous:** Before challenges can be authored, an administrator configures reward providers, event mappings, product inventory, and exclusion lists: [Learn how to configure loyalty challenges](/help/using/loyalty-challenges/loyalty-admin.md); Ensure the target audience you need exists in Adobe Experience Platform before creating your challenge: [Learn how to work with audiences](/help/using/audience/about-audiences.md)
* **Next:** To build and configure your first loyalty challenge: [Learn how to create challenges](/help/using/loyalty-challenges/create-challenges.md); Once a challenge is live, to track program KPIs, challenge results, and task metrics with built-in dashboards: [Explore Loyalty performance](/help/using/loyalty-challenges/loyalty-performance.md)

+++

<!-- ai-section-version: 1 | source-hash: 9758d220 -->
