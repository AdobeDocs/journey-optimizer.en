---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to use the `dryRun` flag when testing code-based experiences with decisioning, and how to apply deduplication of decision items to decisioning requests in a code-based experience client implementation.

**Intents:**

* Suppress feedback events for both reporting and capping counters when testing a code-based experience with decisioning, by adding the `dryRun` flag into the XDM event `data` block after publishing the campaign.
* Get unique decision items in the response of a decisioning request comprised of multiple decision policies or placements, by setting `allowDuplicateDecisionItems` to `false`.
* Understand which decision item is returned for each proposition when the same decision policy has header and footer placements in a single request.
* Find tutorials on fetching, displaying and tracking code-based experiences with the Adobe Journey Optimizer extension for Adobe Experience Platform Mobile SDKs, and on configuring the Web SDK with decisioning.

**Glossary:**

* `dryRun` flag *(product-specific)*: A flag added into the XDM event `data` block (under `__adobe` > `ajo`) of the client implementation to suppress feedback events for both reporting and capping counters when testing a code-based experience with decisioning.
* `allowDuplicateDecisionItems` (deduplication flag) *(product-specific)*: A flag accepted by decisioning requests (through Konductor) that handles uniqueness of decision items in a single request comprised of multiple decision policies or placements. It is set to `true` by default. When set to `false`, all items in the response are unique, regardless of which message, decision policy or placement the item is for. When set to `true`, items in the response can be duplicates if multiple messages, decision policies or placements qualify for the same decision item for that request.

**Guardrails:**

* The `dryRun` flag is intended for testing purposes only. Make sure to remove it before going live: leaving it active in production silently suppresses all feedback data and prevents frequency capping counters from being incremented.
* For a single decision policy and placement in a request, all items in the response are unique (by default). Two decision items cannot be the same in a single request.

**Applicability:**

* Applies: the Journey Optimizer Decisioning capability, which is the only decisioning capability the code-based experience channel supports.
* Does not apply: the legacy Decision management capability, which is not available with code-based experiences.

**Terminology:**

* Canonical name: Experience Data Model — Acronym: XDM
* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer

**FAQ:**

* **What does the `dryRun` flag do?** When testing a code-based experience with decisioning, it suppresses feedback events for both reporting and capping counters.
* **What happens if the `dryRun` flag stays active in production?** It silently suppresses all feedback data and prevents frequency capping counters from being incremented.
* **What is the default value of the deduplication flag?** By default, `allowDuplicateDecisionItems` is set to `true`.
* **How do I get unique elements in the response of a Konductor request?** Pass the deduplication flag `allowDuplicateDecisionItems` and set it to `false`.
* **When the same decision policy has header and footer placements in a single request, `itemId-X` is the single decision item that qualifies for both, and `allowDuplicateDecisionItems` is `false`, what is passed for the second proposition?** `itemId-X` is returned for the first proposition, and the fallback decision item (also unique) or an empty decision item is passed for the second proposition.
* **Can the legacy Decision management capability be used with code-based experiences?** No. The legacy Decision management capability is not available with code-based experiences.

**Examples:**

* `dryRun` flag in the XDM event `data` block: `{"data": {"__adobe": {"ajo": {"dryRun": true}}}}`
* Deduplication flag in a Konductor request: `{"data": {"__adobe": {"ajo": {"allowDuplicateDecisionItems": false}}}}`
* Deduplication response with the same decision policy with header and footer placement in a single request: decisioning returns two propositions. If `itemId-X` is the single decision item that qualifies for both decision policy and placement combination: with `allowDuplicateDecisionItems` set to `true` (default), `itemId-X` is returned for both propositions in a single response. With `allowDuplicateDecisionItems` set to `false`, `itemId-X` is returned for the first proposition, and the fallback decision item (also unique) or an empty decision item is passed for the second proposition.

**Related pages:**

* For the Journey Optimizer decisioning capability that code-based experiences support: [Decisioning](/help/using/experience-decisioning/gs-experience-decisioning.md)
* For the code-based experience that you test with decisioning: [code-based experience](/help/using/code-based/create-code-based.md)
* For the decision policies used in code-based experiences: [decision policies](/help/using/experience-decisioning/create-decision.md)

**Personas:**

* **developer:** Can add the `dryRun` flag into the XDM event `data` block after publishing the campaign, to suppress feedback events for both reporting and capping counters. Can pass the deduplication flag `allowDuplicateDecisionItems` set to `false` in a Konductor request to get unique elements in the response. Can rely on `allowDuplicateDecisionItems` being set to `true` by default. The page states that the `dryRun` flag is intended for testing purposes only, so make sure to remove it before going live. Where: "Examples".

**Onboarding:**

* **Level:** Experienced
* **First minimal step:** After publishing your campaign, add the `dryRun` flag into the XDM event `data` block in your client implementation.

+++

<!-- ai-section-version: 1 | source-hash: 2da6bcc3 -->
