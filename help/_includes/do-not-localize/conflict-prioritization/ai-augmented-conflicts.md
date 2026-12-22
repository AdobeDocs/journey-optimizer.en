---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how Journey Optimizer detects potential conflicts between overlapping live or scheduled journeys and campaigns, how to view them, and how to resolve them.

**Intents:**

* Check whether a journey or campaign overlaps with other journeys or campaigns while authoring it
* Open the Potential conflicts window with the View Potential Conflicts button
* Monitor overlap across timeline, audience, channel, capping rule set, and channel configuration
* Filter the conflict list to refine the search for overlaps
* Apply resolution tactics such as adjusting dates, refining audiences, adding frequency caps, reducing active journeys, or setting priorities

**Glossary:**

* **Potential conflicts**: Window that opens from the button and shows all elements overlapping the current journey or campaign; you can open an overlapping journey or campaign by selecting its name *(product-specific)*
* **Conflict viewer**: The viewer in which live or scheduled journeys and campaigns that may overlap show up *(product-specific)*
* **View Potential Conflicts**: Button in the journey or campaign properties that opens the potential conflicts window *(product-specific)*
* **Unitary journey**: A journey type for which other journeys that start with the same event are displayed as potential conflicts *(product-specific)*
* **Capping Rule Set**: An overlap area that identifies which journey types are capped and whether there is overlap within those *(product-specific)*
* **Channel Configuration**: An overlap area that identifies other journeys or campaigns using the same channel configuration *(product-specific)*

**Guardrails:**

* Conflicts are shown only for live or scheduled campaigns and journeys.
* The View Potential Conflicts button becomes available as soon as you assign any of Start / end date, Audience, Channel, Channel configuration, and Rule set; select Save after assigning them, as the button is not selectable until changes are saved.
* Newly published journeys and campaigns may take up to 3-7 minutes to appear in the conflict viewer, due to caching.
* For a unitary journey, other journeys that start with the same event are displayed, as that event triggers all such journeys.
* For an Audience qualification or a Read Audience/Business Event journey, all other journeys of the same type with a valid audience are displayed.
* All campaigns potentially conflict with segment-triggered journeys (those starting with a Read audience activity), and live or scheduled campaigns may conflict with one another due to audience overlap.

**Terminology:**

* Canonical name: potential conflicts — variants: conflict viewer, View Potential Conflicts
* Synonyms: none

**FAQ:**

* **Q: Which journeys and campaigns appear in the conflict viewer?** — Only live or scheduled journeys and campaigns.
* **Q: Why is the View Potential Conflicts button unavailable?** — It becomes available as soon as you assign any of start/end date, audience, channel, channel configuration, and rule set; select Save after assigning them, as the button is not selectable until changes are saved.
* **Q: Why does a newly published item not show as a conflict yet?** — Newly published journeys and campaigns can take up to 3-7 minutes to appear, due to caching.
* **Q: How can I reduce identified conflicts?** — Adjust start/end dates, refine audience targeting, implement frequency caps, reduce the number of active journeys, or set priorities on inbound actions.
* **Q: Do campaigns conflict with journeys?** — Campaigns can conflict with segment-triggered journeys that start with a Read audience activity, and live or scheduled campaigns can conflict with one another due to audience overlap.

**Personas:**

* **marketer:** Can select View Potential Conflicts in the journey or campaign properties to open the Potential conflicts window. Can check overlap by timeline, audience, channel, capping rule set, and channel configuration, and filter the list using the filter icon in the inventory view. Can resolve conflicts by adjusting start/end dates, refining audience targeting, adding frequency caps, reducing active journeys, or setting priorities on inbound actions. Where: "View identified conflicts for a given journey or campaign".

**Onboarding:**

* **Level:** Beginner
* **First minimal step:** Select the View Potential Conflicts button in the journey or campaign properties.
* **Success check:** The Potential conflicts window opens and shows all elements overlapping the current journey or campaign.
* **Next:** Refine the search for potential overlaps by filtering the list of campaigns and journeys: [Search, filter, organize](/help/using/start/search-filter-categorize.md); To check audience and schedule overlaps between journeys with the Journey Analyze skill: [Coworker for journeys](/help/using/building-journeys/journeys-coworker-skills.md)

+++

<!-- ai-section-version: 1 | source-hash: e448ac81 -->
