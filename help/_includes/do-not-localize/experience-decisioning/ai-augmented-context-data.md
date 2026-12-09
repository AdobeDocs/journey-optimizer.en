---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** Define and feed context data from Adobe Experience Platform into Decisioning so you can use real-time information sent at the time of the decision request in your decision rules and ranking formulas.

**Intents:**

* Create an Experience Event schema in Adobe Experience Platform and its associated dataset.
* Create an Adobe Experience Platform datastream that uses the Experience Event schema and the event dataset, with the Adobe Journey Optimizer option enabled.
* Use context data when creating a decision rule.
* Use context data when editing a ranking formula.

**Glossary:**

* **Context data** *(product-specific)*: Data defined in Adobe Experience Platform and sent in at the time of a decision request.
* **Context Data tab** *(product-specific)*: The tab available when creating a decision rule, where the data you defined integrates into Decisioning.

**Guardrails:**

* Context data does not include historical data.
* Once the datastream is saved, the selected dataset's information typically becomes available in Decisioning within approximately 24 hours.

**Prerequisites and permissions:**

* To use context data, you first need to define the data you want to make available in Decisioning.

**Applicability:**

* Does not apply: Decisioning based on context attributes is not supported in API triggered campaigns.

**Terminology:**

* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Platform.
* Canonical name: Experience Data Model — Acronym: XDM.
* Canonical name: context data.

**FAQ:**

* **Does context data include historical data?** No. Context data is defined in Adobe Experience Platform and is sent in at the time of a decision request. It does not include historical data.
* **Where can I use context data in Decisioning?** In the Context Data tab available when creating a decision rule. You can also leverage the data when editing a ranking formula.
* **Which service do I add to the datastream?** Select "Adobe Experience Platform" as the service, select the event dataset created earlier and enable the Adobe Journey Optimizer option.
* **When does the selected dataset's information become available in Decisioning?** Once the datastream is saved, the selected dataset's information is automatically fetched and integrated into Decisioning, typically becoming available within approximately 24 hours.
* **Can I use Decisioning based on context attributes in API triggered campaigns?** No. Decisioning based on context attributes is not supported in API triggered campaigns.

**Examples:**

* Decision rule: design a decision rule that requires the current weather to be ≥80 degrees at the time the decision request is made.

**Related pages:**

* To use context data in decision rules: [decision rules](/help/using/experience-decisioning/rules.md)
* To use context data in ranking formulas: [ranking formulas](/help/using/experience-decisioning/ranking/ranking.md)
* For the restriction on Decisioning based on context attributes in API triggered campaigns: [API triggered campaigns](/help/using/campaigns/api-triggered-campaigns.md)

**Personas:**

* **marketer:** Can create an Experience Event schema and its dataset, then a datastream with the event dataset and the Adobe Journey Optimizer option enabled. Can then use context data in the Context Data tab when creating a decision rule, or when editing a ranking formula. The page states that context data does not include historical data. Where: "Intents".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Create an Experience Event schema in Adobe Experience Platform and its associated dataset.
* **Success check:** Once the datastream is saved, the selected dataset's information is integrated into Decisioning, typically becoming available within approximately 24 hours.
* **Next:** To use context data when creating a decision rule: [decision rules](/help/using/experience-decisioning/rules.md); To use context data when editing a ranking formula: [ranking formulas](/help/using/experience-decisioning/ranking/ranking.md)

+++

<!-- ai-section-version: 1 | source-hash: 4554ef49 -->
