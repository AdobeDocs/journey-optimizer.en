---
solution: Journey Optimizer
product: journey optimizer
title: Coworker for Decisioning
description: Discover the CX Enterprise Coworker skills available for Decisioning in Adobe Journey Optimizer, including the Decisioning Explainer, Decisioning Rule Workflow, and Decisioning Offer Item Workflow skills, with in-depth guidance and sample prompts.
feature: Overview
topic: Artificial Intelligence
role: User
level: Beginner
mini-toc-levels: 1
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: bb359667-ec7d-4d4b-8663-5850fc219d32
    internal-label: Administration
subfeature_v2:
  - id: fdac7813-bd56-47ae-9f6d-fa94ad1c5dee
    internal-label: Overview
role_v2:
  - id: b69b2659-1057-424e-8fc5-ed9e016dc554
    internal-label: User
level_v2:
  - id: e8ccd51f-da0d-4e3b-939b-e30d5ebb1ea5
    internal-label: Beginner
---

# Coworker for Decisioning {#experience-decisioning-coworker-skills}

>[!BEGINSHADEBOX]

**On this page:** See what Coworker can do for your offers and decisioning rules, with prompts to try for each skill.

>[!ENDSHADEBOX]

Describe the offer you need, and Coworker builds the decision item with you. Coworker also writes, explains, and tests your eligibility rules and ranking formulas, and tells you why a profile saw an offer or not. New to Coworker? Start with [Use Coworker in Journey Optimizer](../start/coworker.md).

| Skill | What it does |
| --- | --- |
| [Decisioning Offer Item Workflow](#decisioning-offer-item-workflow) | Creates and manages decision items from a description. |
| [Decisioning Rule Workflow](#rules-ranking) | Creates, explains, tests, and optimizes eligibility rules, ranking formulas, and frequency capping expressions. |
| [Decisioning Explainer](#decisioning-explainer) | Explains why an offer was or wasn't shown to a profile or segment. |

## Decisioning Offer Item Workflow {#decisioning-offer-item-workflow}

Describe what you need, and Coworker builds the [decision item](items.md) with you in chat, including its labels or tags, eligibility (based on an audience or an existing rule), schedule, frequency capping, content fragments, and custom attributes, so you don't have to fill in each field of the creation form yourself. You can also update, approve, unapprove, archive, or permanently delete decision items, and create or update several items at once from a CSV file or a list.

| You want to | Ask Coworker |
| --- | --- |
| Create a decision item | *Create a decision item for a 20% off summer sale offer.* |
| Cap an item on a placement | *Create an offer capped on a placement named like drc.* |
| Set the dates | *Make this item available from December 1 to December 31.* |
| Limit impressions | *Limit this item to three impressions per profile per week.* |
| Target an audience | *Make this item eligible for members of the Gold loyalty audience.* |
| Approve an item | *Approve the Summer Sale item.* |
| Archive an item | *Archive this offer.* |
| Create items in bulk | *Create decision items from this CSV file.* |

>[!BEGINSHADEBOX]

**Good to know:**

* This skill does not author eligibility rules or manage catalogs, collections, or selection strategies. To create or edit eligibility rules and ranking formulas, use [Decisioning Rule Workflow](#rules-ranking).
* For frequency capping, you can use named web or email placements, or custom PQL conditions.
* **Tips**: include the item name and the purpose of the offer in your first message, and mention the audience, dates, or frequency limits you want, so Coworker can create the item with fewer follow-up questions.
* Check the attributes and constraints of the item Coworker created before you approve it. [Learn more about approving decision items](items.md#approve)
* Permanent deletion can't be undone. Name the item you want to delete, and consider archiving it instead.
* For the manual steps, see [Define the decision item's attributes](items.md#attributes), [Configure the decision item's eligibility](items.md#eligibility), [Set capping rules](items.md#capping), and [Manage decision items](items.md#manage).

>[!ENDSHADEBOX]

## Decisioning Rule Workflow {#rules-ranking}

Describe the logic you need in plain language: Coworker writes the PQL for your eligibility rules, ranking formulas, and frequency capping expressions, without you writing or manually validating PQL syntax. It also finds and explains existing rules and formulas, fixes and validates expressions, simulates them against up to 3 test profiles, optimizes them, and deletes the ones you no longer need.

| You want to | Ask Coworker |
| --- | --- |
| Create a rule | *Create an eligibility rule targeting loyalty members in tier 2 or above.* |
| Change a rule | *Modify this rule to also exclude customers in the suppression list.* |
| Understand a rule or formula | *What does this ranking formula actually do?* |
| Test a rule | *Simulate this rule with test profiles.* |
| Shorten a rule | *This rule is hitting PQL size limits — can you shorten it?* |
| Find your formulas | *List ranking formulas.* |
| Fix a rule | *Fix this eligibility rule.* |
| Create a capping expression | *Create a capping rule that counts click events.* |
| Delete a rule | *Delete this rule.* |

>[!BEGINSHADEBOX]

**Good to know:**

* This skill is scoped to eligibility rules, ranking formulas, and offer-item frequency capping expressions. It doesn't create or edit selection strategies or decision policies.
* Simulation tests an eligibility rule or ranking formula against up to three profiles, including AI-generated edge cases, and returns pass/fail results or ranked offers with numeric scores.
* Optimization rewrites a rule or formula with more concise syntax to meet the PQL size limits, without changing its logic or outcome.
* **Tips**: state the exact audience, attribute, or exclusion condition you want, and make sure the rule or formula you mean is open or clearly identified. When you simulate, ask Coworker to generate edge-case profiles to stress-test a condition, not just typical ones.
* Check a generated or optimized rule's logic and simulation results before publishing it. Before deleting a rule or formula, name it and check where it is used.
* For the manual steps, see [Build a rule with AI](rules.md#build-rule-with-ai), [Simulate your rule](rules.md#simulate-rules), [AI-powered rule optimization](rules.md#optimize), [Access rules](rules.md#access), [Create ranking formulas](ranking/ranking-formulas.md), [Simulate your ranking formula](ranking/ranking-formulas.md#simulate-ranking-formula), and [AI-powered formula optimization](ranking/ranking-formulas.md#optimize).

>[!ENDSHADEBOX]

## Decisioning Explainer {#decisioning-explainer}

Ask why an offer was or wasn't shown to a profile, or why a segment isn't seeing it. For the requested profile or segment and time window, Coworker walks the full decisioning stack: which offers were eligible, which eligibility rule included or excluded each one, whether frequency or fatigue capping suppressed the offer, the final ranking scores and which strategy or AI model produced them, and which candidate pool (item collection) the profile was evaluated against.

| You want to | Ask Coworker |
| --- | --- |
| Explain a decision | *Why did profile 12345 see Offer X on May 15th?* |
| Find the rule that excluded someone | *Which eligibility rule excluded this customer?* |
| Understand a visibility change | *Why has Offer Y stopped showing to returning customers in the last 7 days?* |
| Check capping | *Was this offer capped for profile X?* |
| Compare two offers | *Why did Offer A rank above Offer B for this profile?* |
| See the ranking scores | *What was the ranking score for each offer in this decision?* |
| Explain a segment's results | *Why isn't my loyalty segment seeing this offer?* |

>[!BEGINSHADEBOX]

**Good to know:**

* Decisioning Explainer is read-only: it explains decisions but does not modify rules, ranking formulas, or selection strategies.
* **Tips**: give the profile ID, offer name, or segment name to get a precise trace, and a date or date range when you ask why an offer's visibility changed. For scoring details, ask explicitly for the ranking score or the factors that influenced the outcome. To find out why a group of profiles isn't seeing an offer, ask about the segment rather than a single profile.
* To check this yourself in Journey Optimizer, see [Troubleshooting checklist](decisioning-troubleshooting.md#troubleshooting), [Capping](decisioning-troubleshooting.md#capping), and [Rank the qualifying items](decisioning-troubleshooting.md#ranking).

>[!ENDSHADEBOX]

{{$include /help/_includes/do-not-localize/experience-decisioning/ai-augmented-experience-decisioning-coworker-skills.md}}
