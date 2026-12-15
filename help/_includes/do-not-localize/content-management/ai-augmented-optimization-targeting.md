---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** The page explains how to set up targeting rules from the Optimization section of a journey or campaign, so that specific audience segments receive personalized content based on user profile attributes, contextual data, or audiences.

**Intents:**

* Set up targeting in a journey or a campaign; in a journey, add an Action activity, select a channel and select Configure action.
* Define targeting rules based on user profile attributes, contextual data, or audiences, with Create targeting rule in the Optimization section.
* Create a new targeting rule with the rule builder from Create rule > Create new.
* Select an existing targeting rule created from the Rules menu with Create rule > Select rule.
* Modify an added rule with Edit inline (rule builder) or with Select rule (another existing rule).
* Design appropriate content for each group defined by the targeting rule settings, from Edit content in the Actions tab.

**Glossary:**

* **Targeting** *(product-specific)*: Delivers personalized content to specific audience segments based on user profile attributes or contextual attributes.
* **Fallback content** *(product-specific)*: Allows your audience to receive default content when no targeting rules are qualified. It is set with the Enable fallback content option.

**Guardrails:**

* If the Enable fallback content option is not selected, any audience that does not qualify for a targeting rule does not receive content.
* When an existing targeting rule is selected with Create rule > Select rule, the formula that makes up the rule is copied into the journey or campaign. Any subsequent changes to that rule from the Rules menu do not affect the journey or campaign's copy.
* Editing a rule inline does not affect the existing rule it originates from.

**Prerequisites and permissions:**

* Creating targeting rules from the dedicated Journey Optimizer menu is currently available to organizations that have purchased the Decisioning add-on offering, and available on demand for the other organizations (Limited Availability). This capacity will be progressively rolled out to all customers; in the meantime, contact your Adobe representative to gain access.

**Terminology:**

* Do not confuse: "Targeting" ≠ "experimentation": experimentation is a random assignment of a message's content, while targeting is deterministic in terms of delivering the content to the right audience.

**FAQ:**

* **What is the difference between targeting and experimentation?** Experimentation is a random assignment of a message's content. Targeting is deterministic in terms of delivering the content to the right audience.
* **What can targeting rules be based on?** User profile attributes such as location, age, or preferences; contextual data such as device type, time of day, or session details; and audiences, which can be used to include or exclude profiles that have a particular audience membership.
* **Do changes made to a rule from the Rules menu affect a journey or campaign that selected it?** No. The formula that makes up the rule is copied into the journey or campaign, and subsequent changes to that rule from the Rules menu do not affect the journey or campaign's copy.
* **Can I modify a rule after adding it?** Yes. Choose Edit inline to update it on the go using the rule builder, or Select rule to pick up another existing rule. Editing a rule inline does not affect the existing rule it originates from.
* **What happens when no targeting rules are qualified?** With the Enable fallback content option selected, your audience receives default content. Without it, any audience that does not qualify for a targeting rule does not receive content.

**Examples:**

* User profile attributes (geo-targeting): users in the US see a "Golden Gate" promotion, while users in France see an "Eiffel Tower" promotion.
* Contextual data (device-targeting): desktop users receive desktop-optimized content, while mobile users receive mobile-optimized content.
* Rules for US residents, France residents, and India residents, with a specific content designed for each group. Once the journey or campaign is live, US residents get a specific message, France residents a different message, and so on.

**Related pages:**

* To create a journey: [journey](/help/using/building-journeys/journey-gs.md)
* To create a campaign: [campaign](/help/using/campaigns/create-campaign.md)
* To add an Action activity in a journey and select Configure action: [Use the Action activity](/help/using/building-journeys/journey-action.md)
* To create targeting rules from the dedicated Journey Optimizer menu: [Creating targeting rules](/help/using/experience-decisioning/rules.md)
* To activate your journey or campaign: [Activate](/help/using/campaigns/review-activate-campaign.md)

**Personas:**

* **marketer:** Can select Create targeting rule in the Optimization section of a journey or campaign. Can define rules based on user profile attributes, contextual data, or audiences. Can create a rule with the rule builder from Create rule > Create new, or select an existing rule with Create rule > Select rule. Can modify an added rule with Edit inline or Select rule. Can select the Enable fallback content option so that the audience receives default content when no targeting rules are qualified. Can design appropriate content for each group defined by the targeting rule settings from Edit content in the Actions tab. The page states that any audience that does not qualify for a targeting rule will not receive content if Enable fallback content is not selected. Where: "Intents".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** In the Optimization section, select Create targeting rule.
* **Success check:** Once the journey or campaign is live, content tailored for each target is sent.
* **Next:** After designing content for each group, to activate the journey or campaign: [Activate](/help/using/campaigns/review-activate-campaign.md)

+++

<!-- ai-section-version: 1 | source-hash: 4c1bbb91 -->
