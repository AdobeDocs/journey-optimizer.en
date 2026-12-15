---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page introduces the legacy Decision Management capability of Journey Optimizer, its two main components, its main concepts and how to grant access to it.

**Intents:**

* Understand the two main components of the Decision Management capability: the Centralized Offer Library and the Offer Decision Engine.
* Understand how offers are created in the Offer Library and integrated into decisions.
* Identify use cases that Decision Management capabilities and the integration with Adobe Experience Platform can cover.
* Grant access to the Decision Management functionality by creating a Product profile and assigning the corresponding permissions to users.
* Find out whether the page applies to the legacy Decision Management capability or to the new Decisioning capability.

**Glossary:**

* **Decision Management** *(product-specific)*: The capability that allows you to create and deliver end-user personalized offer experiences across channels and applications using business logic and decision rules. It provides a central library of marketing offers and a decision engine that applies rules and constraints to rich, real-time profiles created by Adobe Experience Platform.
* **Offer Library** *(product-specific)*: The central library used to manage personalized and fallback offers, decision rules and decisions. It provides a central offer catalog where you can associate eligibility rules and constraints with multiple pieces of content to create and publish offers, and it is the interface where you create and manage the different elements that compose your offers and define their rules and constraints.
* **Offer Decision Engine** *(product-specific)*: The component that leverages Adobe Experience Platform data and Real-time Customer profiles, along with the Offer Library, in order to select the right time, customers and channels to which offers will be delivered.
* **Offer**: A marketing message that may have rules associated with it that specify who is eligible to see the offer. An offer is made up of content, eligibility rules and constraints that define the conditions under which it is presented to your customers.
* **Decision**: A container for offers that leverages the Offer Decision Engine in order to pick the best offer to deliver depending on the target of the delivery. A decision contains the logic that informs the selection of an offer.
* **Capping**: A constraint used to define how many times an offer is presented. There are two types of caps: "Total caps" (how many times an offer can be proposed across the combined target audience) and "Profile Cap" (how many times an offer can be proposed to the same end user).
* **Collections**: Subsets of offers based on predefined conditions defined by a marketer, such as category of the offer.
* **Decision Rule**: A constraint added to a personalized offer and applied to a profile to determine eligibility.
* **Eligible Offer**: An offer that meets the constraints defined upstream that can be consistently offered to a profile.
* **Fallback Offers**: The default offer displayed when an end-user is not eligible for any of the personalized offers in the collection.
* **Personalized Offers**: A customizable marketing message based on eligibility rules and constraints.
* **Placements**: The location and/or context in which an offer appears for an end-user.
* **Priority**: Used to rank offers that meet all constraints, such as eligibility, calendar, and capping.
* **Representations**: Information used by a channel, such as location or language, to display an offer.

**Prerequisites and permissions:**

* Permissions to access and use decisioning capabilities are managed using the Adobe Admin Console.
* To grant access to the Decision Management functionality, you need to create a Product profile and assign the corresponding permissions to your users.

**Applicability:**

* Decision Management does not apply to the Web and code-based experience channels: it is not available with them. To personalize content in these channels with decision policies, use Decisioning.
* All the Decision Management features described in this section also apply to Adobe Experience Platform users leveraging the Offer Decisioning application.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Platform
* Canonical name: Decision Management — variants: decision management, Decision management
* Canonical name: Offer Library — variants: Centralized Offer Library
* Canonical name: Capping — variants: Frequency Capping
* Do not confuse: "Decision Management" (the legacy capability covered by this page) ≠ "Decisioning" (the new capability)

**FAQ:**

* **What are the two main components of the Decision Management capability?** The Centralized Offer Library and the Offer Decision Engine.
* **Can I use Decision Management in the Web or code-based experience channels?** No. Decision Management is not available with the Web and code-based experience channels. To personalize content in these channels with decision policies, use Decisioning.
* **How do I grant access to Decision Management?** Create a Product profile and assign the corresponding permissions to your users. Permissions are managed using the Adobe Admin Console.
* **What are the benefits of Decision Management?** Benefits include improved campaign performance by delivering personalized offers across multiple channels, improved workflows by creating a single delivery and varying the offers in different parts of the template instead of creating multiple deliveries or campaigns, and control over the number of times an offer is shown across campaigns and customers.
* **What are the two types of caps?** "Total caps" define how many times an offer can be proposed across the combined target audience, and "Profile Cap" defines how many times an offer can be proposed to the same end user.

**Examples:**

* Display on your website homepage offers that match the visiting customer's point of interest, based on data from Adobe Experience Platform.
* If customers walk near one of your stores, send them push notifications reminding them of available offers according to their attributes (loyalty level, gender, former purchases).
* Use Decision Management APIs to display in your call center agents' portal information about the customer's redeemed and next best offers.

**Related pages:**

* If you are using the new Decisioning capability: [Get started with Decisioning](/help/using/experience-decisioning/gs-experience-decisioning.md)
* If you are not sure which capability you are using: [Compare Decision management and Decisioning](/help/using/experience-decisioning/gs-decision.md)
* If you are ready to move to Decisioning: [Benefits of migrating to Decisioning](/help/using/experience-decisioning/migrate-to-decisioning.md)
* To personalize content in the Web and code-based experience channels with decision policies: [Learn how to use decision policies](/help/using/experience-decisioning/use-decision-policy.md)
* For the Offer Library: [Offer Library user interface](/help/using/offers/get-started/user-interface.md)
* To learn more about managing Journey Optimizer users and permissions: [Manage users and roles](/help/using/administration/permissions.md)
* For the permissions specific to Decision Management: [Permission levels](/help/using/administration/high-low-permissions.md)

**Personas:**

* **marketer:** Can create and manage the different elements that compose offers in the Offer Library, and define their rules and constraints. Can associate eligibility rules and constraints with multiple pieces of content to create and publish offers. Can integrate offers into decisions once the Offer Library has been enriched with offers. The page states that Decision management is not available with the Web and code-based experience channels. Where: "About offers and decisions".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Create and publish offers in the Offer Library by associating eligibility rules and constraints with multiple pieces of content.

+++

<!-- ai-section-version: 1 | source-hash: 9df08dab -->
