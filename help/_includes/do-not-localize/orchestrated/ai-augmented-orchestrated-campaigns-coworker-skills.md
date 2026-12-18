---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** Coworker brings natural-language tools into Adobe Journey Optimizer to help you work with your campaigns: the Campaign Manage skill creates, finds, edits, checks, copies, and retires Action and API-triggered campaigns, and the Orchestrated Campaign Workflow skill finds and inspects Orchestrated campaigns, with sample prompts.

**Intents:**

* Create a scheduled, API-triggered, or IP warmup campaign on any channel with Campaign Manage, which creates it as a draft after you confirm the plan.
* Find Action and API-triggered campaigns by name, status, channel, date, audience, or type, and see a campaign's schedule, audience, channels, triggers, status, and who changed it and when, with Campaign Manage.
* Change a campaign's schedule, audience, channels, or triggers with Campaign Manage. For a published campaign, the changes go to a new draft version.
* Check whether a campaign is ready to publish or resume, copy a campaign, archive or delete it, or attach a language setting to it with Campaign Manage.
* List, browse, filter, search, or count your Orchestrated campaigns with Orchestrated Campaign Workflow, for example filtering by status, channel, or tag name.
* Retrieve the details, status, metadata, lifecycle, and execution history of a specific Orchestrated campaign that you identify by name or ID with Orchestrated Campaign Workflow.
* See the embedded campaigns or the deep link of a specific Orchestrated campaign with Orchestrated Campaign Workflow.
* Visualize the activity graph of a specific Orchestrated campaign with Orchestrated Campaign Workflow.
* Get live visibility into your Orchestrated campaign data without using the API or navigating the Journey Optimizer UI.

**Glossary:**

* **Coworker** *(product-specific)*: Brings natural-language tools into Adobe Journey Optimizer to help you work with your campaigns.
* **Campaign Manage** *(product-specific)*: Coworker skill that covers the whole life of an Action or API-triggered campaign, before and after publication. It creates, finds, edits, checks, copies, archives, and deletes campaigns, and attaches a language setting. It shows a plan before each change and saves every change to a draft.
* **Draft version** (of a published campaign): The version that Campaign Manage creates when you change a live campaign. The live version keeps running until you publish the draft in Journey Optimizer.
* **Orchestrated Campaign Workflow** *(product-specific)*: Coworker skill that lets you read your Orchestrated campaigns. It lists, filters by tag name, searches, or counts campaigns, rendered as a rich dashboard with metric cards, charts, and a campaign table, and fetches a single campaign by name or ID with its details, status, lifecycle, execution history, embedded campaigns, deep link, or activity graph. It replaces the Orchestrated Campaign List, Orchestrated Campaign Get, and Orchestrated Campaign Workflow Renderer skills.
* **Lifecycle history** (of an Orchestrated campaign): Shows how a campaign evolved over time.
* **Execution history** (of an Orchestrated campaign): Shows how many times a campaign ran and whether it failed.

**Guardrails:**

* Campaign Manage doesn't publish, activate, stop, resume, approve, or simulate campaigns. These actions happen in Journey Optimizer.
* Campaign Manage never changes a live campaign directly. Changes always go to a draft, and Coworker waits for your confirmation before each change.
* Campaign Manage doesn't support Orchestrated campaigns.
* With Campaign Manage, you can turn off a channel in a campaign but not remove it, and you can attach a language setting but not remove it. The campaign type and category can't change after creation, and tags, labels, folders, and content experiments are managed in Journey Optimizer.
* A one-time campaign that has already been sent can't get a new draft. Duplicate it instead.
* Orchestrated Campaign Workflow is read-only.
* Creating, editing, publishing, or deleting Orchestrated campaigns through Coworker is not supported.
* Orchestrated campaign analytics and performance reporting are not supported.
* Orchestrated Campaign Workflow only covers Orchestrated campaigns, not journeys. Action and API-triggered campaigns are covered by Campaign Manage.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Campaign Manage — variants: `campaign-manage`
* Canonical name: Orchestrated Campaign Workflow — variants: `orchestrated-campaign-workflow`
* Canonical name: Orchestrated campaign — Acronym: OC (used in the sample prompts, for example "Show LIVE OCs using email.").

**FAQ:**

* **Can Coworker create or edit Action and API-triggered campaigns?** Yes, with Campaign Manage. Coworker shows a plan, waits for your confirmation, and saves the changes to a draft.
* **Can Coworker publish a campaign?** No. Campaign Manage checks whether a campaign is ready to publish. You publish, activate, stop, or resume it in Journey Optimizer.
* **What happens when I change a live campaign with Coworker?** Campaign Manage creates a new draft version. The live version keeps running until you publish the draft in Journey Optimizer.
* **Can I create, edit, publish, or delete Orchestrated campaigns through Coworker?** No. Orchestrated Campaign Workflow is read-only.
* **Which skill do I use to list, search, or count Orchestrated campaigns, or to inspect a single named campaign?** Use Orchestrated Campaign Workflow for both.
* **What happened to the Orchestrated Campaign List, Orchestrated Campaign Get, and Orchestrated Campaign Workflow Renderer skills?** They were replaced by a single skill, Orchestrated Campaign Workflow.
* **How does Coworker present a list of Orchestrated campaigns?** As a rich dashboard with metric cards, charts, and a campaign table.
* **Does Orchestrated Campaign Workflow support Orchestrated campaign analytics and performance reporting?** No. Orchestrated campaign analytics and performance reporting are not supported.

**Examples:**

* Create a campaign: "Create an email campaign for VIP customers next Tuesday at 9 am"
* Find campaigns: "Show me my draft email campaigns"
* Edit a campaign: "Change the end date of the Summer Sale campaign to August 31"
* Check a campaign before you publish it: "Is the Q4 launch campaign ready to publish?"
* Copy a campaign: "Duplicate the Black Friday campaign for Cyber Monday"
* Retire a campaign: "Archive the spring promo campaign"
* Make a campaign multilingual: "Make the Spring launch multilingual with our EU languages"
* List and browse Orchestrated campaigns: "List all my orchestrated campaigns."
* Filter and search: "Show LIVE OCs using email."
* Count: "How many orchestrated campaigns are tagged Loyalty?"
* Inspect an Orchestrated campaign: "Show me the details of the Summer Re-engagement OC." and "Who published the Welcome Series OC?"
* Execution history: "Did the Holiday Promo OC fail?"
* Activity graph: "Draw the graph for the Onboarding orchestrated campaign."

**Related pages:**

* For an overview of Coworker skills across Journeys, Loyalty, Content Management, Decisioning, Channels, and campaigns in Journey Optimizer: [Coworker skills for Journey Optimizer](/help/using/start/coworker.md#cx-coworker-skills)
* For writing or changing message content with Coworker: [Coworker for content management](/help/using/content-management/content-management-coworker-skills.md)

**Personas:**

* **marketer:** Can create, find, edit, check, copy, archive, or delete Action and API-triggered campaigns with Campaign Manage, and attach a language setting to them; publishing happens in Journey Optimizer. Can list, browse, filter, search, or count Orchestrated campaigns with Orchestrated Campaign Workflow, for example by status, channel, or tag name, and retrieve the details, status, metadata, lifecycle, execution history, embedded campaigns, deep link, and activity graph of one campaign identified by name or ID. The page states that Orchestrated Campaign Workflow is read-only. Where: "Coworker for campaigns".

**Onboarding:**

* **Level:** Beginner
* **First minimal step:** Ask Coworker to show your draft campaigns with Campaign Manage, or use Orchestrated Campaign Workflow to browse, search, and filter your Orchestrated campaigns.
* **Success check:** Coworker lists the matching campaigns. For Orchestrated campaigns, it renders the results as a rich dashboard with metric cards, charts, and a campaign table.

+++

<!-- ai-section-version: 1 | source-hash: 3964b01a -->
