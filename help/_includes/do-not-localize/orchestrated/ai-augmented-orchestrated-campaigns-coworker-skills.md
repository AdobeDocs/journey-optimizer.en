---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** The Orchestrated Campaign Workflow skill of Coworker lets you find and inspect your Orchestrated campaigns in Adobe Journey Optimizer with natural-language prompts, without using the API or navigating the Journey Optimizer UI.

**Intents:**

* List and browse your Orchestrated campaigns as a dashboard with metric cards, charts, and a campaign table.
* Filter or search campaigns, for example by status, channel, or tag name.
* Count the campaigns that match a criterion, such as a tag.
* Fetch a single campaign by name or ID to see its details, status, metadata, lifecycle (such as who published it), embedded campaigns, or deep link.
* Check the execution history of a campaign: how many times it ran and whether it failed.
* Draw the activity graph of a campaign.

**Glossary:**

* **Coworker** *(product-specific)*: brings natural-language tools into Adobe Journey Optimizer to help you find and inspect your Orchestrated campaigns.
* **Orchestrated Campaign Workflow** (`orchestrated-campaign-workflow`) *(product-specific)*: the Coworker skill that lets you read your Orchestrated campaigns.

**Guardrails:**

* The skill is read-only: creating, editing, publishing, or deleting Orchestrated campaigns through Coworker is not supported.
* Orchestrated campaign analytics and performance reporting are not supported.

**Applicability:**

* Applies: Orchestrated campaigns.
* Does not apply: regular campaigns or journeys.

**Terminology:**

* Canonical name: Orchestrated Campaign Workflow — variants: `orchestrated-campaign-workflow`.
* Canonical name: Orchestrated campaign — Acronym: OC (used in the sample prompts, for example "Show LIVE OCs using email.").
* Former skills: Orchestrated Campaign List, Orchestrated Campaign Get, and Orchestrated Campaign Workflow Renderer are replaced by Orchestrated Campaign Workflow.

**FAQ:**

* **Can I create or edit Orchestrated campaigns with Coworker?** No. The skill is read-only: creating, editing, publishing, or deleting Orchestrated campaigns is not supported.
* **How are the results of a list or search shown?** Coworker renders the results as a rich dashboard with metric cards, charts, and a campaign table.
* **How do I get the details of one campaign?** Fetch a single campaign by name or ID to see its details, status, lifecycle, execution history, embedded campaigns, deep link, or activity graph.
* **Does the skill cover regular campaigns or journeys?** No. The skill only covers Orchestrated campaigns.
* **Can I get performance reporting for Orchestrated campaigns?** No. Orchestrated campaign analytics and performance reporting are not supported.
* **Which skills does Orchestrated Campaign Workflow replace?** The Orchestrated Campaign List, Orchestrated Campaign Get, and Orchestrated Campaign Workflow Renderer skills.

**Examples:**

* List and browse: "List all my orchestrated campaigns."
* Filter and search: "Show LIVE OCs using email."
* Count: "How many orchestrated campaigns are tagged Loyalty?"
* Inspect a campaign: "Show me the details of the Summer Re-engagement OC." and "Who published the Welcome Series OC?"
* Check the execution history: "Did the Holiday Promo OC fail?"
* Visualize the campaign graph: "Draw the graph for the Onboarding orchestrated campaign."

**Related pages:**

* For an overview of Coworker skills across Journeys, Loyalty, Content Management, Decisioning, Channels, and Orchestrated campaigns: [Coworker skills for Journey Optimizer](/help/using/start/ai-features.md)

**Personas:**

* **marketer:** Can list, filter by tag name, search, or count Orchestrated campaigns with Orchestrated Campaign Workflow, and fetch a campaign by name or ID. Fetching a campaign shows its details, status, lifecycle, execution history, embedded campaigns, deep link, or activity graph. The page states that creating, editing, publishing, or deleting Orchestrated campaigns is not supported. Where: "Orchestrated Campaign Workflow".

**Onboarding:**

* **Level:** Beginner
* **First minimal step:** Use the Orchestrated Campaign Workflow skill to list your Orchestrated campaigns, for example with the prompt "List all my orchestrated campaigns."
* **Success check:** Coworker renders the results as a rich dashboard with metric cards, charts, and a campaign table.

+++

<!-- ai-section-version: 1 | source-hash: 3964b01a -->
