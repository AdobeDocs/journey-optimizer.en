---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to create journey capping rules—entry capping and concurrency capping—inside a journey-domain rule set, and how they use priority scores to arbitrate which journeys a profile enters.

**Intents:**

* Create a Journey Entry Cap to limit journey entries over a period
* Create a Journey Concurrency Cap to limit simultaneous journey enrollments
* Use Prioritization look ahead to arbitrate entries based on priority scores over a chosen period
* Apply a journey rule set to a journey through the Capping rules drop-down
* Monitor exclusions in the Journey Exclusions table and with Query Service

**Glossary:**

* **Entry capping**: Limits the number of journey entries over a given period for a profile *(product-specific)*
* **Concurrency capping**: Limits how many journeys a profile can be enrolled in simultaneously *(product-specific)*
* **Prioritization look ahead**: Field that arbitrates journey entries based on priority scores over a chosen period, scanning upcoming scheduled Read-Audience journeys *(product-specific)*
* **Arbitration**: Using priority scores to arbitrate journey entries *(product-specific)*
* **Capping**: Field setting the maximum number of journeys a profile can enter or be enrolled in simultaneously *(product-specific)*
* **CAP_REACHED / LOWER_PRIORITY**: Discard sub-reasons that identify why a profile did not enter a journey *(product-specific)*

**Guardrails:**

* Journey capping rules can only be added to rule sets with the "journey" domain.
* Both entry capping and concurrency capping leverage priority scores to arbitrate entries.
* Durations are based on the UTC time zone (for example, a Daily cap resets at midnight UTC).
* For entry capping, the system takes into account the priority of upcoming scheduled journeys that have the same rule applied, and can suppress a profile from a lower-priority journey when a higher-priority one is scheduled.
* If a journey is activated immediately, it can take up to 10 minutes for the system to begin suppressing customers; a message displays if you try to publish with a start time less than 10 minutes away.
* A rule set can be applied to a maximum of 10 live journeys (enforced when you publish a journey).

**Terminology:**

* Canonical name: journey capping — variants: journey capping & arbitration
* Synonyms: none
* Do not confuse: "Journey Entry Cap" (entries over a period) ≠ "Journey Concurrency Cap" (simultaneous enrollments)

**FAQ:**

* **Q: What is the difference between entry and concurrency capping?** — Entry capping limits journey entries over a period; concurrency capping limits how many journeys a profile is enrolled in simultaneously.
* **Q: How are journey entries arbitrated?** — By priority scores; the Prioritization look ahead scans upcoming scheduled Read-Audience journeys to suppress entry when a higher-priority journey is coming up.
* **Q: How many journeys can a rule set be applied to?** — A maximum of 10 live journeys. The limit is enforced when you publish a journey.
* **Q: Why can suppression be delayed after activation?** — If a journey is activated immediately, it can take up to 10 minutes for the system to begin suppressing customers.
* **Q: How do I find why a profile did not enter a journey?** — Check the Journey Exclusions table in the journey report, or query the discard sub-reason (CAP_REACHED or LOWER_PRIORITY).

**Personas:**

* **marketer:** Can create a Journey Entry Cap or Journey Concurrency Cap rule and set the Capping field to the maximum number of journeys. Can use Prioritization look ahead to arbitrate entries, then apply the rule set to a journey via the Capping rules drop-down. The page states that if a journey is activated immediately, it can take up to 10 minutes for the system to begin suppressing customers. Where: "Create a journey capping rule".

**Onboarding:**

* **Level:** Beginner
* **First minimal step:** Navigate to the Business rules menu to access the rule sets inventory.
* **Success check:** Check the journey report's Journey Exclusions table to see if the rule set has led to any exclusion from the journey.
* **Next:** Activate the rule set after adding the capping rule: [Work with rule sets](/help/using/conflict-prioritization/rule-sets.md); Check the journey report for rule set exclusions: [Journey report](/help/using/reports/journey-global-report-cja.md)

+++

<!-- ai-section-version: 1 | source-hash: 3c40eca0 -->
