---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** Explains how to build reusable decision rules and targeting rules, from creating them (from scratch or with AI) to simulating and optimizing them, so you can control which decision items and personalized content are shown to which audiences across your campaigns and journeys.

**Intents:**

* Understand the two types of reusable rules, decision rules and targeting rules, and select the rule entity (**Decision item** or **Targeting**) when you create a rule from scratch.
* Access the list of rules, filter it on the rule entity, edit a rule in the rule builder, duplicate or delete a rule, and display the formula that makes up a rule.
* Create a rule from scratch with the Adobe Experience Platform Segment Builder.
* Build a rule with AI by describing it in plain language, then apply the AI Assistant suggestion to the builder or discard it.
* Simulate a rule with test variants before using it in your decisioning strategy or campaign, and read the simulation result.
* Use AI-powered rule optimization to compare the original PQL expression with an AI-suggested version and apply the optimized one.

**Glossary:**

* **Decision rules** *(product-specific)*: reusable rules that define the audience for decision items by applying constraints, so that you can precisely control which items are presented to whom.
* **Targeting rules** *(product-specific)*: reusable rules that determine the specific qualifications that must be met for a customer to be eligible to receive personalized content or to enter a specific journey path, based on specific audience segments, which enables you to target sub-audiences in your journeys and campaigns. Many times, they are a combination of multiple attributes, in addition to customer behavior events and context data.
* **Rule entity** *(product-specific)*: the selection that specifies which type of object a rule is being created for, **Decision item** or **Targeting**; the list of rules can be filtered on it.
* **Segment Builder** *(product-specific)*: the Adobe Experience Platform Segment Builder used to build a rule, with data sources such as profile attributes, decision item attributes, audiences, and context data coming from Adobe Experience Platform.
* **Enable dataset lookup** *(product-specific)*: option that uses data from Adobe Experience Platform to enrich your decision logic with external data.
* **Audience properties** *(product-specific)*: pane that displays information on the estimated profiles belonging to the audience as you add and configure new fields in the workspace; click **Refresh estimate** to update data.
* **AI-assisted rule authoring** *(product-specific)*: you describe the rule you want to build in plain language in the **AI Assistant** pane, and the AI Assistant generates a rule suggestion that you can apply to the builder or discard; you start it from the **Create with AI** tab of the **Create rule** dialog or from the rule builder with the **AI Assistant** button.
* **Simulate rule** *(product-specific)*: button that opens the simulation screen, which has three sections: **Test Variants**, **Rule expression** (displays the rule definition for reference), and **Simulation result**.
* **Test variants** *(product-specific)*: section where you generate or create manual test variants, using **Create sample** (a manual sample) or **Generate** (test variants generated using AI); each variant includes attributes used in your rule, and you can edit the field values directly to simulate different scenarios.
* **Select AEP profile** *(product-specific)*: button, available after you select **Edit** on a variant, to populate the variant with attributes from an Adobe Experience Platform test profile; the **Recents** area lists profiles that you have successfully applied, ordered with the newest first.
* **Simulation result** *(product-specific)*: shows, for the selected test variant, whether the Profile will be eligible by this Rule or not; **Pass** means the variant data satisfies all rule conditions, so the profile qualifies for the rule, and **Failed** means one or more conditions are not met, so the profile does not qualify for the rule.
* **AI-powered rule optimization** *(product-specific)*: Journey Optimizer can automatically analyze rules and suggest simplifications that preserve the original logic; when a simplification is found, a red **Optimize** indicator appears next to the rule in the inventory, the **Optimize** window displays the original PQL expression alongside the AI-suggested version, **Download Optimisation Analysis (TSV)** downloads a file showing how simulated profiles are evaluated against each version (which the page gives to validate that both expressions behave identically), and **Apply** replaces the original expression with the optimized one.

**Guardrails:**

* Nesting depth in a rule: limited to 30 levels (hard limit), measured by counting the closing parentheses `)` in the PQL string.
* Rule string size: up to 15KB in size for UTF-8 encoded characters (hard limit), equivalent to 15,000 ASCII characters (1 byte each), or 3,750–7,500 non-ASCII characters (2–4 bytes each).
* AI-powered rule optimization: only rules whose PQL expression is larger than 2 KB (UTF-8 encoded) are eligible (hard limit); smaller expressions are not analyzed.
* Recents: recent profiles are stored in the browser per organization and sandbox, and are limited to 10 entries (hard limit).
* Audience properties: profile estimates are unavailable when the rule parameters include data that are not stored in the profile, such as context data.
* Relationship attributes: attributes reached through a relationship between schemas are not supported in rules; a campaign that uses a decision policy with such a rule cannot be activated.
* AI-assisted rule generation: at this time, it does not support Journey context data-based expression generation.
* **Apply to builder**: the AI-generated rule replaces any existing rule logic currently built in the builder canvas.

**Prerequisites and permissions:**

* Targeting rules: only available to organizations that have purchased the **Decisioning** add-on offering.
* Targeting rules: currently in Limited Availability; contact your Adobe representative to gain access. The page states that the capability will be progressively rolled out to all customers.
* AI-assisted rule authoring (**Create with AI** tab and **AI Assistant** button): available to organizations with access to Adobe AI capabilities; only available for a set of organizations (Limited Availability); contact your Adobe representative to gain access.
* AI-based test variant generation (**Generate** button): available to organizations with access to Adobe AI capabilities.
* AI-powered rule optimization: relies on the same generative AI capabilities as **Generate Content** and uses the same access controls; users must be granted the **Generate Content** permission on the **AI Assistant** resource.

**Applicability:**

* Applies: decision rules (rule entity **Decision item**) in decision items and selection strategies, either directly at the decision item level or within a specific selection strategy, to govern the presentation of decision items to profiles.
* Applies: targeting rules (rule entity **Targeting**) when creating content optimization targeting in journeys or campaigns and when building journey path optimization, including in the Optimize journey activity; they can be created once and reused across journeys and campaigns, and modified inline at the time of authoring.
* Applies to **Decision item** rules only: the decision item attributes data source, which the page says is only available when creating a **Decision item** rule.
* Stated for the **Decision item** entity: **Enable dataset lookup**, which you can select if you create a **Decision item** rule, and adding the rule to a package in order to export it to another sandbox, which is offered if you selected the **Decision item** entity.

**Terminology:**

* Canonical name: Decision rules — rule entity in the UI: **Decision item** — variant: **Decision item** rule.
* Canonical name: Targeting rules — rule entity in the UI: **Targeting**.
* Canonical name: Adobe Experience Platform — Acronym: AEP (as in **Select AEP profile**).
* Canonical name: AI-assisted rule authoring — variants used on the page: AI-assisted authoring, AI-assisted rule generation, Build a rule with AI (section title).
* Canonical name: Test variants — variants used on the page: Test Variants (section name in the list of sections), variant, sample.
* Do not confuse: "Decision rules" ≠ "Targeting rules": the page describes them as the two types of reusable rules, each with its own rule entity.
* Do not confuse: "Segment Builder provided to create rules" ≠ "Segment Builder used with the Adobe Experience Platform Segmentation service": the page says the former presents some specificities compared to the latter.

**FAQ:**

* **What are the two types of reusable rules?** Decision rules and targeting rules. Decision rules define the audience for decision items by applying constraints; targeting rules determine the specific qualifications that must be met for a customer to be eligible to receive personalized content or to enter a specific journey path.
* **Where do I find the list of rules?** The list of rules is accessible in the **Decisioning** > **Strategy setup** menu, where you can filter on the rule entity (**Decision item** or **Targeting**).
* **Who can use targeting rules?** Targeting rules are currently in Limited Availability and are only available to organizations that have purchased the **Decisioning** add-on offering; contact your Adobe representative to gain access.
* **Can I test a rule before using it in my decisioning strategy or campaign?** Yes, you can click **Simulate rule** and test the rule with sample or generated data to validate the rule logic and ensure it behaves as expected; the **Simulation result** shows whether the Profile will be eligible by this Rule or not.
* **Does AI-assisted rule generation support Journey context data-based expression generation?** No, at this time AI-assisted rule generation does not support Journey context data-based expression generation.
* **What is needed to use AI-powered rule optimization?** Only rules whose PQL expression is larger than 2 KB (UTF-8 encoded) are eligible, and users must be granted the **Generate Content** permission on the **AI Assistant** resource.

**Examples:**

* Decision rules: for decision items featuring Yoga-related products designed for women, you can specify that these items should only be displayed to profiles whose gender is 'Female' and who have indicated a 'Point of Interest' in 'Yoga'.
* Enable dataset lookup: especially useful for attributes that frequently change, such as product availability, or real-time pricing.

**Related pages:**

* To create, explain, simulate, and optimize rules conversationally with the Decisioning Rule Workflow skill: [Coworker for Decisioning](/help/using/experience-decisioning/experience-decisioning-coworker-skills.md)
* To define your intended audience at the campaign level, in addition to item and selection strategy level decision rules: [Create an Action campaign](/help/using/campaigns/create-campaign.md)
* For using targeting rules when creating content optimization targeting in journeys or campaigns: [content optimization targeting](/help/using/building-journeys/path-targeting.md)
* To add a **Decision item** rule to a package in order to export it to another sandbox: [export objects to another sandbox](/help/using/configuration/copy-objects-to-sandbox.md)
* For using data from Adobe Experience Platform to enrich decision logic with external data when you select **Enable dataset lookup**: [Learn how to use Adobe Experience Platform data for decisioning](/help/using/experience-decisioning/aep-data-exd.md)
* For using context data coming from Adobe Experience Platform as a data source to build a rule: [Learn how to leverage context data](/help/using/experience-decisioning/context-data.md)
* For the global process to build segment definitions, which the page says is valid to build rules in Journey Optimizer: [Learn how to build segment definitions](/help/using/audience/creating-a-segment-definition.md)
* For eligibility rules guardrails and limitations, linked after the nesting depth and rule string size limits: [Learn more about Eligibility rules Guardrails & limitations](/help/using/experience-decisioning/decisioning-guardrails.md)
* For populating a test variant with attributes from an Adobe Experience Platform test profile: [Adobe Experience Platform test profile](/help/using/audience/creating-test-profiles.md)
* For access details on the **Generate Content** permission that AI-powered rule optimization relies on: [Access Generate Content](/help/using/content-management/gs-generative.md)

**Personas:**

* **marketer:** Can create reusable decision rules and targeting rules to control which decision items and personalized content are shown to which audiences. The page states that targeting rules are currently in Limited Availability and only available to organizations that have purchased the Decisioning add-on offering. Can use decision rules in decision items and selection strategies, and targeting rules when building targeting in content optimization or path optimization. Can filter the list of rules on the rule entity, edit a rule in the rule builder, and duplicate or delete it. Can add a rule of the Decision item entity to a package to export it to another sandbox. Can choose the Create from scratch tab or the Create with AI tab in the Create rule dialog. Can select the rule entity, Decision item or Targeting, when choosing Create from scratch. Can select Enable dataset lookup on a Decision item rule to use Adobe Experience Platform data to enrich decision logic with external data. Can build a rule with the Adobe Experience Platform Segment Builder, using data sources such as profile attributes, audiences, and context data. The page states that the nesting depth in a rule is limited to 30 levels. The page states that a rule string can be up to 15KB in size for UTF-8 encoded characters. Can describe a rule in plain language in the AI Assistant pane, then apply the suggestion to the builder or discard it. The page states that building a rule with AI is in Limited Availability and available to organizations with access to Adobe AI capabilities. The page states that, at this time, AI-assisted rule generation does not support Journey context data-based expression generation. The page states that Apply to builder replaces any existing rule logic currently built in the builder canvas with the AI-generated rule. Can select Simulate rule to test a rule with sample or generated data before using it in a decisioning strategy or campaign. Can select the red Optimize indicator next to a rule to see the AI-suggested version, then select Apply to replace the original expression. The page states that only rules whose PQL expression is larger than 2 KB (UTF-8 encoded) are eligible for AI-powered rule optimization. The page states that users must be granted the Generate Content permission on the AI Assistant resource for AI-powered rule optimization. Where: "Build rules".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Navigate to Decisioning > Strategy setup > Rules, then select the Create rule button.
* **Success check:** The created rule appears in the list and, according to the entity you created, is available for use.
* **Previous:** For details on the Generate Content permission that users must be granted on the AI Assistant resource for AI-powered rule optimization: [Access Generate Content](/help/using/content-management/gs-generative.md)
* **Next:** To use targeting rules when creating content optimization targeting in journeys or campaigns, or when building journey path optimization: [content optimization targeting](/help/using/building-journeys/path-targeting.md); To export a Decision item rule to another sandbox by adding it to a package: [export objects to another sandbox](/help/using/configuration/copy-objects-to-sandbox.md)

+++

<!-- ai-section-version: 1 | source-hash: d77b4cb6 -->
