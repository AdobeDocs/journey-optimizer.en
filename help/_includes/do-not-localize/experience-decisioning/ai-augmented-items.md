---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** Explains how to create and manage decision items, the marketing offers of Journey Optimizer, by defining their attributes, eligibility, and capping rules so that the right offers are presented to the right profiles.

**Intents:**

* Create a decision item and define its standard and custom attributes.
* Personalize the value of a custom attribute defined with the Decisioning Content type, and add Journey Optimizer content fragments or AEM content fragments to a decision item.
* Restrict which profiles are eligible to receive a decision item with audiences or decision rules.
* Set capping rules that limit the number of times a decision item can be presented.
* Approve a decision item when it is ready to be presented to profiles.
* Edit, duplicate, delete, archive, or undo the approval of an existing decision item.

**Glossary:**

* **Decision item** *(product-specific)*: A marketing offer, known as a decision item, made up of standard and custom attributes and incorporating profile constraints that define to whom it can be shown.
* **Catalog** *(product-specific)*: Decision items can be created and organized into a centralized catalog and collections.
* **Custom attributes** *(product-specific)*: Specific attributes tailored to your needs that you can assign to a decision item. Specifying them is optional, and they are defined in the decision items' catalog schema.
* **Decisioning Content** *(product-specific)*: A type that a custom attribute can be defined with in the catalog schema. For such an attribute, the personalization editor icon next to the field opens the expression editor, where you can write code and add attribute references using handlebar syntax. The value is evaluated at delivery time using profile, context, journey, and audience data, so a single decision item can serve tailored content to different profiles without duplication.
* **Priority**: Compares a decision item to others when a profile qualifies for multiple items; a higher priority grants the item precedence over others.
* **Tags** *(product-specific)*: The Tags field assigns Adobe Experience Platform Unified Tags to decision items, to classify them and improve search.
* **Journey Optimizer content fragments** *(product-specific)*: One of the two types of fragments supported on a decision item. Reusable expression fragments created in Journey Optimizer to display different contents depending on context. In decision policies, a fragment can be made optional so that it is skipped if temporarily unavailable on Edge.
* **AEM content fragments** *(product-specific)*: One of the two types of fragments supported on a decision item. Adobe Experience Manager content fragments mapped directly to the decision item's attributes with the Fragment reference key field and the Value field. Once mapped, the content fragment fields can be selected in the decision policy, and Journey Optimizer can optimize which fragment is served to each profile.
* **Eligibility**: By default, all profiles are eligible to receive the decision item; you can use audiences or rules to restrict the item to specific profiles only, both solutions corresponding to different usages. Audiences are selected with the option Visitors who fall into one or multiple audiences and combined with the And / Or logical operators; a decision rule is associated with the option By rule.
* **Audience**: A group of Adobe Experience Platform profiles that match a certain logic based on profile attributes and experience events.
* **Decision rule** *(product-specific)*: Based on data available in Adobe Experience Platform; determines to whom an offer can be shown. Once selected in an offer or a decision for a given placement, the rule is executed every single time a decision is made, which ensures that each profile gets the latest and the best offer.
* **Profile estimates (estimated qualified profiles)**: Information shown when you select audiences or decision rules. Refresh updates the data.
* **Capping** *(product-specific)*: A constraint that defines the maximum number of times an offer item can be presented. Limiting the number of times users get specific offers allows you to avoid over-soliciting your customers and thus to optimize each touchpoint with the best offer. Capping rules are set by defining the capping event, the capping scope, the capping type, the capping threshold, and the reset capping frequency.
* **Capping event** *(product-specific)*: The event taken into account to increase the capping counter. The options are:
    * Decision event (default value): maximum number of times an offer can be presented.
    * Impression: maximum number of times the offer can be displayed to a user.
    * Clicks: maximum number of times the decision item can be clicked by a user.
    * Custom event: a cap based on business or behavioral experience events that you track in Adobe Experience Platform, for example redemptions, purchases, or cart checkouts, using Adobe Experience Platform XDM experience events; in the dropdown, you map the specific experience event that should drive the cap so the capping counter increments each time that event is received.
* **Capping scope** *(product-specific)*: Defines how the capping rule applies across placements. The options are:
    * Offer level (default): the cap applies per offer, regardless of the placement where it is displayed; the same offer shown in multiple placements counts once per decision event.
    * Each placement: the cap applies to every placement this offer appears in; each placement maintains its own capping counter, and new placements are tracked automatically the first time they are seen.
    * Specific placement: the cap applies only when the offer is displayed in selected placements, which you pick with Select placement; other placements pass through uncapped.
* **Capping type** *(product-specific)*: The options are:
    * In total: defines how many times the item can be proposed across the combined target audience, meaning across all users.
    * Per profile: defines how many times the offer can be proposed to the same user.
* **Capping threshold** *(product-specific)*: Defined either with a static value or with an expression. Attributes stored in Adobe Experience Platform datasets can be referenced to define thresholds, by selecting the dataset in the Dataset section.
    * Static threshold: in the Capping count limit field, you specify the number of times the offer can be presented to all users or per profile, depending on the selected capping type.
    * Expression threshold: rather than a static value, you define your own expression to calculate the threshold dynamically using decision attributes and/or external attributes from an Adobe Experience Platform dataset; you enable the Expression option, then edit the expression.
* **Reset capping frequency** *(product-specific)*: The drop-down list that sets the frequency at which the capping counter is reset; you define the time period for the counting (daily, weekly or monthly) and enter the number of days, weeks or months.
* **Status** *(product-specific)*: The status of a decision item is Draft, Approved, or Archived. After you review and save a decision item, it appears in the list with the Draft status.
* **Actions on a decision item**: Available by selecting a decision item or clicking the ellipsis button:
    * Approve: sets the decision item's status to Approved.
    * Undo approve: sets the decision item's status back to Draft.
    * Duplicate: creates a decision item with identical attributes and constraints; by default, the new item has the Draft status.
    * Delete: removes the decision item from the list.
    * Archive: sets the decision item status to Archived; the decision item is still available from the list.

**Guardrails:**

* A decision item is only considered by the decisioning engine within its start and end dates.
* Priority is an integer data type; all attributes that are integer data types should contain integer values (no decimals).
* Offer Management does not recompute the audience, which may not be up-to-date when presenting the offer.
* Up to 10 cappings (capping rules) can be created for a given decision item.
* The Capping count limit must be an integer greater than 0.
* Capping by channel delivery events such as email send is not supported: Custom event applies only to experience events you ingest, not to delivery or send events.
* When offers are rendered on web pages with the Adobe Experience Platform Web SDK, impression and click events are not collected automatically; the implementation must send `decisioning.propositionDisplay` and `decisioning.propositionInteract` events and include the tracking token in each event payload.
* Capping counters are keyed by the primary identity (namespace and value) that the Edge receives; the experience events and the decision requests must use the same primary identity, for example ECID for both, otherwise separate counters are created and the capping rule is not enforced.
* For a custom event capping rule, the event path must match the experience event as it is collected. If it does not match, the event is not counted, so the capping counter is not incremented and the decision item is not suppressed.
* Any duration chosen for Reset capping frequency cannot exceed 2 years (hard limit), meaning the corresponding number of months, weeks or days.
* The frequency capping counter reset happens at 12am UTC, on the day that you defined or on the first day of the week/month when applicable; the week start day is Sunday.
* After publishing a decision item, you will not be able to change the time period (monthly, weekly or daily) you selected for the frequency. You can still edit the frequency capping if the item has the Draft status and was never published before with frequency capping enabled.
* The capping counter value can take up to 3 seconds to update. For example, with a web banner showcasing an offer, if a given user browses to the next page of the website in less than 3 seconds, the counter value will not be incremented for that user.
* There may be a buffer time of up to 15 minutes before events are counted toward frequency capping constraints, either when the decision item is approved, or when the capping is created, whichever occurs last.
* Capping is enforced only when the decision item is approved; a decision item in Draft status is not capped.
* Daily capping works only when the journey or campaign uses the highest priority identity namespace defined in the sandbox; with another namespace, profiles can receive the offer more often than the daily cap allows.
* Once a decision item is deleted, it and its content are not accessible anymore, and this action cannot be undone. Approved offer items cannot be deleted if they are used in a collection or a decision; to delete them, change their status to "Draft" (Undo approve).
* An Archived decision item cannot have its status set back to Draft or Approved; you can only duplicate or delete it.

**Prerequisites and permissions:**

* Before creating a decision item, make sure you have created a decision rule if you want to set conditions to determine to whom the decision item can be shown.

**Applicability:**

* Journey Optimizer content fragments in decision policies: applies across all channels where Decisioning is available (code-based experience, Email, Push, Mobile message, and journeys).
* AEM content fragments in Decisioning: applies to channels with Decisioning support, for customers integrating Adobe Experience Manager as a Cloud Service or Managed Services with Adobe Journey Optimizer.
* Impression capping event: applies to inbound channels only.
* Standard Clicks and Impression capping: does not apply to the Push channel (not supported); for offers delivered via Push, Custom event capping applies, with the event type set to Push Tracking Application Opened or Push Tracking Custom Action.
* Specific placement capping scope: applies only to the Web and Email channels (only supported for these channels); does not apply to Code-based experience, Mobile message, Push, or Direct mail channels (not available).
* Placement-level capping: does not apply to offers capped using rules based on Adobe Experience Platform data.
* Capping rule expressions: apply only to the In total capping type (supported only for In total); currently available as a Limited Availability to all users.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Adobe Experience Platform — Acronym: AEP
* Canonical name: Adobe Experience Manager — Acronym: AEM
* Canonical name: Experience Cloud ID — Acronym: ECID
* Canonical name: Experience Data Model — Acronym: XDM
* Canonical name: Mobile message (channel) — variants: SMS
* Synonyms: "decision item" = "offer" = "offer item"; "capping rule" = "capping" (as a countable item, as in "up to 10 cappings")
* Do not confuse: "audience" ≠ "decision rule" (the output of an audience is a list of profiles, whereas a decision rule is a function executed on demand against a single profile during the decisioning process)

**FAQ:**

* **Where do I create a decision item?** Navigate to Decisioning > Catalogs, then click Create item and follow the steps for the attributes, eligibility, and capping rules.
* **Which profiles are eligible to receive a decision item, and how do audiences differ from decision rules?** By default, all profiles are eligible to receive the decision item; you can use audiences or rules to restrict the item to specific profiles only. The output of an audience is a list of profiles, whereas a decision rule is a function executed on demand against a single profile during the decisioning process.
* **How many cappings can I create for a decision item?** Up to 10.
* **Can I use Clicks or Impression capping for the Push channel?** No. Standard Clicks and Impression capping are not supported for the Push channel; to cap offers delivered via Push, use Custom event capping and set the event type to Push Tracking Application Opened or Push Tracking Custom Action.
* **Do I need to send impression and click events myself when I render offers on a web page?** Yes, if you use the Adobe Experience Platform Web SDK to render offers on your web pages. Impression and click events are not collected automatically: send `decisioning.propositionDisplay` and `decisioning.propositionInteract` events and include the tracking token in each event payload.
* **Why can I not delete an approved decision item that is used in a collection or a decision?** Approved offer items cannot be deleted if they are used in a collection or a decision; to delete them, change their status to "Draft" by clicking the ellipsis button and selecting Undo approve.
* **Can I change the time period of the frequency capping after publishing a decision item?** No. After publishing your decision item, you will not be able to change the time period (monthly, weekly or daily) you selected for the frequency; you can still edit the frequency capping if the item has the Draft status and was never published before with frequency capping enabled.
* **Does daily capping work with any identity namespace?** No. Daily capping works only when the journey or campaign uses the highest priority identity namespace defined in the sandbox; with another namespace, profiles can receive the offer more often than the daily cap allows.

**Troubleshooting:**

* `Profile estimates are unavailable`: occurs when rule parameters include data not in the profile such as context data, for example an eligibility rule that requires the current weather to be ≥80 degrees.
* `capping counter not being correctly incremented`: for all capping events except decision event, the decision management feedback may not be automatically collected, which could result in the capping counter not being correctly incremented. To make sure each capping event is tracked and accounted for in the capping counter, ensure that the schema used to collect experience events includes the correct field group for that event. Detailed information on data collection is available in the Journey Optimizer Decision management documentation.
* `capping rule not enforced although events are received`: the experience events and the decision requests use different primary identities, so separate capping counters are created. Use the same primary identity for both, for example ECID.
* `capping counter not incremented although events are received`: the event path of the custom event capping rule does not match the experience event as it is collected, so the event is not counted. Another cause is a decision item that is still in Draft status, because capping is enforced only for approved decision items.

**Examples:**

* Capping type In total: an electronics retailer with a "TV doorbuster deal" wants the offer to be only returned 200 times across all profiles.
* Capping type Per profile: a bank with a "Platinum credit card" offer does not want this offer to be shown more than 5 times per profile, because the bank believes that if the user has seen the offer 5 times and not acted on it, they have a higher chance to act on the next best offer.
* Static capping threshold: with a custom capping event such as the number of checkouts, entering 10 in the Capping count limit field means no more offers will be sent after 10 checkouts.
* Expression capping threshold: multiply the available inventory by two, allowing the offer to be shown to twice as many customers as units available; this approach anticipates that not all customers will convert, ensuring better reach without overselling.
* Reset capping frequency: to reset the capping count every 2 weeks, select Weekly and type 2 in the other field.
* Capping scope Each placement: an offer that appears in a Hero Banner and a Sidebar has impressions tracked independently in each placement; capping the offer in one placement does not affect the other.
* Capping scope Specific placement: selecting the Hero Banner placement with a cap of 3 impressions per day makes the offer stop appearing in the Hero Banner after 3 impressions, while it remains eligible in all other placements.
* Decisioning Content attribute: `{{profile.person.name.firstName}}` is an attribute reference using handlebar syntax in the expression editor.
* Journey Optimizer content fragments: used for example across several mobile device models.

**Best practices:**

* Push capping with Custom event: for push notifications, tracking events from the mobile channel include the Experience Cloud ID (ECID); it is recommended to use ECID in the Campaign or Journey configuration to maintain identity consistency and ensure capping works as expected.

**Related pages:**

* To create a decision rule before creating a decision item, or to learn more about decision rules when configuring eligibility: [Learn how to create decision rules](/help/using/experience-decisioning/rules.md)
* To assign Adobe Experience Platform Unified Tags to decision items: [Learn how to work with tags](/help/using/start/search-filter-categorize.md)
* To work with catalogs and the custom attributes defined in the decision items' catalog schema: [Learn how to work with catalogs](/help/using/experience-decisioning/catalogs.md)
* To add personalization to a custom attribute defined with the Decisioning Content type: [Learn more on adding personalization](/help/using/personalization/personalization-build-expressions.md)
* To use Journey Optimizer content fragments or AEM content fragments in decision policies, or to make a Journey Optimizer content fragment optional when it is temporarily unavailable on Edge: [Leverage fragments in decision policies](/help/using/experience-decisioning/fragments-decision-policies.md)
* To learn more about AEM Content Fragments in Decisioning for customers integrating Adobe Experience Manager as a Cloud Service or Managed Services with Adobe Journey Optimizer: [AEM Content Fragments](/help/using/integrations/aem-fragments-gs.md)
* For prerequisites and guardrails of AEM Content Fragments in Decisioning: [Use AEM Content Fragments with Experience Decisioning](/help/using/integrations/aem-fragments.md)
* To use audiences to restrict which profiles are eligible to receive a decision item: [Learn more about audiences](/help/using/audience/about-audiences.md)
* To reference attributes stored in Adobe Experience Platform datasets when defining capping thresholds: [Learn how to use Adobe Experience Platform data for Decisioning](/help/using/experience-decisioning/aep-data-exd.md)
* For detailed information on data collection when capping events other than decision event are used: [Decision management data collection](/help/using/experience-decisioning/data-collection/data-collection.md)
* Also for detailed information on data collection when capping events other than decision event are used: [Configure data collection](/help/using/experience-decisioning/data-collection/schema-requirement.md)
* To learn more about placements when defining the capping scope: [Learn more about placements](/help/using/experience-decisioning/placements.md)

**Personas:**

* **marketer:** Can create a decision item from Decisioning > Catalogs and set its name, description, start and end dates, Priority, Tags and optional custom attributes. Can personalize a custom attribute defined with the Decisioning Content type, using the personalization editor icon and handlebar syntax such as `{{profile.person.name.firstName}}`. Can add Journey Optimizer content fragments, or AEM content fragments when integrating Adobe Experience Manager as a Cloud Service or Managed Services. Can restrict a decision item to specific profiles with audiences combined using And / Or, or with a decision rule after selecting By rule. Can create up to 10 cappings for a decision item, setting the capping event, scope, type, threshold and Reset capping frequency. Can approve a decision item, use Undo approve to set its status back to Draft, and duplicate, delete or archive it. The page states that after publishing a decision item, the time period selected for the frequency (monthly, weekly or daily) cannot be changed. Where: "Create your first decision item".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Navigate to Decisioning > Catalogs, then select Create item.
* **Success check:** After you review and save the item, it appears in the list with the Draft status. Selecting Approve sets its status to Approved.
* **Previous:** Before creating a decision item, if you set conditions to determine to whom the item can be shown: [Learn how to create decision rules](/help/using/experience-decisioning/rules.md); For the prerequisites and guardrails of AEM content fragments in Decisioning: [Use AEM Content Fragments with Experience Decisioning](/help/using/integrations/aem-fragments.md)
* **Next:** To use the fragments added to a decision item in decision policies: [Leverage fragments in decision policies](/help/using/experience-decisioning/fragments-decision-policies.md)

+++

<!-- ai-section-version: 1 | source-hash: d666e164 -->
