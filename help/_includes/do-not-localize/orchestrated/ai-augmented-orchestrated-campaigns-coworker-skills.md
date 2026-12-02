---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** Coworker brings natural-language tools into Adobe Journey Optimizer to help you find and inspect your Orchestrated campaigns, through the skills Orchestrated Campaign List, Orchestrated Campaign Get, and Orchestrated Campaign Workflow Renderer, with sample prompts for each.

**Intents:**

* List, browse, filter, search, or count your Orchestrated campaigns with Orchestrated Campaign List, for example filtering by status or by creator, or counting the campaigns that use a channel.
* Retrieve the details, status, metadata, lifecycle history, and execution history of a specific Orchestrated campaign that you identify by name or ID with Orchestrated Campaign Get.
* Visualize the activity graph of a specific Orchestrated campaign with Orchestrated Campaign Get.
* Render a workflow or orchestration graph that you supply as a JSON payload containing `nodes[]` and `edges[]` as a visual diagram with Orchestrated Campaign Workflow Renderer.
* Get live visibility into your Orchestrated campaign data without using the API or navigating the Journey Optimizer UI.

**Glossary:**

* **Coworker** *(product-specific)*: Brings natural-language tools into Adobe Journey Optimizer to help you find and inspect your Orchestrated campaigns.
* **Orchestrated Campaign List** *(product-specific)*: Coworker skill that lets you list, browse, filter, search, count, or get an overview of your Orchestrated campaigns. Coworker renders the results as a rich dashboard with metric cards, charts, and a campaign table.
* **Orchestrated Campaign Get** *(product-specific)*: Coworker skill that retrieves and presents everything about a specific Orchestrated campaign that you identify by name or ID: its details, status, metadata, lifecycle history, and execution history. It can also visualize the activity graph of the campaign.
* **Orchestrated Campaign Workflow Renderer** *(product-specific)*: Coworker skill that renders a workflow or orchestration graph that you supply as a JSON payload, containing `nodes[]` and `edges[]`, as a visual diagram.
* **Lifecycle history** (of an Orchestrated campaign): Shows how a campaign evolved over time.
* **Execution history** (of an Orchestrated campaign): Shows how many times a campaign ran and whether it failed.

**Guardrails:**

* Orchestrated Campaign List, Orchestrated Campaign Get, and Orchestrated Campaign Workflow Renderer are read-only.
* Creating or editing Orchestrated campaigns through Coworker is not supported by the current toolset.
* For Orchestrated Campaign List and Orchestrated Campaign Get, Orchestrated campaign analytics and performance reporting are not supported.
* Orchestrated Campaign List does not return the full details, lifecycle history, execution history, or graph of a specific campaign.
* Orchestrated Campaign Get works on one campaign at a time.
* Orchestrated Campaign Workflow Renderer only renders a graph payload that is already in the conversation.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Orchestrated Campaign List — variants: `orchestrated-campaign-list`
* Canonical name: Orchestrated Campaign Get — variants: `orchestrated-campaign-get`

**FAQ:**

* **Can I create or edit Orchestrated campaigns through Coworker?** No. Creating or editing Orchestrated campaigns is not supported by the current toolset; the skills are read-only.
* **Which skill do I use for the details, lifecycle history, execution history, or graph of a single named campaign?** Use Orchestrated Campaign Get.
* **Which skill do I use to list, browse, or search multiple campaigns?** Use Orchestrated Campaign List.
* **How do I draw the graph of an Orchestrated campaign by name or ID without supplying a graph payload?** Use Orchestrated Campaign Get. Orchestrated Campaign Workflow Renderer only renders a graph payload that is already in the conversation.
* **How does Coworker present the results of Orchestrated Campaign List?** As a rich dashboard with metric cards, charts, and a campaign table.
* **Do Orchestrated Campaign List and Orchestrated Campaign Get support Orchestrated campaign analytics and performance reporting?** No. Orchestrated campaign analytics and performance reporting are not supported.

**Examples:**

* Orchestrated Campaign List, list and browse: "List all my orchestrated campaigns." and "Browse orchestrated campaigns in the prod sandbox."
* Orchestrated Campaign List, filter and search: "Show me the LIVE orchestrated campaigns.", "Filter orchestrated campaigns by status DRAFT." and "Show orchestrated campaigns created by xavier."
* Orchestrated Campaign List, count: "How many orchestrated campaigns use email?"
* Orchestrated Campaign Get, inspect a campaign: "Show me the details of the Summer Re-engagement orchestrated campaign."
* Orchestrated Campaign Get, lifecycle history: "Show the lifecycle history of my Q3 campaign."
* Orchestrated Campaign Get, execution history: "How many times did the Holiday Promo orchestrated campaign run?" and "Did the Cart Abandonment orchestrated campaign fail?"
* Orchestrated Campaign Workflow Renderer, render a supplied graph: "Render this workflow graph as a diagram." and "Visualize this orchestration graph."

**Related pages:**

* For an overview of Coworker skills across Journeys, Loyalty, Content Management, Decisioning, Channels, and Orchestrated campaigns in Journey Optimizer: [Coworker skills for Journey Optimizer](/help/using/start/ai-features.md#cx-coworker-skills)

**Personas:**

* **marketer:** Can list, browse, filter, search, or count Orchestrated campaigns with Orchestrated Campaign List, for example by status or by creator. Can retrieve the details, status, metadata, lifecycle history, and execution history of one campaign identified by name or ID with Orchestrated Campaign Get. Can render a workflow or orchestration graph supplied as a JSON payload containing `nodes[]` and `edges[]` as a visual diagram with Orchestrated Campaign Workflow Renderer. The page states that these skills are read-only. Where: "Coworker for Orchestrated campaigns".

**Onboarding:**

* **Level:** Beginner
* **First minimal step:** Use Orchestrated Campaign List to browse, search, and filter your Orchestrated campaigns.
* **Success check:** Coworker renders the results as a rich dashboard with metric cards, charts, and a campaign table.

+++

<!-- ai-section-version: 1 | source-hash: 26dcbadd -->
