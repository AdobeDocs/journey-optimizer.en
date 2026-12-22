---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to create ranking formulas based on journey attributes, profile attributes, or AI model scores, assign them to a rule set and apply that rule set to journeys, so the best journey is selected for each profile when journey caps apply.

**Intents:**

* Create a ranking formula for journeys, optionally with an AI model selected as a reference.
* Define criteria that assign a ranking score to the journeys that match a journey attribute condition, optionally refined with additional conditions.
* Build an expression for all journeys that do not meet any criterion.
* Express a ranking formula in PQL syntax with the code editor.
* Assign a ranking formula to a rule set and apply that rule set to a journey.
* Monitor rule sets and ranking formulas, and investigate why a profile was excluded.

**Glossary:**

* **Ranking formula** *(product-specific)*: used instead of priority to dynamically adjust the ranking of journeys based on journey attributes, profile attributes, or AI model scores. Formulas give more flexibility than static priority.
* **Rule set** *(product-specific)*: used to define caps on journey entry or concurrency. When a profile is eligible for more journeys than the cap allows, the priority assigned to each journey determines which journeys are selected, unless a ranking formula is used instead.
* **Ranking method** *(product-specific)*: the rule set property that is set to Formula to use a ranking formula, instead of the default Priority.
* **Ranking object** *(product-specific)*: the entity that the ranking formula will apply to. By default, the ranking object is set to Journey.
* **Criterion** *(product-specific)*: specifies which journeys a ranking score applies to, with a journey attribute, a logical operator and a matching condition (a typed or selected value, or a profile attribute). If the first criterion is true for a given decision item, it takes precedence over the next ones; if not, the decisioning engine moves on to the second criterion, and so on.
* **Expression**: assigns a ranking score to the journeys that meet a criterion. The last field holds an expression assigned to all journeys that do not meet the above criteria.
* **Journey priority**: a manual value assigned to the journey when creating a journey, which an expression can reference as a variable.
* **Code editor**: lets you express ranking formulas in PQL syntax with journey attributes, profile attributes, and static values. You switch to it with the dedicated button on top right of the screen.
* **`CAP_REACHED` / `LOWER_PRIORITY`**: identify, when investigating discards at the Data Lake level, whether a profile was excluded due to a cap being reached (`CAP_REACHED`) or a lower priority (`LOWER_PRIORITY`).

**Guardrails:**

* Formulas are assigned at the rule set level, not on individual journeys.
* Only one rule set can be applied to a journey at a time.
* Switching to the code editor prevents you from reverting back to the default builder view for this formula.

**Prerequisites and permissions:**

* The feature is in Limited Availability: contact your Adobe representative to gain access.
* Ranking formulas are only available to organizations that have purchased the Decisioning add-on offering.

**Terminology:**

* Canonical name: Ranking formula — variants: formula.

**FAQ:**

* **Where do I create a ranking formula?** Go to Decisioning > Orchestration ranking, select the Ranking formulas tab, then select Create formula.
* **Which domain do I select for the rule set?** Make sure you select the Journey domain, then set the Ranking method to Formula and select your ranking formula from the drop-down list.
* **What can an expression that assigns a ranking score reference?** The journey priority, the score of the AI model that you optionally selected, a profile attribute, a journey attribute, a static value, or a combination of all of these.
* **What ranking score do journeys that meet no criterion get?** The expression that you build in the last field, which is assigned to all journeys that do not meet the above criteria.
* **Can I go back to the builder view after using the code editor?** No. Switching to the code editor prevents you from reverting back to the default builder view for this formula.
* **How do I find out why a profile was excluded?** Use the queries that the page links to, to investigate discards at the Data Lake level and identify `CAP_REACHED` or `LOWER_PRIORITY`, and see the Journey Capping and Conflicts section in the Overview report.

**Examples:**

* Refined criterion: Criterion 1 is Journey tags contain Loyalty, with an additional condition that Loyalty status equals Gold for Criterion 1 to be true.
* Example 1 (journey tags): if the journey has a "Marketing" tag, the ranking score is the journey priority; if the journey has a "Promo" tag, the ranking score is the AI model score.
* Example 2 (loyalty status): if the journey has a "Loyalty" tag and the profile's loyalty status is Gold, the ranking score is the journey priority plus 5; for Silver, it is the journey priority plus 2. If none of these conditions are met, the ranking score is the journey priority.

**Related pages:**

* To define caps on journey entry or concurrency and create a rule set: [rule sets](/help/using/conflict-prioritization/rule-sets.md)
* To choose the journey attribute of a criterion: [journey attribute](/help/using/building-journeys/journey-properties.md)
* To create or open the journey that the rule set is applied to: [creating a journey](/help/using/building-journeys/journey-gs.md)
* To monitor how your rule sets and ranking formulas perform: [Journey Capping and Conflicts](/help/using/reports/channel-report-cja.md)

**Personas:**

* **marketer:** Can create a ranking formula from Decisioning > Orchestration ranking, with criteria built on a journey attribute, a logical operator and a matching condition. Can assign ranking scores with the journey priority, the AI model score, a profile or journey attribute, or a static value. Can assign the formula to a rule set with the Journey domain and the Formula ranking method, then apply that rule set to journeys. The page states that formulas are assigned at the rule set level, not on individual journeys. Where: "Create a ranking formula".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Go to Decisioning > Orchestration ranking, then select the Ranking formulas tab.
* **Success check:** You can select the formula from the list to view its details, and it is then available when you configure a rule set.
* **Previous:** To define caps on journey entry or concurrency: [rule sets](/help/using/conflict-prioritization/rule-sets.md)
* **Next:** To monitor how your rule sets and ranking formulas perform: [Journey Capping and Conflicts](/help/using/reports/channel-report-cja.md)

+++

<!-- ai-section-version: 1 | source-hash: 49c4241c -->
