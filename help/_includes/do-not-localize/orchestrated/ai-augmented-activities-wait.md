---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to configure the Wait activity, a Flow control component in Orchestrated campaigns, to introduce a timed delay (Duration or Fixed time) between two activities, or to pause the campaign until the result of a query meets a success condition (Query, Limited Availability).

**Intents:**

* Understand what the Wait activity does in an Orchestrated campaign.
* Add a Wait activity between two activities in an Orchestrated campaign.
* Choose between a Duration wait, a Fixed time wait, and a Query wait (Limited Availability).
* Configure a Duration wait in seconds, minutes, hours, or days.
* Configure a Fixed time wait using a specific date and time.
* Pause an Orchestrated campaign until data in a table meets a condition, using a Query wait (Limited Availability).
* Configure a Query wait with a schema, an output expression, an output variable, a success condition, and a timeout.
* Handle the case where the success condition isn't met in time, using the Timeout transition.

**Glossary:**

* **Wait**: a Flow control component used to introduce a delay between two activities in an Orchestrated campaign *(product-specific)*
* **Duration**: a Wait type that specifies a delay in seconds, minutes, hours, or days before proceeding to the next activity *(product-specific)*
* **Fixed time**: a Wait type that sets a specific date and time after which the next activity starts *(product-specific)*
* **Flow control**: the category of component that the Wait activity belongs to *(product-specific)*
* **Query**: a Wait type that pauses the campaign until the result of a query on a schema meets a success condition, within a timeout; Limited Availability *(product-specific)*
* **Output variable**: the variable that stores the query result of a Query wait (Limited Availability), referenced as $(vars/@<variable name>) in the success condition *(product-specific)*
* **Success condition**: the condition the output variable of a Query wait (Limited Availability) must meet for the campaign to continue through the main outbound transition *(product-specific)*
* **Timeout transition**: the outbound transition that a Query wait (Limited Availability) follows when the success condition is still false at the end of the timeout *(product-specific)*

**Guardrails:**

* Data in temporary tables does not persist beyond 5 days.
* When using Duration or Fixed time waits, the elapsed time until the next activity completes must stay within that 5-day limit so intermediate data remains available.
* The Query type is only available for a set of organizations (Limited Availability).
* A Query wait requires a schema, an expression, an output variable, a success condition, and a timeout (2 hours by default).
* With the None aggregate function (the default), the query of a Query wait returns the value of a single record.
* In the success condition, reference a numeric output variable without quotes.
* Changing the schema of a Query wait clears its expression and filter.
* Once an activity is connected to the Timeout transition, the Wait type can't be changed.

**Terminology:**

* Canonical name: Wait — category: Flow control
* Do not confuse: "Duration" (a relative delay in seconds, minutes, hours, or days) ≠ "Fixed time" (an absolute date and time after which the next activity starts) ≠ "Query" (waits until a query result meets a success condition; Limited Availability)
* Do not confuse: the "Query" Wait type (pauses the campaign until data meets a condition; Limited Availability) ≠ the Build audience and Incremental query activities (query data to define an audience)
* Do not confuse: the Timeout transition (followed when the success condition isn't met in time) ≠ an activity error (the query or the condition can't be evaluated)

**FAQ:**

* **Q: What does the Wait activity do?** — It introduces a delay between two activities in an Orchestrated campaign so follow-up activities are better timed and more relevant to user engagement.
* **Q: What are the Wait types?** — Duration (a delay in seconds, minutes, hours, or days), Fixed time (a specific date and time after which the next activity starts), and Query (wait until the result of a query meets a success condition, within a timeout; Limited Availability).
* **Q: How do I pause a campaign until data is available in a table?** — Use a Query wait (Limited Availability): select the schema, define the expression, an optional aggregate function and filter, name the output variable, then set a success condition and a timeout.
* **Q: What happens if the success condition is never met?** — For a Query wait (Limited Availability), when the timeout is reached, the campaign continues through the Timeout transition. Connect the activities to run in that case, for example an Alert activity.
* **Q: How often does a Query wait run its query?** — The Query type is in Limited Availability. The query runs as soon as the activity starts, then again at regular intervals while the success condition is false.
* **Q: Why can't I change the type of a Query wait?** — The Query type is in Limited Availability. Once an activity is connected to the Timeout transition, the type is locked. Remove the activities connected to this transition first.
* **Q: Is there a limit on how long a Wait can run?** — Data in temporary tables does not persist beyond 5 days, so the elapsed time until the next activity completes must stay within that limit for intermediate data to remain available.
* **Q: What is a typical use case for the Wait activity?** — Waiting a few days after an email delivery to track opens and clicks before sending a follow-up message.

**Examples:**

* Birthday promo code reminder: an email with a promo code is sent to profiles celebrating their birthdays; after a 2-day Wait, a mobile message is sent to the same group as a reminder that their birthday promo code is about to expire.
* Purchase total threshold (Query wait, Limited Availability): a Query wait on the Purchases schema sums the Price attribute (filter: Price is not empty) into the totalPrice output variable, with the success condition $(vars/@totalPrice) > 1000 and a 2-hour timeout.

**Personas:**

* **marketer:** Can add a Wait activity between two activities in an Orchestrated campaign, using a Duration wait, a Fixed time wait, or a Query wait (Limited Availability). Can configure a Duration wait in seconds, minutes, hours, or days, or configure a Fixed time wait with a specific date and time. Can configure a Query wait that pauses the campaign until a query result meets a success condition, and connect activities to its Timeout transition. The page states that data in temporary tables does not persist beyond 5 days, so the wait must complete within that limit. Where: "Configuration", "Wait until data meets a condition".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Add a Wait activity into your Orchestrated campaign.

+++

<!-- ai-section-version: 1 | source-hash: ef5f3c94 -->
