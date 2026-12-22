---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to use targeting rules in the Optimize activity to deterministically route specific audiences down the right journey paths, with an optional fallback path.

**Intents:**

* Set up targeting in a journey with the Optimize activity, using the Targeting rule method of the Method drop-down list.
* Add an optional label to the Optimize activity, which can be useful to identify the activity in reporting and test mode logs.
* Define targeting criteria with the rule builder (Create rule > Create new), or select an existing targeting rule (Create rule > Select rule).
* Base a targeting rule on the enrichment attributes of an audience created with audience composition (Limited Availability).
* Modify a rule after adding it, with Edit inline or Select rule.
* Create a fallback path for the audience that does not meet any of the targeting rules, with the Enable fallback path option.
* Customize each path with specific actions, and design appropriate content for each action corresponding to each group defined by the targeting rule settings.

**Glossary:**

* **Targeting rules** *(product-specific)*: rules or qualifications that must be met for a customer to be eligible to enter one of the journey paths, based on specific audience segments.
* **Fallback path** *(product-specific)*: the path that the Enable fallback path option creates for the audience that does not meet any of the targeting rules defined. The fallback path is automatically added, and you define one or more actions for it.
* **Edit inline**: updates an added rule on the go using the rule builder. Editing a rule inline does not affect the existing rule it originates from.
* **Select rule**: selects an existing targeting rule created from the Rules menu. The formula that makes up the rule is simply copied into the journey activity, and any subsequent changes to that rule from the Rules menu will not affect the journey's copy. After a rule is added, Select rule also lets you pick up another existing rule.

**Guardrails:**

* Creating targeting rules from the dedicated Journey Optimizer menu is currently available to organizations that have purchased the Decisioning add-on offering, and is available on demand for the other organizations (Limited Availability). This capacity will be progressively rolled out to all customers; in the meantime, contact your Adobe representative to gain access.
* If the Enable fallback path option is not selected, any audience that does not qualify for a targeting rule does not enter the fallback path and exits the journey.
* Using the enrichment attributes of an audience created with audience composition in a targeting rule is only available for a set of organizations (Limited Availability). It is supported in batch and unitary journeys, for outbound channels only.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: path targeting — variants: targeting
* Do not confuse: "targeting" ≠ "experimentation" — experimentation is a random assignment of a given path; targeting is deterministic in terms of ensuring the right audience or profile enters the specified path.

**FAQ:**

* **How is targeting different from experimentation?** Experimentation is a random assignment of a given path, while targeting is deterministic in terms of ensuring the right audience or profile enters the specified path.
* **What happens to the audience that does not meet any of the targeting rules?** When the Enable fallback path option is selected, a fallback path is created for that audience. If you do not select this option, any audience that does not qualify for a targeting rule does not enter the fallback path and exits the journey.
* **Can you modify a rule after adding it?** Yes. Choose Edit inline to update it on the go using the rule builder, or Select rule to pick up another existing rule.
* **Does editing a rule inline affect the rule it originates from?** No. Editing a rule inline does not affect the existing rule it originates from.
* **Do changes made to a rule from the Rules menu affect the journey?** No. When you select an existing targeting rule, its formula is simply copied into the journey activity, and any subsequent changes to that rule from the Rules menu will not affect the journey's copy.
* **Who can create targeting rules from the dedicated Journey Optimizer menu?** Organizations that have purchased the Decisioning add-on offering; it is available on demand for the other organizations (Limited Availability). Contact your Adobe representative to gain access.
* **Can a targeting rule use the enrichment attributes of an audience?** Yes, for audiences created with audience composition, if your organization has access to this capability (Limited Availability). It is supported in batch and unitary journeys, for outbound channels only.

**Examples:**

* Loyalty status rules (in this example): a rule for Gold members of the Loyalty program (`loyalty.status.equals("Gold", false)`) and a rule for the other members (`loyalty.status.notEqualTo("Gold", false)`). In this example, the paths hold an email with personalized offers for Gold Loyalty members and a mobile message reminder for all other members. Once the journey is live, Gold members enter the path with the email offers, while the other members enter the path with the Mobile message reminder.
* Segment-specific channels (use case): Gold status loyalty members can receive personalized offers via email, while all other members are directed to Mobile message reminders.
* Behavior-based targeting (use case): customers who opened an email but did not click can be sent a push notification, while those who did not open at all receive a Mobile message.
* Purchase history targeting (use case): customers who have recently purchased can go into a short "Thank you + Cross-sell" path, while those with no purchase history enter a longer nurture journey.

**Related pages:**

* For targeting rules created from the Rules menu: [Build rules](/help/using/experience-decisioning/rules.md)
* To use enrichment attributes in a targeting rule: [Use audience enrichment attributes](/help/using/audience/enrichment-attributes.md)
* To define an alternate action if issues occur (Add an alternative path in case of a timeout or an error): [Design your journey](/help/using/building-journeys/using-the-journey-designer.md)
* To test the journey after resolving validation errors: [testing the journey](/help/using/building-journeys/choose-validation-method.md)
* For journey validation (Validate in the journey header): [Learn about journey validation](/help/using/building-journeys/publish-journey.md)
* To follow the success of the journey: [Journey report](/help/using/reports/journey-global-report-cja.md)

**Personas:**

* **marketer:** Can set up targeting in a journey by dragging and dropping the Optimize activity from the Orchestration section into the journey canvas. Can select Targeting rule from the Method drop-down list, then select Create targeting rule. Can define criteria with the rule builder (Create rule > Create new) or select an existing targeting rule (Create rule > Select rule). Can also use the enrichment attributes of an audience created with audience composition in the rule (Limited Availability). Can modify an added rule with Edit inline or Select rule. Can select the Enable fallback path option to create a fallback path for the audience that does not meet any of the targeting rules. Can drop specific actions to customize each path and design appropriate content for each action. Can use Add an alternative path in case of a timeout or an error to define an alternate action if issues occur. Can follow the success of the journey with the Journey report. The page states that, if Enable fallback path is not selected, any audience that does not qualify for a targeting rule exits the journey. Where: "Leverage path targeting".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** From the Orchestration section, drag and drop the Optimize activity into the journey canvas.
* **Success check:** Once the journey is live, the path that is specified for each segment is processed. In the example, Gold members enter the path with the email offers, and the other members enter the path with the Mobile message reminder.
* **Next:** After selecting Validate in the journey header and resolving any errors, to test the journey: [testing the journey](/help/using/building-journeys/choose-validation-method.md); When testing is complete and validation is current and passed, to publish the journey: [publish](/help/using/building-journeys/publish-journey.md)

+++

<!-- ai-section-version: 1 | source-hash: f44eb4b3 -->
