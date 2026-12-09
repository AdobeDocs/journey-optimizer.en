---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page describes the three Coworker skills for Decisioning in Adobe Journey Optimizer (Decisioning Explainer, Decisioning Rule Workflow, and Decisioning Offer Item Workflow), with use cases, sample prompts, and prompting best practices.

**Intents:**

* Understand why an offer was or was not shown to a profile, or why a segment of profiles is not seeing an offer.
* Create, explain, fix, validate, simulate, optimize, and delete eligibility rules and ranking formulas through natural-language prompts.
* Create frequency capping expressions for decision items from a plain-language description.
* Create decision items in chat, and update, approve, unapprove, archive, or permanently delete them.
* Create or update several decision items at once from a CSV file or a list.

**Glossary:**

* **Decisioning Explainer** *(product-specific)*: A Coworker skill that answers, in natural language, why a specific offer was or was not shown to a given profile, or why a segment of profiles is not seeing an offer. For the requested profile or segment and time window, it reviews which offers were eligible, which eligibility rule included or excluded each one, whether frequency or fatigue capping suppressed the offer, the final ranking scores and which strategy or AI model produced them, and the candidate pool the profile was evaluated against.
* **Decisioning Rule Workflow** *(product-specific)*: A Coworker skill for creating, understanding, testing, and managing decisioning logic without needing to write or manually validate PQL syntax. It covers natural language rule creation, finding and reviewing existing rules and formulas, plain-English explanation, fixing and validating expressions, simulation, PQL optimization, and deletion.
* **Decisioning Offer Item Workflow** *(product-specific)*: A Coworker skill that lets you create decision items by describing what you need in chat, so you do not have to manually fill in each field of the decision item creation form. Coworker can help you define the item's labels or tags, eligibility (based on an audience or an existing rule), schedule, frequency capping, content fragments, and custom attributes. For frequency capping, you can use named web or email placements, or custom PQL conditions.
* **Frequency capping expression** *(product-specific)*: In Decisioning Rule Workflow, an offer-item frequency capping expression that the skill creates for decision items from a plain-language description.
* **Simulation** *(product-specific)*: In Decisioning Rule Workflow, a test of an eligibility rule or ranking formula against test profiles, including AI-generated edge cases, that returns pass/fail results or ranked offers with numeric scores.
* **Edge case profiles**: Profiles that Coworker generates on request to stress-test a condition during simulation, in addition to typical profiles.
* **Fix and validate expressions**: In Decisioning Rule Workflow, repairing a broken PQL expression and validating it before you finalize it.
* **PQL optimization**: In Decisioning Rule Workflow, rewriting an existing rule or formula with more concise syntax to meet Journey Optimizer's PQL size limits without changing its logic or outcome.
* **Candidate pool** *(product-specific)*: The item collection that the profile was evaluated against, as traced by Decisioning Explainer.

**Guardrails:**

* Decisioning Explainer is read-only: it explains decisions but does not modify rules, ranking formulas, or selection strategies.
* Decisioning Rule Workflow is scoped to eligibility rules, ranking formulas, and offer-item frequency capping expressions. It does not create or edit selection strategies or decision policies.
* Decisioning Rule Workflow simulation runs against up to 3 test profiles.
* Decisioning Offer Item Workflow does not author eligibility rules or manage catalogs, collections, or selection strategies.
* Permanent deletion of a decision item cannot be undone.

**Prerequisites and permissions:**

* Decisioning Explainer: available for all customers who have access to Coworker and Decisioning.
* Decisioning Rule Workflow: available for all customers who have access to Coworker and Decisioning.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer.
* Synonyms: "Coworker" = "CX Enterprise Coworker"; "candidate pool" = "item collection".
* Do not confuse: Decisioning Explainer (explains decisions, read-only) ≠ Decisioning Rule Workflow (creates, explains, fixes, validates, simulates, optimizes, and deletes eligibility rules and ranking formulas, and creates frequency capping expressions).
* Do not confuse: Decisioning Rule Workflow (eligibility rules and ranking formulas) ≠ Decisioning Offer Item Workflow (decision items; does not author eligibility rules).
* Do not confuse: archive a decision item ≠ permanently delete a decision item (permanent deletion cannot be undone).

**FAQ:**

* **Can Decisioning Explainer change a rule or a ranking formula?** No. Decisioning Explainer is read-only: it explains decisions but does not modify rules, ranking formulas, or selection strategies.
* **Can Decisioning Rule Workflow create selection strategies?** No. It does not create or edit selection strategies or decision policies.
* **How many profiles can a simulation use?** Decisioning Rule Workflow simulates a rule or formula against up to 3 test profiles.
* **Which skill do I use to create or edit eligibility rules and ranking formulas?** Use Decisioning Rule Workflow. Decisioning Offer Item Workflow does not author eligibility rules.
* **Can I create several decision items at once?** Yes. With Decisioning Offer Item Workflow, provide a CSV file or a list to create or update multiple decision items in one conversation.
* **What frequency capping options does Decisioning Offer Item Workflow support?** You can use named web or email placements, or custom PQL conditions.

**Examples:**

* Decisioning Explainer: "Why did profile 12345 see Offer X on May 15th?"; "Which offers is this segment actually receiving?"
* Decisioning Rule Workflow: "Create an eligibility rule targeting loyalty members in tier 2 or above."; "Generate edge case profiles that stress-test this condition."; "Create a capping rule that counts click events."
* Decisioning Offer Item Workflow: "Create a decision item for a 20% off summer sale offer."; "Limit this item to three impressions per profile per week."; "Create decision items from this CSV file."

**Best practices:**

* Decisioning Explainer: provide the profile ID, offer name, or segment name to get a precise trace rather than a general answer.
* Decisioning Explainer: specify a date or date range when asking why an offer's visibility changed.
* Decisioning Explainer: ask explicitly for the ranking score or the factors that influenced the outcome when you want scoring detail.
* Decisioning Explainer: when investigating why a group of profiles is not seeing an offer, ask about the segment rather than a single profile to get the dominant reason.
* Decisioning Rule Workflow: when creating or modifying a rule, state the exact audience, attribute, or exclusion condition you want.
* Decisioning Rule Workflow: when asking for an explanation, simulation, or optimization, make sure the rule or formula you mean is open or clearly identified.
* Decisioning Rule Workflow: when simulating, ask Coworker to generate edge-case profiles to stress-test a condition, not just typical ones.
* Decisioning Rule Workflow: check a generated or optimized rule's logic and simulation results before publishing it.
* Decisioning Rule Workflow: name the rule or formula you want to delete, and check where it is used first.
* Decisioning Offer Item Workflow: include the item name and the purpose of the offer in your first message so Coworker can create the item with fewer follow-up questions.
* Decisioning Offer Item Workflow: mention the audience, dates, or frequency limits you want, rather than leaving them for later.
* Decisioning Offer Item Workflow: check the attributes and constraints of the item Coworker created before you approve it.
* Decisioning Offer Item Workflow: name the item you want to delete, and consider archiving it instead.

**Related pages:**

* For an overview of Coworker skills across Journeys, Loyalty, Content Management, and Decisioning in Journey Optimizer: [Coworker skills for Journey Optimizer](/help/using/start/ai-features.md)
* To learn more about decision item settings and how to approve decision items: [Create your first decision item](/help/using/experience-decisioning/items.md)

**Personas:**

* **marketer:** Can use Decisioning Explainer to understand why an offer was or was not shown to a profile or segment. With Decisioning Rule Workflow, create, explain, fix, validate, simulate, optimize and delete eligibility rules and ranking formulas, and create frequency capping expressions. With Decisioning Offer Item Workflow, create decision items in chat, then update, approve, unapprove, archive or permanently delete them. It can also create or update several decision items at once from a CSV file or a list. The page states that simulation runs against up to 3 test profiles, and that permanent deletion cannot be undone. Where: "Intents".

**Onboarding:**

* **Level:** Beginner
* **First minimal step:** Include the item name and the purpose of the offer in your first message so Coworker can create the decision item with fewer follow-up questions.
* **Previous:** For an overview of Coworker skills across Journeys, Loyalty, Content Management, and Decisioning in Journey Optimizer: [Coworker skills for Journey Optimizer](/help/using/start/ai-features.md)
* **Next:** To learn more about decision item settings and how to approve decision items: [Create your first decision item](/help/using/experience-decisioning/items.md)

+++

<!-- ai-section-version: 1 | source-hash: 62cf5b2a -->
