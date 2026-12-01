---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page lists the guardrails and limitations of the legacy Decision Management capability, covering decision requests, decisions, collections, collection qualifiers, offers, eligibility rules, ranking formulas, other objects and configurations.

**Intents:**

* Check the Decisioning API and Edge Decisioning API request rates per second for an organization in legacy Decision Management.
* Check how many offers can be returned per response and how many offer rules can be involved per request.
* Check the limits on decisions, collections, collection qualifiers, offers, placements and AI ranking models in legacy Decision Management.
* Check the size, attribute and nesting limits of eligibility rules and ranking formulas.
* Understand how the total configuration count is calculated from capping rules and placements.

**Glossary:**

* **Delivery throughput** *(product-specific)*: The number of decision responses that can be delivered by the Decision Management app service in a specified amount of time.
* **Total configuration count** *(product-specific)*: The total number of capping rules that exist in your sandbox. For each capping rule that is applied across all placements, the rule must be multiplied across all placements associated with the specified offer.

**Guardrails:**

* Decision requests:
  * Decisioning API requests per second: 500 per Organization.
  * Edge Decisioning API requests per second with Edge Segmentation: 1,500 per Organization.
  * Edge Decisioning API requests per second without Edge segmentation: 5,000 per Organization.
  * Offers Returned per response: up to 30 per decision scope or 100 in total.
  * Max number of offer rules involved per request: 100.
* Decisions:
  * Total decisions: 10K.
  * Live decisions: 1K.
  * Placements per decision: 30.
* Collections:
  * Offers per collection: 500.
  * Collections: 10K.
  * Collections per decision: 30.
* Collection qualifiers:
  * Collection qualifier per offer or collection: 20.
  * Total collection qualifiers: 1,000.
* Offers:
  * Total offers: 10K.
  * Max number of active offers per sandbox: 10K.
  * Max size of offers including attributes (1KB), max of 30 attributes: 1KB.
  * Max offer representation size (total for all placements): 1KB.
* Eligibility rules:
  * Total decision rules and ranking formulas: 10K combined.
  * Max number of profile attributes per rule: 25.
  * Max number of context data attributes per rule: 30.
  * Max size of PQL rule: 15K (UTF-8).
  * Max number of nesting levels: 30.
* Ranking formulas:
  * Max size of ranking formula PQL: 8K (UTF-8).
  * Max number of profile attributes: 25.
  * Max number of context data attributes: 30.
  * Max number of nesting levels: 30.
* Others:
  * Placements: 1000.
  * AI ranking model: 5.
  * Frequency Capping - Max number of capping rules per offer: 10.
* Configurations: the total number of configurations that Decision management supports cannot exceed 20,000 (hard limit).

**Applicability:**

* Applies: users still working with the legacy Decision Management system.
* Does not apply: the new Decisioning capability.
* Does not apply: the Web and code-based experience channels (Decision management is not available with them).

**Terminology:**

* Canonical name: Decision Management — variants: Decision management, legacy Decision Management system
* Do not confuse: "Decision Management" (legacy capability) ≠ "Decisioning" (new capability)

**FAQ:**

* **Does this page cover the new Decisioning capability?** No. This page covers the legacy Decision Management capability; for Decisioning, refer to Decisioning guardrails & limitations.
* **Is Decision management available with the Web and code-based experience channels?** No. To personalize content in these channels with decision policies, use Decisioning.
* **How many Decisioning API requests per second are supported?** 500 per Organization.
* **How many offers can be returned per response?** Up to 30 per decision scope or 100 in total.
* **How many configurations does Decision management support?** The total number of configurations that Decision management supports cannot exceed 20,000. The total configuration count is the total number of capping rules that exist in your sandbox; for each capping rule that is applied across all placements, the rule must be multiplied across all placements associated with the specified offer.

**Related pages:**

* For guardrails of the new Decisioning capability: [Decisioning guardrails & limitations](/help/using/experience-decisioning/decisioning-guardrails.md)
* To find out which capability you are using: [Learn about Decisioning](/help/using/experience-decisioning/gs-experience-decisioning.md)
* For the complete list of Journey Optimizer guardrails and limitations: [Journey Optimizer guardrails and limitations](/help/using/start/guardrails.md)
* For capping rules, which make up the total configuration count: [capping rules](/help/using/offers/offer-library/add-constraints.md)
* For placements associated with an offer: [placements](/help/using/offers/offer-library/creating-placements.md)

**Personas:**

* **marketer:** Can check the Decisions table for the limits on decisions in legacy Decision Management. Can check the Collections table for the limits on collections. Can check the Collection qualifiers table for the limits on collection qualifiers. Can check the Offers table for the limits on offers. Can check the Eligibility rules table for the limits on eligibility rules. Can check the Ranking formulas table for the limits on ranking formulas. The page states that the total number of configurations that Decision management supports cannot exceed 20,000. Where: "Guardrails".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Keep the guardrails and limitations of this page in mind when working with the legacy Decision Management system.

+++

<!-- ai-section-version: 1 | source-hash: 4442d16b -->
