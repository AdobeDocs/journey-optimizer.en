---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to add, filter, and manage tags on journeys in Adobe Journey Optimizer, and why tag categories are a better alternative to complex naming conventions for organising large journey lists.

**Intents:**
* Add tags to a journey from the journey properties Tags field
* Filter the journey list by one or more tags to locate specific journeys quickly
* Edit tags on existing journeys of any status (live, draft, etc.) via More actions
* Create and organise tag categories as an administrator to enforce consistent metadata
* Replace a complex journey naming convention with a structured tag-based approach

**Glossary:**
* **Tags**: Labels attached to journeys to classify and filter them; case-insensitive and preserved when a journey is duplicated or versioned *(product-specific)*
* **Tag categories**: Groupings of related tag values created by administrators under Administration > Tags, enabling structured metadata classification *(product-specific)*
* **Uncategorized category**: The built-in default category to which tags created directly in journeys are automatically assigned *(product-specific)*

**Guardrails:**
* Tags are case-insensitive
* Tags defined in journeys are automatically added to the built-in "Uncategorized" category unless an administrator assigns them to a named category
* Only administrators can delete tags and manage tag categories via the Administration > Tags menu
* Tags are preserved when a journey is duplicated or a new version is created

**Terminology:**
* Canonical name: Tags — Acronym: none — variants: journey tags, administrative tags
* Canonical name: Tag categories — Acronym: none — variants: tag groups
* Do not confuse: "Tags" (journey classification labels) ≠ "naming conventions" (metadata encoded directly in journey names)

**FAQ:**
* **Q: How do I add a tag to a journey?** — In the journey properties, type the tag name in the Tags field and select it from the list, or click Create to add a new tag.
* **Q: Can I add tags to a live journey?** — Yes. Click the More actions icon next to the journey in the list and select Edit tags to add or remove tags on any journey regardless of status.
* **Q: Are tags case-sensitive?** — No. Tags are case-insensitive.
* **Q: What happens to tags when I duplicate a journey or create a new version?** — Tags are preserved on the duplicate or new version.
* **Q: Who can delete tags or create tag categories?** — Only administrators can delete tags and manage tag categories via the Administration > Tags menu.
* **Q: Why use tag categories instead of naming conventions?** — Tag categories enforce consistency through a controlled list, allow instant multi-dimensional filtering, keep journey names short and milestone-focused, and scale easily by adding new categories without rewriting naming rules.

**Personas:**

* **marketer:** Can add tags in the Tags field of the journey properties, selecting an existing tag or, if it is not available, selecting Create. Can display only journeys with certain tags using the filter of the Journey list, which also shows tags in a dedicated column. Can add or remove tags from any type of journey, such as live or draft, with the More actions icon and Edit tags. Can select the appropriate tag from each category in the journey properties each time a new journey is created. The page states that tags are case-insensitive and are preserved when a journey is duplicated or a new version is created. Where: "Add tags to a journey".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** In the journey properties, start typing the name of the desired tag in the Tags field and select it from the list.
* **Success check:** The list of tags defined is displayed below the Tags field.
* **Next:** To track business information for reporting, such as cost center or product line, instead of tags (available in Limited Availability): [custom metadata](/help/using/administration/custom-metadata.md)

+++
