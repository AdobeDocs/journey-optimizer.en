---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to create a decision item in Journey Optimizer, define its attributes, eligibility and capping rules, approve it, and manage it from the decision items list.

**Intents:**

* Create a decision item with a name, description, start and end dates, priority, tags and custom attributes.
* Add Journey Optimizer content fragments or AEM content fragments to a decision item.
* Restrict a decision item to specific profiles with audiences or decision rules.
* Set capping rules: capping event, capping scope, capping type, threshold and reset frequency.
* Approve a decision item, and edit, duplicate, archive or delete it.

**Glossary:**

* **Decision item** *(product-specific)*: a marketing offer that you create and organize into a centralized catalog and collections. It is made up of standard and custom attributes and incorporates profile constraints that define to whom it can be shown.
* **Priority** *(product-specific)*: compares a decision item to others when a profile qualifies for multiple items. A higher priority grants the item precedence over others.
* **Tags**: field that assigns Adobe Experience Platform Unified Tags to decision items, to classify them and improve search.
* **Custom attributes** *(product-specific)*: specific attributes tailored to your needs that you can assign to a decision item, defined in the decision items' catalog schema.
* **Decisioning Content** *(product-specific)*: custom attribute type in the catalog schema. The personalization editor icon next to the field opens the expression editor, where you define a value evaluated at delivery time using profile, context, journey, and audience data, so that a single decision item serves tailored content to different profiles without duplication.
* **Fragment reference key** *(product-specific)*: field you fill in to map an AEM content fragment to the decision item's attributes; the fragment itself is selected in the Value field.
* **Eligibility** *(product-specific)*: by default, all profiles are eligible to receive the decision item. The Visitors who fall into one or multiple audiences option and the By rule option restrict the item to specific profiles only.
* **Estimated qualified profiles**: information shown when you select audiences or decision rules; Refresh updates the data.
* **Capping** *(product-specific)*: a constraint that defines the maximum number of times an offer item can be presented.
* **Capping event** *(product-specific)*: the event taken into account to increase the counter: Decision event (default value, maximum number of times an offer can be presented), Impression (maximum number of times the offer can be displayed to a user), Clicks (maximum number of times the decision item can be clicked by a user), or Custom event (cap based on business or behavioral experience events that you track in Adobe Experience Platform, such as redemptions, purchases, or cart checkouts).
* **Capping scope** *(product-specific)*: how the capping rule applies across placements: Offer level (default, the cap applies per offer regardless of the placement; the same offer shown in multiple placements counts once per decision event), Each placement (each placement maintains its own capping counter, and new placements are tracked automatically the first time they are seen), or Specific placement (the cap applies only in selected placements; other placements pass through uncapped).
* **Capping type** *(product-specific)*: In total (how many times the item can be proposed across the combined target audience, meaning across all users) or Per profile (how many times the offer can be proposed to the same user).
* **Static threshold** *(product-specific)*: the number entered in the Capping count limit field.
* **Expression threshold** *(product-specific)*: an expression, enabled with the Expression option, that calculates the capping threshold dynamically using decision attributes and/or external attributes from an Adobe Experience Platform dataset.
* **Reset capping frequency** *(product-specific)*: drop-down list that sets the time period for the counting (daily, weekly or monthly) and the number of days/weeks/months after which the capping counter is reset.
* **Statuses**: Draft, Approved, Archived.

**Guardrails:**

* The item is only considered by the decisioning engine within its start and end dates.
* The priority is an integer data type. All attributes that are integer data types should contain integer values (no decimals).
* You can create up to 10 capping rules for a single decision item.
* The Capping count limit must be an integer greater than 0.
* Capping rule expressions are currently available as a Limited Availability to all users and are supported only for the In total capping type.
* The frequency capping counter reset happens at 12am UTC, on the day that you defined or on the first day of the week/month when applicable. The week start day is Sunday.
* Any reset duration you choose cannot exceed 2 years (hard limit) (the corresponding number of months, weeks or days).
* After publishing your decision item, you will not be able to change the time period (monthly, weekly or daily) selected for the frequency. You can still edit the frequency capping if the item has the Draft status and was never published before with frequency capping enabled.
* There may be a buffer time of up to 15 minutes before events are counted toward frequency capping constraints, either when the decision item is approved or when the capping is created, whichever occurs last.
* Capping is enforced only when the decision item is approved. A decision item in Draft status is not capped.
* Once deleted, the decision item and its content are not accessible anymore. This action cannot be undone.
* An Archived decision item is still available from the list, but you cannot set its status back to Draft or Approved. You can only duplicate or delete it.

**Prerequisites and permissions:**

* Make sure you have created a decision rule before creating a decision item if you want to set conditions to determine to whom the decision item can be shown.
* If you use the Adobe Experience Platform Web SDK to render offers on your web pages, impression and click events are not collected automatically: your implementation must send `decisioning.propositionDisplay` and `decisioning.propositionInteract` events, with the tracking token in interaction events and, when only some of the items are displayed, in display events.

**Applicability:**

* Journey Optimizer content fragments: can be leveraged in decision policies across all channels where Decisioning is available (code-based experience, Email, Push, Mobile message, and journeys).
* AEM content fragments: available for channels with Decisioning support, to customers integrating Adobe Experience Manager as a Cloud Service or Managed Services with Adobe Journey Optimizer.
* Impression capping event: inbound channels only.
* Clicks and Impression capping: not supported for the Push channel.
* Custom event capping: applies only to experience events you ingest, not to delivery or send events. Capping by channel delivery events such as email send is not supported.
* Specific placement capping: supported only for the Web and Email channels; not available for Code-based experience, Mobile message, Push, or Direct mail channels.
* Placement-level capping: does not apply to offers capped using rules based on Adobe Experience Platform data.

**Terminology:**

* Canonical name: decision item — variants: marketing offer, offer, offer item.
* Canonical name: Adobe Experience Manager — Acronym: AEM.
* Canonical name: Experience Cloud ID — Acronym: ECID.
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Platform.
* Canonical name: Experience Data Model — Acronym: XDM.
* Do not confuse: "Journey Optimizer content fragments" (reusable expression fragments created in Journey Optimizer) ≠ "AEM content fragments" (Adobe Experience Manager content fragments mapped to the decision item's attributes).
* Do not confuse: "audiences" (the output is a list of profiles; Offer Management does not recompute the audience, which may not be up-to-date when presenting the offer) ≠ "decision rules" (executed every single time a decision is made).
* Do not confuse: "Approve" (sets the status to Approved) ≠ "Undo approve" (sets the status back to Draft) ≠ "Archive" (sets the status to Archived).

**FAQ:**

* **Who can receive a decision item by default?** All profiles are eligible to receive the decision item, unless you use audiences or rules to restrict it to specific profiles only.
* **Can a Journey Optimizer content fragment be skipped if it is unavailable?** Yes. When using these fragments in your decision policies, you can make a fragment optional so that it is skipped if temporarily unavailable on Edge.
* **Is a decision item in Draft status capped?** No. Capping is enforced only when the decision item is approved.
* **Can I change the reset frequency period after publishing?** No. After publishing your decision item, you will not be able to change the time period (monthly, weekly or daily) selected for the frequency.
* **How many capping rules can a decision item have?** Up to 10 rules for a single decision item.
* **What does Duplicate do?** It creates a decision item with identical attributes and constraints. By default, the new item has the Draft status.

**Troubleshooting:**

* **The counter is not incremented when a user browses to the next page quickly:** The capping counter value can take up to 3 seconds to update. If a user browses to the next page of your website in less than 3 seconds, the counter value is not incremented for that user.
* **Profiles receive the offer more often than the daily cap allows:** daily capping works only when the journey or campaign uses the highest priority identity namespace defined in the sandbox. With another namespace, profiles can receive the offer more often than the daily cap allows.
* **The capping counter is not correctly incremented (capping events other than decision event):** the decision management feedback may not be automatically collected. Ensure that the schema used to collect experience events includes the correct field group for that event.
* **The capping rule is not enforced:** capping counters are keyed by the primary identity (namespace and value) that the Edge receives. If the primary identity of the experience events differs from the one of the decision requests, separate counters are created. Use the same primary identity for both, for example ECID for both.
* **A custom event is not counted and the decision item is not suppressed:** the event path of the custom event capping rule does not match the experience event as it is collected.
* **An approved decision item cannot be deleted:** approved offer items cannot be deleted if they are used in a collection or a decision. Change their status to Draft with Undo approve, then delete them.

**Examples:**

* Decisioning Content attribute: add attribute references using handlebar syntax, for example `{{profile.person.name.firstName}}`.
* Journey Optimizer content fragments: display different contents depending on context, for example across several mobile device models.
* Profile estimates with context data: profile estimates are unavailable for an eligibility rule that requires the current weather to be ≥80 degrees, because the rule uses data not in the profile.
* Push capping: use Custom event capping with the event type Push Tracking Application Opened or Push Tracking Custom Action.
* Each placement: an offer that appears in a Hero Banner and a Sidebar tracks impressions independently in each placement; capping the offer in one placement does not affect the other.
* Specific placement: with the Hero Banner placement selected and a cap of 3 impressions per day, the offer stops appearing in the Hero Banner after 3 impressions but remains eligible in all other placements.
* In total: an electronics retailer returns a 'TV doorbuster deal' offer only 200 times across all profiles.
* Per profile: a bank does not show a 'Platinum credit card' offer more than 5 times per profile.
* Static threshold: with a custom capping event counting checkouts and 10 in the Capping count limit field, no more offers are sent after 10 checkouts.
* Expression threshold: a marketer multiplies the available inventory by two, so the offer can be shown to twice as many customers as units available.
* Reset capping frequency: to reset the capping count every 2 weeks, select Weekly and type 2 in the other field.

**Best practices:**

* For push notifications, tracking events from the mobile channel include the Experience Cloud ID (ECID). It is recommended to use ECID in the Campaign or Journey configuration to maintain identity consistency and ensure capping works as expected.

**Related pages:**

* To create decision rules before restricting eligibility: [Learn how to create decision rules](/help/using/experience-decisioning/rules.md)
* To assign tags to decision items: [Learn how to work with tags](/help/using/start/search-filter-categorize.md)
* To define custom attributes in the catalog schema: [Learn how to work with catalogs](/help/using/experience-decisioning/catalogs.md)
* To write personalization expressions in Decisioning Content attributes: [Learn more on adding personalization](/help/using/personalization/personalization-build-expressions.md)
* For AEM content fragment prerequisites and guardrails: [Use AEM Content Fragments with Experience Decisioning](/help/using/integrations/aem-fragments.md)
* To restrict eligibility with audiences: [Learn more about audiences](/help/using/audience/about-audiences.md)
* To reference dataset attributes in capping thresholds: [Learn how to use Adobe Experience Platform data for Decisioning](/help/using/experience-decisioning/aep-data-exd.md)
* To track capping events: [Decision management data collection](/help/using/experience-decisioning/data-collection/data-collection.md)
* To configure the schema and the Web SDK events for capping: [Configure data collection](/help/using/experience-decisioning/data-collection/schema-requirement.md)
* To understand placements for the capping scope: [Learn more about placements](/help/using/experience-decisioning/placements.md)
* To create, update, approve, archive, and delete decision items with the Decisioning Offer Item Workflow skill: [Coworker for Decisioning](/help/using/experience-decisioning/experience-decisioning-coworker-skills.md)
* To create frequency capping expressions with the Decisioning Rule Workflow skill: [Coworker for Decisioning](/help/using/experience-decisioning/experience-decisioning-coworker-skills.md)

**Personas:**

* **marketer:** Can create a decision item with a name, description, start and end dates, priority and tags, then restrict it with audiences or decision rules. Can also define capping rules with a capping event, capping scope, capping type, threshold and reset capping frequency, then approve the item. The page states that you can create up to 10 rules for a single decision item. Where: "Set capping rules".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Navigate to Decisioning > Catalogs, then select Create item.
* **Success check:** The decision item appears in the list with the Draft status.
* **Previous:** Make sure you have created a decision rule if you want to set conditions to determine to whom the decision item can be shown: [Learn how to create decision rules](/help/using/experience-decisioning/rules.md)

+++

<!-- ai-section-version: 1 | source-hash: 76274fd0 -->
