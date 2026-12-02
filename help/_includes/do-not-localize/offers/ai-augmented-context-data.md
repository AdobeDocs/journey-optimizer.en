---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to leverage context data in the decisioning engine of the legacy Decision Management capability, with Decisioning and Edge Decisioning API requests.

**Intents:**

* Leverage context data in the decisioning engine of the legacy Decision Management capability, for example to design a decision rule.
* Use context data in eligibility rules or in ranking formulas, in Decisioning API requests and in Edge Decisioning API requests.
* Check the guardrails and limitations of context data before starting.
* Find out whether you are using the legacy Decision Management capability or the new Decisioning capability.

**Glossary:**

* **Context data** *(product-specific)*: Data sent as part of the decisioning request.

**Guardrails:**

* Only Edge Decisioning API requests can use context data to personalize content.
* Because of the different way of passing context between Decisioning and Edge Decisioning calls, context-based eligibility rules and ranking formulas are not interchangeable between Decisioning and Edge Decisioning calls.
* Testing with the `dryrun` parameter is possible with the Decisioning API only. It is not available with the Edge Decisioning API.
* Setting the `dryrun` parameter to `true` with the Decisioning API does not impact caps and the number of propositions.

**Terminology:**

* Canonical name: Decision Management — variants: legacy Decision Management capability
* Canonical name: Decisioning API — variants: Decisioning API requests, Decisioning requests, Decisioning calls
* Canonical name: Edge Decisioning API — variants: Edge Decisioning API requests, Edge Decisioning requests, Edge Decisioning calls
* Do not confuse: "Decision Management" (the legacy capability this page covers) ≠ "Decisioning" (the new capability).
* Do not confuse: "Decisioning API requests" ≠ "Edge Decisioning API requests" (context data is defined differently between the two types of requests).

**FAQ:**

* **What is context data?** Data sent as part of the decisioning request is considered as context data.
* **Where can context data be used in Decisioning and Edge Decisioning API requests?** For both types of requests, context data can be used in eligibility rules or in ranking formulas.
* **Can context data be used to personalize content?** Only Edge Decisioning API requests can use context data to personalize content.
* **Can context-based eligibility rules and ranking formulas be reused between Decisioning and Edge Decisioning calls?** No. They are not interchangeable, because of the different way of passing context between Decisioning and Edge Decisioning calls.
* **Can I test with the `dryrun` parameter with the Edge Decisioning API?** No. Testing with the `dryrun` parameter is possible with the Decisioning API only.
* **Does setting the `dryrun` parameter to `true` impact caps?** With the Decisioning API, setting this parameter to `true` does not impact caps and the number of propositions.

**Examples:**

* Legacy Decision Management: a decision rule that requires the current weather to be ≥80 degrees at the time the decision request is made, using context data in the decisioning engine.

**Related pages:**

* For context data in the new Decisioning capability: [Leverage context data in Decisioning](/help/using/experience-decisioning/context-data.md)
* To find out which capability you are using: [Learn about Decisioning](/help/using/experience-decisioning/gs-experience-decisioning.md)
* For detailed information on how to use context data in Edge Decisioning requests: [Use context data in Edge Decisioning requests](/help/using/offers/context-data-edge.md)
* For detailed information on how to use context data in Decisioning requests: [Use context data in Decisioning requests](/help/using/offers/context-data-decisioning.md)

**Personas:**

* **developer:** Can use context data in eligibility rules or in ranking formulas, for both Decisioning and Edge Decisioning API requests. Can use context data to personalize content, but only with Edge Decisioning API requests. Can test with the `dryrun` parameter with the Decisioning API only, not with the Edge Decisioning API. The page states that context-based eligibility rules and ranking formulas are not interchangeable between Decisioning and Edge Decisioning calls. Where: "Guardrails".

**Onboarding:**

* **Level:** Experienced
* **First minimal step:** Check the guardrails and limitations of context data before starting.

+++

<!-- ai-section-version: 1 | source-hash: 29168b1d -->
