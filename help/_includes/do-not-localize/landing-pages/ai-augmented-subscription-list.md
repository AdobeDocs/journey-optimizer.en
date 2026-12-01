---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** In Journey Optimizer, a subscription list gathers the customers who have opted in to receive communications on a specific subject, event or interest; the page explains how to create, use, browse and monitor subscription lists.

**Intents:**

* Create a subscription list from Customer > Subscription list with the Create subscription list button, a title and a description.
* Define a start date and an end date for a subscription list, and select or create Adobe Experience Platform tags from the Tags field.
* Add profiles to a subscription list through a landing page.
* Use subscription lists as audiences when building journeys, and adding personalization.
* Filter the subscription lists based on the creation date or modification date, and their status.
* Monitor subscription list impacts through the Subscription list Live report and the Subscription list All time reports, with Customer Journey Analytics.

**Glossary:**

* **Subscription service:** Marketing goods and services provided to customers who have opted in to receive communications on a specific subject, event or interest on an ongoing basis. *(product-specific)*
* **Subscription list:** In Journey Optimizer, the list that gathers the customers who opted in to a subscription service. *(product-specific)*
* **Associated streaming segment:** A streaming segment that is automatically generated in Adobe Experience Platform when you create a subscription list. *(product-specific)*
* **Not started:** Status of a subscription list with a start date that is later than the current day. The subscribed profiles do not receive communications relating to this subscription list yet. *(product-specific)*
* **Live:** Status of a subscription list when the current day is between its start date and end date, or when no end or start dates were defined, which means the subscription list is always live. *(product-specific)*
* **Expired:** Status of a subscription list whose end date is passed, so the subscription list is not valid anymore. Any subscribed profile does not receive any more communications relating to this subscription list. *(product-specific)*
* **Subscription list Live report:** Live reports, accessible from the Last 24 hrs tab, that display events that took place within the past 24 hours, with a minimum time interval of two minutes from the event occurrence. *(product-specific)*
* **Subscription list All time reports, with Customer Journey Analytics:** Reports that focus on events that occurred at least two hours ago and cover events over a selected time period. *(product-specific)*
* **Subscription report:** A report that offers insights into profiles' subscriptions and unsubscriptions associated with particular lists. *(product-specific)*

**Guardrails:**

* The title and the description of a subscription list are mandatory fields.
* Currently, you cannot use spacing or enter a name that already exists for another subscription list in the Title field.
* Each subscription list can be used only once on the primary page of a landing page.

**Prerequisites and permissions:**

* For the streaming segment associated with a subscription list to be created successfully, the merge policy must have the Active-On-Edge option enabled.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Platform
* Canonical name: Customer Journey Analytics — Acronym: CJA — variants: none

**FAQ:**

* **How can profiles be added to a subscription list?** Through a landing page. Profiles who opt in through the landing page form are added to the subscription list that you created for this purpose.
* **What is generated when I create a subscription list?** An associated streaming segment is automatically generated in Adobe Experience Platform.
* **Why is my subscription list always live?** When you did not define end or start dates, the subscription list is always live.
* **Can a subscription list be used several times in a landing page?** Each subscription list can be used only once on the primary page of a landing page.
* **Which events do the subscription list reports cover?** Live reports display events that took place within the past 24 hours; All time reports focus on events that occurred at least two hours ago, over a selected time period.

**Examples:**

* A subscription service can be used for a newsletter (for example "Running series"), an event (for example "Summit 2021"), a webinar (for example "Learn more about crypto"), an interest on a particular product, sport or service (for example "Interested to buy a house in the next 12 months"), or a preference on how to be notified (for example "Receive new song notifications on email").
* To invite an audience to register to an event or subscribe to a newsletter, you can send them a message with a link to a landing page for them to join the event or subscribe.
* When a customer subscribes to a streaming service, it can trigger the immediate dispatch of a welcome email series, encouraging them to log into the app for the first time and set their viewing preferences.

**Related pages:**

* To add profiles to a subscription list: [landing page](/help/using/landing-pages/create-lp.md)
* For an example of how to use a subscription list: [Landing page use cases](/help/using/landing-pages/lp-use-cases.md)
* For Adobe Experience Platform tags: [Search, filter, organize](/help/using/start/search-filter-categorize.md)
* For using a subscription list on the primary page of a landing page: [Define landing page-specific content](/help/using/landing-pages/lp-content.md)
* For the Subscription list Live report: [Subscription live report](/help/using/reports/subscription-report-live.md)
* For the Subscription list All time reports, with Customer Journey Analytics: [Subscription report](/help/using/reports/subscription-report-global-cja.md)

**Personas:**

* **marketer:** Can create a subscription list from Customer > Subscription list with the Create subscription list button, adding a mandatory title and description. Can define a start date and end date for the subscription list. Can select or create Adobe Experience Platform tags from the Tags field. Can add profiles to the subscription list through a landing page. Can use subscription lists as audiences when building journeys, and adding personalization. Can filter the subscription lists based on the creation date or modification date, and their status. Can monitor subscription list impacts through the Subscription list Live report. Can access the Subscription list All time reports, with Customer Journey Analytics. The page states that each subscription list can be used only once on the primary page of a landing page. Where: "Create a subscription list".

**Onboarding:**

* **Level:** Beginner
* **First minimal step:** Select Customer > Subscription list to access the subscription lists.
* **Success check:** The list displays all the subscription lists created.

+++

<!-- ai-section-version: 1 | source-hash: f2c9b6fb -->
