---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** For the legacy Decision Management capability, constraints define the conditions under which an offer is displayed: offer eligibility, priority and capping.

**Intents:**

* Restrict an offer to specific profiles with All visitors, Visitors who fall into one or multiple audiences, or By defined decision rule in the Offer eligibility section.
* Set the Priority of an offer compared to other offers when the user qualifies for more than one offer.
* Create capping rules that define the maximum number of times an offer can be presented, with a capping event, a capping type, a capping count limit, a reset frequency and a placement scope.
* Cap an offer on a custom event, for example the number of checkouts, with the Create custom event rules builder.
* Understand how changing the start or end date of an approved offer can impact capping per profile.
* Understand how the frequency capping counter is updated with the Edge Decisioning API, the Decisioning API and the Batch Decisioning API.

**Glossary:**

* **Constraints** *(product-specific)*: The conditions under which an offer will be displayed.
* **Offer eligibility** *(product-specific)*: The section that restricts the offer to specific profiles defined using audiences or decision rules. By default, All visitors is selected, meaning that any profile is eligible to be presented the offer.
* **Priority** *(product-specific)*: The priority of the offer compared to other offers if the user qualifies for more than one offer. The higher an offer's priority, the higher its priority compared to other offers.
* **Audience**: A group of Adobe Experience Platform profiles that match a certain logic based on profile attributes and experience events. The output of an audience is a list of profiles.
* **Decision rule** *(product-specific)*: A function executed on demand against a single profile during the decisioning process. It is based on data available in Adobe Experience Platform and determines to whom an offer can be shown.
* **Capping** *(product-specific)*: A constraint that defines the maximum number of times an offer can be presented.
* **Capping event** *(product-specific)*: The event taken into account to increase the capping counter: Decision event (default value), Clicks, Impression or Custom event.
* **In total** / **Per profile** *(product-specific)*: Capping types. In total defines how many times an offer can be proposed across all users; Per profile defines how many times an offer can be proposed to the same user.
* **Capping count limit** *(product-specific)*: The field that specifies the number of times the offer can be presented.
* **Reset capping frequency** *(product-specific)*: The field that defines how often the capping count is reset (daily, weekly or monthly, with a number of days, weeks or months).
* **Apply capping across all placements** *(product-specific)*: Capping counts total all decisions across the placements associated with the offer.
* **Apply capping to each placement** *(product-specific)*: Capping counts apply decision counts for each placement separately.

**Guardrails:**

* The offer priority must be an integer value (no decimals).
* You can add up to 10 capping rules for a given offer.
* The capping count limit must be an integer greater than 0.
* Capping counters reset when the offer expires or 2 years after the offer start date, whichever comes first.
* Any reset capping frequency duration cannot exceed 2 years (the corresponding number of months, weeks or days) (hard limit).
* The frequency capping counter reset happens at 12am UTC, on the day that you defined or on the first day of the week or month when applicable. The week start day is Sunday.
* After publishing an offer, you cannot change the time period (monthly, weekly or daily) selected for the frequency. You can still edit the frequency capping if the offer has the Draft status and was never published before with frequency capping enabled.
* There may be a buffer time of up to 15 minutes before events are counted toward frequency capping constraints, either when the offer is approved or when the capping is created, whichever occurs last.
* The use of impressions as capping events is available for inbound channels only.
* Event-based offers are currently not supported in Journey Optimizer. A decision rule based on an event cannot be leveraged in an offer.
* Profile estimates are unavailable when rule parameters include data not in the profile, such as context data.
* For all capping events except decision event, the decision management feedback may not be automatically collected, which could result in the capping counter not being correctly incremented.
* The number of times an offer is proposed is calculated at email preparation time: offers in a prepared email count towards the max cap regardless of whether or not the email is sent.
* Frequency capping rules are exported from each hub region only to its associated edge regions. With the Edge Decisioning API, when no matching rule is available in the edge region, no counter is created for the profile and the frequency capping rule does not apply.
* A profile's counter is not shared across edge regions.
* When counters are propagated from edge to hub or from hub to edge regions, a delay of up to 30 minutes may apply.

**Applicability:**

* Applies to offer constraints for the legacy Decision Management capability; does not apply to the new Decisioning capability.

**Terminology:**

* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Platform
* Canonical name: Experience Data Model — Acronym: XDM — variants: Adobe Experience Platform XDM

**FAQ:**

* **What is the difference between audiences and decision rules for offer eligibility?** The output of an audience is a list of profiles, and Offer Management does not recompute the audience, which may not be up-to-date when presenting the offer. A decision rule is executed every single time a decision is made, which ensures that each profile gets the latest and the best offer.
* **Which events can be used to increase the capping counter?** Decision event (default value), Clicks, Impression (inbound channels only) and Custom event.
* **Can I change the capping frequency after publishing the offer?** You cannot change the time period (monthly, weekly or daily) after publishing. You can still edit the frequency capping if the offer has the Draft status and was never published before with frequency capping enabled.
* **Why is frequency capping not enforced for some Edge Decisioning API requests?** Frequency capping rules are only available in the edge regions associated with your Organization's hub region. Requests routed to another edge region do not create a counter, and the frequency capping rule does not apply.
* **How quickly is the frequency capping counter updated?** In an Edge Decisioning API decision, in less than 3 seconds. In a Decisioning API decision, the counter may be updated with a few minutes of delay, depending on traffic. In a Batch Decisioning API decision, the counter remains unchanged as long as the same snapshot is used.
* **Can changing the dates of an offer impact capping?** Yes, if the offer is approved, capping is already applied to the offer and capping is defined per profile. For example, if the new start date is after the current end date, the new capping count starts again from 0 for all profiles on the new start date.

**Examples:**

* Constraints example: the offer is considered for users that match the "Gold Loyalty Customers" decision rule only, its priority is set to "50" (presented before offers with a priority between 1 and 49 and after offers with a priority of at least 51), and it is presented only once a month per user across all placements.
* Custom capping event: to cap on the number of checkouts, select Custom event, use Add custom event, then in the Create custom event rules builder choose Commerce > Checkouts > Value and select exists. With 10 in the Capping count limit field, no more offers are sent after 10 checkouts.
* Capping type: an electronics retailer with a 'TV doorbuster deal' returns the offer only 200 times across all profiles (In total); a bank with a 'Platinum credit card' offer does not show it more than 5 times per profile (Per profile).
* Reset capping frequency: to reset the capping count every 2 weeks, select Weekly and type 2 in the other field.
* Capping and placements: with an Email placement and a Web placement and capping at 2 per profile across all placements, each profile could receive the offer up to 2 times in total; with 2 per profile for each placement, up to 2 times for the email placement and an additional 2 times for the web placement.
* Edge regions: with hub region NLD2, a request from the IRL1 edge region increments the profile's counter, but a request from JPN3 does not create a counter. With hub region VA7, the rules are only available in its associated edge regions (for example, VA6 and OR2).
* Changing dates: an offer runs from January 1 to January 31; on January 10 its end date is changed to February 15. Only profile Z is presented the offer from January 11 to January 31, so the counters of profiles X and Y expire and their capping counts are reset to 0 on January 31.

**Best practices:**

* If your audience is global, make sure that the Edge Decisioning requests are routed to edge regions associated with your Organization's hub region.
* To make sure each capping event is tracked and accounted for in the capping counter, ensure that the schema used to collect experience events includes the correct field group for that event.

**Related pages:**

* For offer constraints in the new Decisioning capability: [Build rules](/help/using/experience-decisioning/rules.md)
* To find out which capability you are using: [Learn about Decisioning](/help/using/experience-decisioning/gs-experience-decisioning.md)
* To limit an offer to audience members: [Adobe Experience Platform audiences](/help/using/audience/about-audiences.md)
* To associate a decision rule with the offer: [decision rule](/help/using/offers/offer-library/creating-decision-rules.md)
* When several representations are defined for the offer: [representations](/help/using/offers/offer-library/add-representations.md)
* To define an offer's date: [Create personalized offers](/help/using/offers/offer-library/creating-personalized-offers.md)
* For decision management feedback collection: [Data collection](/help/using/offers/data-collection/data-collection.md)
* For the schema field groups needed to track capping events: [Configure events capture](/help/using/offers/data-collection/schema-requirement.md)
* For the Edge Decisioning API and the Decisioning API: [Edge Decisioning API](/help/using/offers/api-reference/offer-delivery-api/start-offer-delivery-apis.md)
* For the Batch Decisioning API: [Batch Decisioning API](/help/using/offers/api-reference/offer-delivery-api/batch-decisioning-api.md)

**Personas:**

* **marketer:** Can configure the Offer eligibility with All visitors, Visitors who fall into one or multiple audiences, or By defined decision rule. Can define the Priority of the offer compared to other ones if the user qualifies for more than one offer. Can add up to 10 capping rules for a given offer with Create capping. Can set the capping event, the capping type, the Capping count limit, the Reset capping frequency and the placement scope of each capping rule. The page states that the offer priority must be an integer value (no decimals). Where: "Add constraints to an offer".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Configure the Offer eligibility of the offer.
* **Success check:** When you select audiences or decision rules, you can see information on the estimated qualified profiles.

+++

<!-- ai-section-version: 1 | source-hash: 58a351ae -->
