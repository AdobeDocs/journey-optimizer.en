---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to create reusable decision rules and targeting rules in Journey Optimizer, build them manually or with AI, simulate them with test variants, and apply AI-suggested optimizations.

**Intents:**

* Understand the difference between decision rules and targeting rules.
* Find, filter, edit, duplicate, or delete rules from the Decisioning > Strategy setup menu, and export Decision item rules to another sandbox.
* Create a rule from scratch with the Adobe Experience Platform Segment Builder, or with AI-assisted authoring.
* Simulate a rule with manual or AI-generated test variants, optionally populated from an Adobe Experience Platform test profile.
* Review and apply an AI-suggested simplification of a large rule.

**Glossary:**

* **Decision rule** *(product-specific)*: A reusable rule that defines the audience for decision items by applying constraints, either directly at the decision item level or within a specific selection strategy, to control which items are presented to whom.
* **Targeting rule** *(product-specific)*: A reusable rule that determines the qualifications a customer must meet to be eligible to receive personalized content or to enter a specific journey path, based on specific audience segments. It can be modified inline at the time of authoring.
* **Rule entity**: The type of object the rule is created for, selected when you create a rule from scratch: Decision item (the rule can be applied on a decision item in the context of Decisioning) or Targeting (the rule can be used when building targeting, in content optimization in a campaign or a journey, or in the Optimize journey activity).
* **Enable dataset lookup**: An option of a Decision item rule that uses data from Adobe Experience Platform to enrich the decision logic with external data.
* **Rule builder**: The screen where you build the rule with the Adobe Experience Platform Segment Builder, using various data sources such as profile attributes, decision item attributes, audiences, and context data coming from Adobe Experience Platform.
* **Audience properties**: The pane that displays information on the estimated profiles belonging to the audience as you add and configure fields. Refresh estimate updates the data.
* **More info**: The icon in the rules list that displays the formula that makes up the rule.
* **AI Assistant** (rule builder): The pane in which you describe a rule in plain language; it generates a rule suggestion that you can apply to the builder (Apply to builder) or discard.
* **Simulation workspace**: The screen opened by the Simulate rule button, with three sections: Test Variants (where you generate or create manual test variants), Rule expression (the rule definition, for reference) and Simulation result (whether the profile will be eligible by the rule or not).
* **Test variant**: A sample that includes the attributes used in your rule, created manually with Create sample or generated using AI with Generate. Its field values can be edited directly to simulate different scenarios.
* **Select AEP profile**: The button, available when you edit a variant, that lets you select an identity namespace and enter the corresponding identity value. Selecting Select profile then adds the attributes of that Adobe Experience Platform test profile to the selected variant.
* **Recents**: The area that lists the profiles you have successfully applied to variants.
* **Simulation result**: Pass means the variant data satisfies all rule conditions, so the profile qualifies for the rule; Failed means one or more conditions are not met, so the profile does not qualify.
* **Optimize indicator** *(product-specific)*: The red indicator that appears next to a rule in the inventory when AI-powered rule optimization finds a simplification that preserves the original logic. It opens the Optimize window, which shows the original PQL expression alongside the AI-suggested version.
* **Download Optimisation Analysis (TSV)**: The option of the Optimize window that downloads a file showing how simulated profiles are evaluated against each version of the expression, to validate that both behave identically.

**Guardrails:**

* The nesting depth in a rule is limited to 30 levels, measured by counting the closing parentheses `)` in the PQL string.
* A rule string can be up to 15KB in size for UTF-8 encoded characters: equivalent to 15,000 ASCII characters (1 byte each), or 3,750–7,500 non-ASCII characters (2–4 bytes each).
* Rules do not support attributes that you reach through a relationship between schemas. A campaign that uses a decision policy with such a rule cannot be activated.
* Decision item attributes are only available when creating a Decision item rule.
* Profile estimates are unavailable when the rule parameters include data that are not stored in the profile, such as context data.
* At this time, AI-assisted rule generation does not support Journey context data-based expression generation.
* When you select Apply to builder, the AI-generated rule replaces any existing rule logic currently built in the builder canvas.
* Recent profiles are stored in the browser per organization and sandbox, are ordered with the newest first, and are limited to 10 entries.
* Only rules whose PQL expression is larger than 2 KB (UTF-8 encoded) are eligible for AI-powered rule optimization; smaller expressions are not analyzed.
* In the Optimize window, Apply replaces the original expression with the optimized one.

**Prerequisites and permissions:**

* Targeting rules: currently in Limited Availability (contact your Adobe representative to gain access), and only available to organizations that have purchased the Decisioning add-on offering.
* AI-assisted rule authoring (the Create with AI tab of the Create rule dialog and the AI Assistant button of the rule builder): available to organizations with access to Adobe AI capabilities, and only for a set of organizations (Limited Availability); contact your Adobe representative to gain access.
* AI-based test variant generation (Generate): available to organizations with access to Adobe AI capabilities.
* AI-powered rule optimization: users must be granted the Generate Content permission on the AI Assistant resource. It relies on the same generative AI capabilities as Generate Content and uses the same access controls.

**Terminology:**

* Canonical name: Decision rule. Do not confuse: "Decision rule" ≠ "Targeting rule". A decision rule controls which decision items are presented to which audience; a targeting rule determines eligibility for personalized content or a journey path.
* Canonical name: Targeting rule. The Targeting entity is the one used for targeting rules.
* Canonical name: Decisioning Rule Workflow skill — the skill in Coworker for Decisioning that you can use to create, explain, simulate, and optimize rules conversationally.
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Platform.
* Do not confuse: "Simulate rule" (testing a rule with test variants) ≠ "AI-powered rule optimization" (AI-suggested simplification of a rule, validated with simulated profiles in the downloaded TSV file).
* Do not confuse: the "Optimize" indicator and window (AI-powered rule optimization) ≠ the "Optimize journey activity" and "content optimization" in which targeting rules are used.
* Do not confuse: "Create from scratch" ≠ "Create with AI" (the two tabs of the Create rule dialog).

**FAQ:**

* **What types of rules can I create?** Decision rules and targeting rules, both reusable.
* **Where are rules listed?** In the Decisioning > Strategy setup menu, where you can filter on the rule entity (Decision item or Targeting).
* **Can a campaign be activated if its decision policy uses a rule with attributes reached through a relationship between schemas?** No. Rules do not support such attributes, and a campaign that uses a decision policy with such a rule cannot be activated.
* **Why are profile estimates not displayed in the Audience properties pane?** Profile estimates are unavailable when the rule parameters include data that are not stored in the profile, such as context data.
* **What happens when I apply an AI-generated rule to the builder?** It replaces any existing rule logic currently built in the builder canvas.
* **Which rules are analyzed by AI-powered rule optimization?** Only rules whose PQL expression is larger than 2 KB (UTF-8 encoded).

**Examples:**

* Decision rule: for decision items featuring Yoga-related products designed for women, specify that the items are only displayed to profiles whose gender is 'Female' and who have indicated a 'Point of Interest' in 'Yoga'.
* Enable dataset lookup: useful for attributes that frequently change, such as product availability or real-time pricing.
* Targeting rules (how-to video): create, duplicate, and apply reusable targeting rules to personalize campaigns based on customer attributes like region, language, and behavior.

**Related pages:**

* To create, explain, simulate, and optimize rules conversationally with the Decisioning Rule Workflow skill: [Coworker for Decisioning](/help/using/experience-decisioning/experience-decisioning-coworker-skills.md)
* To use targeting rules in content optimization or journey path optimization: [content optimization targeting](/help/using/content-management/optimization-targeting.md), [journey path optimization](/help/using/building-journeys/path-targeting.md)
* To export a Decision item rule to another sandbox: [export objects to another sandbox](/help/using/configuration/copy-objects-to-sandbox.md)
* To use Adobe Experience Platform data with Enable dataset lookup: [Learn how to use Adobe Experience Platform data for decisioning](/help/using/experience-decisioning/aep-data-exd.md)
* To use context data in a rule: [Learn how to leverage context data](/help/using/experience-decisioning/context-data.md)
* For the global process of building rules with the Segment Builder: [Learn how to build segment definitions](/help/using/audience/creating-a-segment-definition.md)
* For more limits on rules: [Eligibility rules Guardrails & limitations](/help/using/experience-decisioning/decisioning-guardrails.md)
* To use the attributes of an Adobe Experience Platform test profile to populate a test variant: [Adobe Experience Platform test profile](/help/using/audience/creating-test-profiles.md)
* For details on the Generate Content permission that AI-powered rule optimization requires: [Access Generate Content](/help/using/content-management/gs-generative.md)

**Personas:**

* **marketer:** Can create Decision item or Targeting rules from Decisioning > Strategy setup > Rules, either from scratch in the Segment Builder or with the Create with AI tab. Can test a rule with the Simulate rule button, using test variants created with Create sample or generated with Generate. The page states that the nesting depth in a rule is limited to 30 levels. Where: "Create a rule".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Navigate to Decisioning > Strategy setup > Rules, then select the Create rule button.
* **Success check:** The created rule appears in the list and, according to the entity you created, is available for use.
* **Next:** To use a targeting rule when creating content optimization targeting in journeys or campaigns: [content optimization targeting](/help/using/content-management/optimization-targeting.md)

+++

<!-- ai-section-version: 1 | source-hash: 8a71841b -->
