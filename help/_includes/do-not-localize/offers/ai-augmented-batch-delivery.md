---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** Batch decisioning in the legacy Decision Management capability delivers offer decisions to all profiles in a given Adobe Experience Platform audience and places the offer content for each profile in an Adobe Experience Platform dataset.

**Intents:**

* Create a job request in Journey Optimizer from the Batch decisioning tab of the Offers menu to deliver offer decisions to all profiles in an Adobe Experience Platform audience.
* Add one or multiple offer decision scopes to a job request by selecting a placement and a decision for each scope.
* Adjust the number of offers returned for each profile with the Request offer per profile option.
* Include the offer content in the dataset with the Include content option.
* Monitor batch jobs and their statuses from the Batch decisioning tab.
* Duplicate an existing job request to create a new request.

**Glossary:**

* **Batch decisioning** *(product-specific)*: Delivery of offer decisions to all profiles in a given Adobe Experience Platform audience. The offer content for each profile in the audience is placed in an Adobe Experience Platform dataset where it is available for custom batch workflows.
* **Job request** *(product-specific)*: The request created in Journey Optimizer that contains information on the audience to target and the offer decision to use.
* **End-to-end time** *(product-specific)*: For every batch job, the duration from the time the workload is created to the time when the decision result is available in the output dataset.
* **Queued**: Status of a job request that has been created and has entered the processing queue.
* **Processing**: Status of a job request that is being processed.
* **Ingesting**: Status of a job request that has been executed and whose result data are being ingested in the selected dataset.
* **Completed**: Status of a job request that has been executed and whose result data are now stored into the selected dataset.
* **Error**: Status a job request gets if an error occurs while the job request is being executed.

**Guardrails:**

* You can request up to 30 offers per decision scope.
* Up to 5 batch jobs can be run at a time per dataset. Any other batch requests with the same output dataset are added to the queue, and a queued job is picked up to process once the previous job has finished running.
* A batch job runs off of the profile snapshot that occurs once a day. Batch decisioning always loads profiles from the most recent snapshot.
* Expect to wait up to 24 hours after you create an audience before you try the batch decisioning API.
* Batch decisioning uses profile snapshot data and does not access experience events (xEvents). As a result, offers that depend on xEvent data may not qualify during batch processing. If no other offer qualifies, the fallback offer may be returned. For batch decisioning, use profile attributes or audiences for eligibility.
* The audience size is the main factor that affects the end-to-end batch decision time. If the eligible offer has a global frequency cap enabled, batch decisioning takes additional time to complete.
* Approximate end-to-end processing time with frequency cap enabled for eligible offers: 7 minutes for 10 thousand profiles or less, 30 minutes for 1 million profiles or less, 50 minutes for 15 million profiles or less.
* Approximate end-to-end processing time without frequency cap for eligible offers: 6 minutes for 10 thousand profiles or less, 8 minutes for 1 million profiles or less, 16 minutes for 15 million profiles or less.

**Prerequisites and permissions:**

* A dataset in Adobe Experience Platform, used to store the decision result using the "ODE DecisionEvents" schema.
* An audience in Adobe Experience Platform. The audience should be evaluated and then updated.
* A decision in Adobe Journey Optimizer.

**Applicability:**

* Applies to: batch decisioning for the legacy Decision Management capability.
* Does not apply to: the new Decisioning capability, where batch decisioning is available for direct mail and is covered on a separate page.

**Terminology:**

* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Platform
* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Experience events — Acronym: xEvents — variants: xEvent data

**FAQ:**

* **Where are the results of a batch job stored?** In the Adobe Experience Platform dataset selected in the job request. You can access the dataset by selecting its name in the jobs list.
* **How many offers are returned for each profile?** By default, one offer of the decision scope is returned for each profile. You can adjust the number with the Request offer per profile option, up to 30 offers per decision scope.
* **Is the offer content included in the dataset?** If you want to include the offer content in the dataset, toggle the Include content option on. This option is disabled by default.
* **Why may an offer not qualify during batch processing?** Batch decisioning uses profile snapshot data and does not access experience events (xEvents), so offers that depend on xEvent data may not qualify.
* **How do I get the latest status of a job request?** Use the ellipsis button next to the job to refresh it.
* **Can batch delivery be performed using APIs?** Yes. Batch delivery can also be performed using APIs.

**Troubleshooting:**

* **Error** status: an error occurred while the job request was being executed. Try duplicating the batch job in order to create a new request.

**Related pages:**

* For batch decisioning with the new Decisioning capability (direct mail): [Batch decisioning in direct mail](/help/using/experience-decisioning/batch-decisioning-direct-mail.md)
* To find out which capability you are using: [Learn about Decisioning](/help/using/experience-decisioning/gs-experience-decisioning.md)
* To perform batch delivery using APIs: [Batch Decisioning API documentation](/help/using/offers/api-reference/offer-delivery-api/batch-decisioning-api.md)
* To create the decision required before configuring a job request: [Learn how to create a decision](/help/using/offers/offer-activities/create-offer-activities.md)

**Personas:**

* **marketer:** Can open the Batch decisioning tab of the Offers menu and select Create request to create a job request. Can name the job request, select the dataset where the job data should be sent, and select the Adobe Experience Platform audience to target. Can select one or multiple offer decision scopes by selecting a placement and a decision, then selecting Add. Can adjust the number of returned offers with the Request offer per profile option and toggle the Include content option on. Can monitor batch jobs and their statuses from the Batch decisioning tab and duplicate an existing job to create a new request. The page states that up to 30 offers can be requested per decision scope. Where: "Create a job request".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** In the Offers menu, open the Batch decisioning tab, then select Create request.
* **Success check:** The job request has the Completed status, and the result data are now stored into the selected dataset.
* **Previous:** Before configuring a job request, make sure you have created a decision in Adobe Journey Optimizer: [Learn how to create a decision](/help/using/offers/offer-activities/create-offer-activities.md)

+++

<!-- ai-section-version: 1 | source-hash: 9ef53347 -->
