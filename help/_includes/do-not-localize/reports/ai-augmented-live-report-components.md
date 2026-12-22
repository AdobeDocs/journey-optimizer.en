---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page gives the definitions of the journey, email, mobile, landing page, and push notification metrics used across Adobe Journey Optimizer reports, depending on the delivery type.

**Intents:**

* Look up the definition of a journey metric, such as Entered profiles, Exited profiles or Failed individual journey.
* Look up the definition of an entry of the Email and mobile dimensions and metrics table, such as Targeted, Sent, Delivered, Hard bounce or Open Rate.
* Look up the offer entries of the Email and mobile dimensions and metrics table, such as Offer click rate, Offer impression rate, Offer name and Placement name.
* Look up the definition of a landing page metric, such as Conversion, Total visits or Unique visitors.
* Look up the definition of a push notification metric, such as Actions, Engagements or Opens.
* Find the definition of a metric name that appears in several tables, such as Bounces, Clicks or Opens, for the matching delivery type.

**Glossary:**

* Actions successfully executed (Journey metrics) *(product-specific)*: Total number of Actions successfully executed for a journey.
* Entered profiles (Journey metrics) *(product-specific)*: Total number of individuals who reached the entry event of the journey.
* Error in action (Journey metrics) *(product-specific)*: Total number of errors that occurred for Actions.
* Exited profiles (Journey metrics) *(product-specific)*: Total number of individuals who exited the journey.
* Failed individual journey (Journey metrics) *(product-specific)*: Total number of individual journeys that were not successfully executed.
* Bounces (Email and mobile dimensions and metrics; Push notification metrics): Total of errors cumulated during delivery and automatic return processing.
* Bounce Rate (Email and mobile dimensions and metrics): Percentage of emails that bounced compared to emails sent.
* Clicks (Email and mobile dimensions and metrics): Number of times content was clicked in an email.
* Delivered (Email and mobile dimensions and metrics; Push notification metrics): Number of messages successfully sent.
* Delivery Rate (Email and mobile dimensions and metrics): Percentage of messages successfully sent.
* Errors (Email and mobile dimensions and metrics; Push notification metrics): Total number of errors that occurred during a delivery preventing it from being sent to profiles.
* Error Rate (Email and mobile dimensions and metrics): Percentage of errors that occurred during a delivery preventing it from being sent compared to emails sent.
* Excluded (Email and mobile dimensions and metrics; Push notification metrics) *(product-specific)*: Number of profiles which have been excluded by Adobe Journey Optimizer.
* Hard bounce (Email and mobile dimensions and metrics): Total number of permanent errors, such as a wrong email address, involving an error message that explicitly states that the address is invalid, such as Unknown user.
* Soft bounce (Email and mobile dimensions and metrics): Total number of temporary errors, such as a full inbox.
* Offer click rate (Email and mobile dimensions and metrics): Percentage of users who interacted with the offer.
* Offer impression rate (Email and mobile dimensions and metrics): Percentage of opened offers compared to the number of sent offers.
* Offer name (Email and mobile dimensions and metrics): Name of the offer added in the delivery.
* Offer sent (Email and mobile dimensions and metrics): Total number of sends for the offer.
* Placement name (Email and mobile dimensions and metrics): Name of your placement used to display your offer.
* Opens (Email and mobile dimensions and metrics): Number of times the message was opened.
* Open Rate (Email and mobile dimensions and metrics): Total number of opened emails compared to the number of delivered emails.
* Retries (Email and mobile dimensions and metrics): Number of emails in the queue for retries.
* Sent (Email and mobile dimensions and metrics; Push notification metrics): Total number of sends for the delivery.
* Spam complaints (Email and mobile dimensions and metrics): Number of times a message was declared as spam or junk.
* Targeted (Email and mobile dimensions and metrics): Total number of messages processed during the delivery analysis.
* Unique Clicks (Email and mobile dimensions and metrics): Number of recipients who clicked on content in an email.
* Unique Click Rate (Email and mobile dimensions and metrics): Percentage of users who interacted with the delivery.
* Unique Opens (Email and mobile dimensions and metrics): Number of recipients who opened the delivery.
* Unsubscriptions (Email and mobile dimensions and metrics): Number of clicks on the unsubscription link.
* Bounces (Landing page metrics): Number of persons who did not interact with the landing page and did not complete the action of subscribing.
* Clicks (Landing page metrics): Number of times content was clicked on in the landing page.
* Conversion (Landing page metrics): Number of persons who interacted with the landing page, for example persons who subscribed to a form.
* Journey(s) (Landing page metrics): Number of visits to your landing page coming from a journey.
* Other sources (Landing page metrics): Number of visits to your landing page coming from an external source instead of a journey.
* Total visits (Landing page metrics): Total number of visits to your landing page coming from journeys and external sources, including multiple visits of one recipient.
* Unique visitors (Landing page metrics): Number of persons who visited your landing page; multiple visits of one recipient are not taken into account.
* Visits (Landing page metrics): Number of visits to your landing page, including multiple visits of one recipient.
* Actions (Push notification metrics): Total number of actions on the push notification delivered, for example a button click or a dismissal.
* Engagements (Push notification metrics): Total number of opens and actions for the push notification, that is, if the profile opened the push or if a button was clicked on.
* Opens (Push notification metrics): Number of push notifications delivered to the device and clicked on by users, thus opening the app. Opens can be 0 or lower than the actual number if the app does not send the app-open event.
* Targeted (Push notification metrics): Total number of push messages processed during the delivery analysis.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO
* Do not confuse: "Opens" (Push notification metrics) ≠ "Push Click": Opens is similar to the Push Click, except that a Push Open will not be triggered if the notification was dismissed.

**FAQ:**

* **What is the difference between Sent and Delivered?** In the Email and mobile dimensions and metrics and in the Push notification metrics, Sent is the total number of sends for the delivery. Delivered is the number of messages successfully sent.
* **What is the difference between a Hard bounce and a Soft bounce?** In the Email and mobile dimensions and metrics, Hard bounce counts permanent errors, such as a wrong email address. Soft bounce counts temporary errors, such as a full inbox.
* **What do Bounce Rate and Open Rate compare?** Bounce Rate is the percentage of emails that bounced compared to emails sent. Open Rate is the total number of opened emails compared to the number of delivered emails.
* **What does Bounces count in the Landing page metrics?** The number of persons who did not interact with the landing page and did not complete the action of subscribing.
* **How do Total visits, Visits and Unique visitors differ in the Landing page metrics?** Total visits counts visits coming from journeys and external sources, including multiple visits of one recipient. Visits counts visits to the landing page, including multiple visits of one recipient. Unique visitors counts persons who visited the landing page, and multiple visits of one recipient are not taken into account.
* **What does Engagements count for a push notification?** The total number of opens and actions for the push notification, that is, if the profile opened the push or if a button was clicked on.

**Related pages:**

* Offer name metric, for more information: [Create personalized offers](/help/using/offers/offer-library/creating-personalized-offers.md)
* Placement name metric, for more information on placement: [Create placements](/help/using/offers/offer-library/creating-placements.md)

**Personas:**

* **marketer:** Can get the list of metrics used in reports and their definitions, depending on the delivery type. Can look up journey metrics in the Journey metrics table. Can look up email and mobile entries in the Email and mobile dimensions and metrics table. Can look up landing page metrics in the Landing page metrics table. Can look up push notification metrics in the Push notification metrics table. Where: "List of components".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Look up the definition of a metric in the table that matches its delivery type.

+++

<!-- ai-section-version: 1 | source-hash: c587a37f -->
