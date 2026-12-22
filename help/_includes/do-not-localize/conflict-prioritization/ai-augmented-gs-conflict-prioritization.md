---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** In Journey Optimizer, conflict detection, priority scores, and rule sets work together to help you avoid overlapping communications and control how often customers are messaged.

**Intents:**

* See if journeys or campaigns overlap in timeline, audience, or channel, using the conflict detection tool.
* Decide which message wins when a profile qualifies for several, by assigning priority scores to journeys and campaigns.
* Limit how often or how many messages a profile receives, using rule sets.
* Limit how often and how many journeys a customer can enter within a certain time frame, with journey capping and arbitration.
* Set frequency capping by communication type, such as Sales or Promotional, to prevent overloading customers with similar messages.
* Define quiet hours so that no messages are sent during specific periods.

**Glossary:**

* **Conflict detection tool** *(product-specific)*: A tool that identifies potential overlaps in journeys and campaigns. It lets you monitor elements such as timelines, audience overlap, and channel configurations.
* **Priority scores** *(product-specific)*: Scores assigned to each journey or campaign that control which campaigns or journeys take precedence when a customer qualifies for multiple communications.
* **Rule sets** *(product-specific)*: Groups of multiple rules that you apply to the journeys and campaigns of your choice, to limit how often and how many journeys a customer can enter within a certain time frame, or to control how often users receive messages depending on the type of communication. Rule sets include frequency capping, journey capping, and quiet hours.
* **Journey capping & arbitration** *(product-specific)*: Journey capping limits how often and how many journeys a customer can enter within a certain time frame: you can cap the number of journey entries for a profile or limit the number of journeys a customer can be enrolled in at the same time. Arbitration settings decide which journey a customer should enter if they qualify for multiple journeys, using priority scores to determine the best fit.
* **Frequency capping by channel and communication type** *(product-specific)*: Frequency capping set by communication type (for example, Sales or Promotional) that controls frequency across multiple channels, automatically excluding over-solicited profiles.
* **Quiet hours** *(product-specific)*: Time-based exclusions so that no messages are sent during specific periods (Email, Mobile message, Push, WhatsApp, custom channels).

**Guardrails:**

* In campaigns, priority score is available for the web, in-app, and code-based inbound channels only.
* For inbound channels such as web and mobile, only one campaign can be shown at any given time.
* It can take up to 10 minutes after a customer has entered a journey for the profile counter value to be updated. If a profile enters two journeys within a short window, the second journey may not correctly recognize that the frequency cap has already been reached, potentially allowing the profile to enter both journeys.
* Capping is supported for all identity namespaces, regardless of the namespace priority defined in the sandbox.
* Capping is applied independently per namespace: counters for one namespace are tracked separately and do not affect capping for any other namespace.
* When multiple audience qualification journeys are activated by the same audience qualification event, counts for entry capping will not be accurate. If counts are below the cap, the journey will continue to arbitrate, but it will not be able to get the most up-to-date counts with simultaneous activations.

**Applicability:**

* Conflict management and prioritization tools: applies to campaigns.
* Conflict management and prioritization tools: applies to unitary, Audience Qualification, and Read audience journeys.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer

**FAQ:**

* **Which tool shows whether journeys or campaigns overlap?** The conflict detection tool. It lets you monitor elements such as timelines, audience overlap, and channel configurations.
* **How do I decide which message wins when a profile qualifies for several?** Assign a priority score to each journey or campaign, so that you can ensure that the most important message is delivered first.
* **Which campaign channels support priority score?** In campaigns, priority score is available for the web, in-app, and code-based inbound channels only.
* **Which journeys can use conflict management and prioritization tools?** Unitary, Audience Qualification, and Read audience journeys. The tools are also available for campaigns.
* **Can a profile enter two journeys even when the frequency cap is reached?** Potentially, yes. It can take up to 10 minutes after a customer has entered a journey for the profile counter value to be updated. If a profile enters two journeys within a short window, the second journey may not correctly recognize that the frequency cap has already been reached, potentially allowing the profile to enter both journeys.
* **Does capping work across identity namespaces?** Capping is supported for all identity namespaces and is applied independently per namespace. Counters for one namespace do not affect capping for any other namespace.

**Examples:**

* Typical flow for conflict management and prioritization: use conflict detection to spot overlaps, then apply priority scores and rule sets to control which messages are sent and how often.

**Related pages:**

* To detect potential conflicts in journeys and campaigns: [Identify potential conflicts](/help/using/conflict-prioritization/conflicts.md)
* To assign priority scores to journeys and campaigns: [Assign priority scores](/help/using/conflict-prioritization/priority-scores.md)
* To build and apply rule sets: [Work with rule sets](/help/using/conflict-prioritization/rule-sets.md)
* To set up journey-level capping rules and arbitration: [Journey capping & arbitration](/help/using/conflict-prioritization/journey-capping.md)
* To set frequency capping by channel and communication type: [Frequency capping by channel](/help/using/conflict-prioritization/channel-capping.md)
* To define time-based exclusions for message delivery: [Set quiet hours](/help/using/conflict-prioritization/quiet-hours.md)
* To build formulas to rank journeys when caps apply: [Rank journeys using formulas](/help/using/conflict-prioritization/journey-ranking-formulas.md)
* To build AI models to rank journeys when caps apply: [AI models](/help/using/conflict-prioritization/journey-ai-models.md)
* For practical patterns, including frequency capping and journey suppression logic: [Journey Optimizer use cases](/help/using/building-journeys/jo-use-cases.md)

**Personas:**

* **marketer:** Can use the conflict detection tool to identify potential overlaps in journeys and campaigns. Can assign a priority score to each journey or campaign to ensure that the most important message is delivered first. Can group together multiple rules in rule sets and apply them to the journeys and campaigns of their choice. Can define quiet hours so no messages are sent during specific periods. The page states that, in campaigns, priority score is available for the web, in-app, and code-based inbound channels only. Where: "Conflict management & prioritization tools".

**Onboarding:**

* **Level:** Beginner
* **First minimal step:** Use conflict detection to spot overlaps in journeys and campaigns.
* **Next:** To see if journeys or campaigns overlap in timeline, audience, or channel: [Identify potential conflicts](/help/using/conflict-prioritization/conflicts.md); After spotting overlaps, to decide which message wins when a profile qualifies for several: [Assign priority scores](/help/using/conflict-prioritization/priority-scores.md)

+++

<!-- ai-section-version: 1 | source-hash: b13b99c8 -->
