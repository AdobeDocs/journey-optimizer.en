---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** The Incremental query activity is a Targeting activity that runs a database query each time an Orchestrated campaign runs and outputs only records whose date field value is later than the date of the previous execution, so you avoid re-targeting the same people or re-exporting the same rows.

**Intents:**

* Add an Incremental query activity to an Orchestrated campaign that can run multiple times, for example when the campaign is scheduled or triggered by an external signal or API.
* Pick the Targeting dimension of the Incremental query activity in Audience and define its query with Add condition.
* Choose the Path to the date field under Processed data so that each run returns only rows whose date is after the last execution.
* Check the Last execution date of the Incremental query activity under Processed data.
* Pull only new sign-ups, new purchasers, or other "new since last run" segments into the next step of an Orchestrated campaign, for example email or mobile message.
* Send only new or updated rows to files for reporting or BI tools, without duplicating what was already exported.

**Glossary:**

* **Incremental query** *(product-specific)*: A Targeting activity that runs a database query each time the Orchestrated campaign runs and outputs only records whose date field value is later than the date of the previous execution.
* **Processed data** *(product-specific)*: The part of the Incremental query activity configuration where you choose the Path to the date field and where the Last execution date is displayed.
* **Path to the date field** *(product-specific)*: The date field that the Incremental query activity compares with the date of the last execution. Each run returns only rows whose date is after the last execution.
* **Last execution date** *(product-specific)*: A read-only field displayed under Processed data, below the Path to the date field, once the activity has run. It shows the date and time of the previous execution of the activity and is the cutoff date used by the next run.

**Guardrails:**

* A date field is required in the Path to the date field of the Incremental query activity, and the attribute must use the Date Time format.
* Eligibility depends only on the value of the date field, not on when the record was ingested. A record ingested after the previous execution is not returned if its date field value is older than the date of that execution.
* When a run of the Incremental query activity returns no rows, the Orchestrated campaign stops at the Incremental query. Activities after the Incremental query are not executed until there is data, when the campaign runs again.

**Terminology:**

* Canonical name: Incremental query — variants: Incremental query activity

**FAQ:**

* **When should I use the Incremental query activity?** Use it when the Orchestrated campaign can run multiple times, for example when you schedule the campaign weekly or when it is triggered by an external signal or API.
* **Which records does each run of the Incremental query activity return?** Each run returns only rows whose date field value is after the last execution, which avoids re-targeting the same people or re-exporting the same rows.
* **Is a record ingested after the previous execution always returned?** No. Eligibility depends only on the value of the date field. A record ingested after the previous execution is not returned if its date field value is older than the date of that execution.
* **What happens when a run of the Incremental query activity returns no rows?** The Orchestrated campaign stops at the Incremental query, and the activities after it are not executed until there is data, when the campaign runs again.
* **Where can I see the cutoff date used by the next run?** Once the activity has run, the read-only Last execution date field under Processed data shows the date and time of the previous execution of the activity, which is the cutoff date used by the next run.
* **What format must the date field use?** The attribute selected in the Path to the date field must use the Date Time format.

**Examples:**

* Welcome email to new gold members: an Orchestrated campaign that can be scheduled to run weekly, every Monday. The Incremental query activity selects gold members (first run: all current gold members; later runs: only profiles that became gold members since the previous execution), and the Email delivery activity sends the welcome email to the profiles output by the query, so each recipient receives the welcome email once.

**Related pages:**

* To pick the Targeting dimension in Audience: [Targeting dimensions](/help/using/orchestrated/target-dimension.md)
* To define the query with Add condition: [Learn how to use the rule builder](/help/using/orchestrated/orchestrated-rule-builder.md)

**Personas:**

* **marketer:** Can drop an Incremental query activity into an Orchestrated campaign, pick the Targeting dimension in Audience and define the query with Add condition. Can choose the Path to the date field under Processed data so that each run returns only rows whose date is after the last execution. Can check the read-only Last execution date field under Processed data once the activity has run. The page states that a date field is required, and the attribute must use the Date Time format. Where: "Configure the Incremental query activity".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Drop an Incremental query activity into your Orchestrated campaign.
* **Success check:** Once the activity has run, the Last execution date field is displayed under Processed data, below the Path to the date field.

+++

<!-- ai-section-version: 1 | source-hash: a670f519 -->
