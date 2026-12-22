---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page lists the guardrails and limitations of Decisioning for decision requests, decision items, item collections, decision policies, eligibility rules, ranking formulas, and configurations.

**Intents:**

* Check the limits that apply to decision requests, decision items, and item collections in Decisioning.
* Check the limits that apply to decision policies, eligibility rules, and ranking formulas in Decisioning.
* Avoid fallback offers being returned when multiple decision requests arrive at the exact same millisecond with the same timestamp.
* Check the total number of configurations that Decisioning supports and what the configuration count includes.
* Find the complete list of Journey Optimizer guardrails and limitations.

**Glossary:**

* **Total configuration count** *(product-specific)*: The total number of capping rules that exist in your sandbox.

**Guardrails:**

* Decision requests: Code-based experience API request with decision policy using Edge segmentation: 1500.
* Decision requests: Code-based experience API request with decision policy not using Edge segmentation: 5000.
* Decision requests: Max number of Surface URIs per Edge decisioning request: 30.
* Decision items: Total decision items: 10K.
* Decision items: Max size of items including attributes: 1KB, with a max of 30 attributes.
* Decision items: Frequency rules, max number of capping rules per decision item: 10.
* Decision items: Max number of AEM Content Fragments per decision item: 5.
* Item collections: Item collections: 10K.
* Item collections: Total decision items per collection: 500.
* Decision policy: Number of selection strategies and manual items per decision policy: 10.
* Decision policy: Max decision items returned per decision policy: 30.
* Decision policy: Max decision policies per email: 10.
* Eligibility rules: Total Decision Rules and Ranking Formulas: 10K combined.
* Eligibility rules: Max number of profile attributes per rule: 25.
* Eligibility rules: Max number of context data attributes per rule: 30.
* Eligibility rules: Max size of PQL rule: 15K (UTF-8).
* Eligibility rules: Max number of nesting levels: 30.
* Ranking formulas: Max size of ranking formula PQL: 8K (UTF-8).
* Ranking formulas: Max number of profile attributes: 25.
* Ranking formulas: Max number of context data attributes: 30.
* Ranking formulas: Max number of nesting levels: 30.
* Others: Number of custom attributes per items catalog schema: 100. The limit applies per sandbox, because all catalogs share the same offer item schema. The count includes deprecated fields and fields with empty or null values. It is currently enforced when the decision policy is built, not when you save a decision item, and the build fails when the limit is exceeded.
* Others: Total Placements: 1K.
* Others: AI Ranking Model: 5.
* Others: Web channel response payload size: 64 KiB.
* Configurations: The total number of configurations that Decisioning supports cannot exceed 20,000 (hard limit).

**Terminology:**

* Canonical name: Adobe Experience Manager — Acronym: AEM — variants: AEM

**FAQ:**

* **How many decision items can a decision policy return?** The max number of decision items returned per decision policy is 30.
* **How many decision items can an item collection contain?** The total number of decision items per collection is 500.
* **Why can fallback offers be returned instead of personalized ones?** When multiple decision requests arrive at the exact same millisecond with the same timestamp, the system may process them out of order or treat them as duplicates, which can result in fallback offers.
* **How many configurations does Decisioning support?** The total number of configurations cannot exceed 20,000; the count is the total number of capping rules that exist in your sandbox.
* **How many decision policies can an email have?** The max number of decision policies per email is 10.

**Troubleshooting:**

* **Fallback offers are returned instead of personalized ones:** This can result from multiple decision requests that arrive at the exact same millisecond with the same timestamp, which the system may process out of order or treat as duplicates. To avoid this, remove the client-side timestamp from the decision request and let the platform assign one, or ensure each request carries a unique, current timestamp. You can also introduce brief delays or deduplication logic on the client side when concurrent requests from the same profile are expected within the same millisecond window.

**Related pages:**

* For the complete list of Journey Optimizer guardrails and limitations: [Journey Optimizer guardrails and limitations](/help/using/start/guardrails.md)
* For the capping rules that make up the total configuration count: [capping rules](/help/using/experience-decisioning/items.md)

**Personas:**

* **marketer:** Can add up to 5 AEM Content Fragments and up to 10 capping rules per decision item, as the Decision items table lists. Can include up to 500 decision items per collection, as the Item collections table lists. Can use up to 10 selection strategies and manual items per decision policy, as the Decision policy table lists. Can add up to 10 decision policies per email, as the Decision policy table lists. The page states that the total number of configurations that Decisioning supports cannot exceed 20,000. Where: "Guardrails".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Keep the guardrails and limitations listed on this page in mind to ensure optimal use of Decisioning.

+++

<!-- ai-section-version: 1 | source-hash: ebec0c03 -->
