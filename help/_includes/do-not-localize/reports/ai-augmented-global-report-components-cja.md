---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** Gives the definitions of the metrics used in Adobe Journey Optimizer reports, in one table each for Journey metrics, Email metrics, Mobile metrics, In-app metrics, Push notification metrics, Landing page metrics, Direct mail, Content card metrics, Web pages metrics and Code-based experiences metrics.

**Intents:**

* Find the definitions of the Journey metrics, such as Journey engagement, Journey enters, Journey exits, Journey failures and Unique Journey enters.
* Interpret Email metrics such as Estimated Email Opens, Targeted, Send exclusions, Unique Bounce Rate and Unsubscribes.
* Read the definitions of the Mobile metrics, In-app metrics and Push notification metrics, such as Outbound SMS errors, Inbound dismisses and Push custom actions.
* Understand the Landing page metrics and the metrics of the Direct mail table, such as Landing page conversion rate, Unique landing page views, Outbound Exclusions and Profiles.
* Understand the Content card metrics, Web pages metrics and Code-based experiences metrics, such as People, Unique displays, Decisioning KPIs and Engagement Funnel by Selection Strategy.
* Tell apart metrics that have the same name but a different definition depending on the delivery type, such as Targeted or Bounce rate.

**Glossary:**

* **Journey engagement** (Journey metrics) *(product-specific)*: Total number of unique individuals who received messages sent through the journey, representing distinct profiles that reached a designated action point in the journey.
* **Estimated Email Opens** (Email metrics) *(product-specific)*: Estimate of total email opens that accounts for both direct opens by profiles and automated opens triggered by mail servers. It adjusts for opens triggered by mail servers for privacy or security scanning by applying an open rate calculated from recipients who manually opened the email to those whose emails were only opened by mail servers.
* **Targeted** (Email metrics): Number of profiles that qualified for the audience before exclusions, suppressions, or consent removals were applied. In journeys with re-entrance enabled, a profile may be targeted multiple times.
* **Unique Send Exclusions** (Email metrics): Number of unique profiles excluded from receiving messages due to eligibility rules, audience segmentation, or profile status.
* **Error Reason** (Email metrics and Push notification metrics): Name of the specific original cause of the error.
* **Displays** (Mobile metrics): In the Tracked Link URLs panel, number of times a tracked link was displayed to a profile, broken down by Link URL.
* **Inbound triggered** (In-app metrics): Number of times an In-app message was triggered by a user interaction or predefined event.
* **Opens** (Push notification metrics): Number of push notifications delivered to the device and clicked on by users, thus opening the app. Unlike a Push Click, a Push Open is not triggered if the notification was dismissed. Opens can be 0 or lower than the actual number if the app does not send the app-open event.
* **Engagements** (Push notification metrics): Total number of opens and actions for the push notification, that is, if the profile opened the push or if a button was clicked on.
* **Landing page conversion** (Landing page metrics): Number of persons who interacted with the landing page, for example, subscribed to a form.
* **Decisioning KPIs** (Code-based experiences metrics) *(product-specific)*: Key insights into visitors' engagement with experiences, including total items, total clicks, total displays, and fallback rate.
* **Ranking Strategy** (Code-based experiences metrics) *(product-specific)*: Insights into the performance of AI-driven ranking models comparing two traffic types: Model Driven and Holdout.

**Guardrails:**

* In the Email metrics, when calculating Unique Clicks, the last 10 days are taken into account.
* In the Email metrics, when calculating Unique Opens, the last 10 days are taken into account.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO
* Canonical name: Clickthrough rate — Acronym: CTR
* Canonical name: Clickthrough open rate — Acronym: CTOR
* Canonical name: Mobile message — variants: SMS
* Do not confuse: "Bounce rate" (Email metrics) ≠ "Bounce rate" (Landing page metrics). In the Email metrics, Bounce rate is the percentage of emails that resulted in a bounce, relative to the total number of sent emails. In the Landing page metrics, Bounce rate is the percentage of persons who viewed the landing page but did not interact or subscribe, relative to the total number of visits.

**FAQ:**

* **Can a profile be targeted more than once in the Targeted metric of the Email metrics?** Yes. In journeys with re-entrance enabled, a profile may be targeted multiple times.
* **How many days are taken into account when calculating unique clicks and unique opens in the Email metrics?** The last 10 days are taken into account, for Unique Clicks and for Unique Opens.
* **Does Targeted have the same definition for email, push notifications and direct mail?** No. In the Email metrics, Targeted is the number of profiles that qualified for the audience before exclusions, suppressions, or consent removals were applied; in the Push notification metrics, it is the total number of push messages processed during the delivery analysis; in the Direct mail table, it is the total number of direct mail messages prepared and processed for sending.
* **Which panel do Displays and Unique Displays refer to in the Mobile metrics?** The Tracked Link URLs panel: Displays is the number of times a tracked link was displayed to a profile, and Unique Displays is the number of unique profiles to whom a tracked link was displayed, excluding multiple displays to the same profile, both broken down by Link URL.
* **Is a Push Open triggered if the push notification was dismissed?** No. A Push Open will not be triggered if the notification was dismissed.

**Related pages:**

* For the Error Reason metric: [Learn more about error reasons](/help/using/reports/exclusion-list.md)
* For the Offer name metric: [Create personalized offers](/help/using/offers/offer-library/creating-personalized-offers.md)
* For more information on placement: [Create placements](/help/using/offers/offer-library/creating-placements.md)

**Personas:**

* **marketer:** Can find the definitions of the metrics used in Adobe Journey Optimizer reports, depending on the delivery type. Can use the Journey metrics, Email metrics, Mobile metrics, In-app metrics and Push notification metrics tables. Can use the Landing page metrics, Direct mail, Content card metrics, Web pages metrics and Code-based experiences metrics tables. Can tell apart metrics that have the same name but a different definition depending on the delivery type. The page states that, in the Email metrics table, the last 10 days are taken into account when calculating Unique Clicks and Unique Opens. Where: "List of metrics".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Read the definitions of the metrics in the table of the delivery type you use.
* **Next:** To learn more about error reasons: [Learn more about error reasons](/help/using/reports/exclusion-list.md); To learn more about how exclusions are counted: [Learn more about how exclusions are counted](/help/using/reports/exclusion-list.md)

+++

<!-- ai-section-version: 1 | source-hash: 0258b92e -->
