---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** Lists the operators, helpers, and functions that are supported in the personalization editor when you personalize offer content in Decision management.

**Intents:**

* Check whether an operator, helper, or function is supported when personalizing offer content in the personalization editor.
* Find the internal name of a function from its display name, or the display name from its internal name.
* Find which section lists an operator, helper, or function: Operators; Helpers; String functions; Array, list and set functions; Map functions; Object functions; Math functions; Date time functions; or URL functions.
* Check whether this function list applies to the capability you use (Decision Management or Decisioning) and to the item you are editing (offer content, decision rules, or ranking formulas).

**Glossary:**

* **Personalization editor** *(product-specific)*: the editor you use in Decision management when you add representations and personalize offer content.
* **Offer content** *(product-specific)*: the images, text, and links in your offers; the page also writes it as "offer content (representations)".
* **Display name** and **Internal name**: the two columns of the function tables; for example, the display name Lower case goes with the internal name `lowerCase`.

**Guardrails:**

* The Offer Decisioning backend supports only a subset of the functions available in the personalization editor when personalizing offer content; only the subset documented on this page is supported for personalizing content in Offer Decisioning.
* If you use a function that is not in the list when personalizing offer content, the expression may fail at runtime or produce unexpected results.

**Applicability:**

* Applies: the legacy Decision Management capability.
* Applies: only to personalizing offer content (representations).
* Does not apply: decision rules and ranking formulas, which use different editors and are not limited to this subset.

**Terminology:**

* Canonical name: Decision management — variants: "Decision Management".
* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer (the name used on this page).
* Do not confuse: "Decision Management" ≠ "Decisioning" (the page names Decisioning as the new capability).

**FAQ:**

* **Q: Which functions of the personalization editor are supported when personalizing offer content?** A: Only a subset of the functions available in the personalization editor: the operators, helpers, and functions listed on this page.
* **Q: What happens if I use a function that is not in the list when personalizing offer content?** A: The expression may fail at runtime or produce unexpected results.
* **Q: Does the function list apply to decision rules and ranking formulas?** A: No. The function list applies only to personalizing offer content (representations); decision rules and ranking formulas use different editors and are not limited to this subset.
* **Q: Can I use any function from the full set available in Journey Optimizer personalization to personalize offer content?** A: No. Only the subset documented on this page is supported for personalizing content in Offer Decisioning; the page points to the Helper functions list for the full set.
* **Q: Does this page cover the new Decisioning capability?** A: This page covers the supported personalization editor functions for the legacy Decision Management capability. If you are using the new Decisioning capability, the page refers to Get started with Decisioning; if you are not sure which capability you are using, it links to Compare Decision management and Decisioning.

**Related pages:**

* If you are using the new Decisioning capability: [Get started with Decisioning](/help/using/experience-decisioning/gs-experience-decisioning.md)
* If you are not sure which capability you are using: [Compare Decision management and Decisioning](/help/using/experience-decisioning/gs-decision.md)
* When you add representations and personalize offer content: [add representations](/help/using/offers/offer-library/add-representations.md)
* For the full set of functions available in Journey Optimizer personalization: [Helper functions list](/help/using/personalization/functions/functions.md)

**Personas:**

* **marketer:** Can personalize offer content (images, text, links) in legacy Decision management with the personalization editor when adding representations, using supported operators, helpers, and functions. Supported items include the comparison operator `>=`, the helpers If, Unless, and Each, the string function `lowerCase`, and the date time function `formatDate`. The page states that an expression may fail at runtime or produce unexpected results if it uses a function that is not listed. Where: "Supported functions list".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Expand each section to see the supported operators, helpers, and functions.
* **Previous:** If you are not sure which capability you are using: [Compare Decision management and Decisioning](/help/using/experience-decisioning/gs-decision.md); When you add representations and personalize offer content: [add representations](/help/using/offers/offer-library/add-representations.md)
* **Next:** For the full set of functions available in Journey Optimizer personalization: [Helper functions list](/help/using/personalization/functions/functions.md); If you are using the new Decisioning capability: [Get started with Decisioning](/help/using/experience-decisioning/gs-experience-decisioning.md)

+++

<!-- ai-section-version: 1 | source-hash: 02f5c85f -->
