---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** Once an API triggered campaign has been activated, you retrieve the generated sample cURL request from the campaign and use it with the Interactive Message Execution API to build your payload and trigger the campaign.

**Intents:**

* Copy the payload request from the cURL request section of a live API triggered campaign.
* Use the cURL request with the Interactive Message Execution API to build the payload and trigger the campaign.
* Find the endpoints for standard and High throughput campaigns in the Interactive Message Execution API documentation.
* Investigate email delivery delays of an API triggered campaign.
* Resolve 500 Internal Server Errors caused by Azure Cosmos DB authentication errors when triggering API-triggered campaigns.

**Glossary:**

* **cURL request section** *(product-specific)*: The section of the campaign that holds the generated sample payload request. The payload includes all personalization (profile and context) variables used in the message, and it is available once the campaign is live.
* **x-request-id** *(product-specific)*: A header of the API call. If you reuse a value, the system can treat the call as a duplicate of an earlier one and skip it, even when the calls target different campaigns.

**Guardrails:**

* If you have configured a specific start and/or end date when creating the campaign, the campaign is not executed outside these dates, and API calls fail.
* The call to the Interactive Message Execution REST API has a timeout of 60 sec. Internal retries are in place in case of unexpected timeouts to guarantee the delivery.
* Only one batch execution can run at a time for a campaign. If you trigger the campaign while a previous execution is still running, the API returns a 422 error.

**Terminology:**

* Canonical name: API triggered campaign — variants: API-triggered campaign
* Canonical name: Customer-Managed Keys — Acronym: CMK
* Canonical name: Interactive Message Execution API — variants: Interactive Message Execution REST API
* Do not confuse: standard campaigns ≠ High throughput campaigns: the endpoints in the cURL section differ between standard and High throughput campaigns.

**FAQ:**

* **When is the cURL request available?** It is available once the campaign is live.
* **What happens if I trigger the campaign while a previous execution is still running?** The API returns a 422 error. Check the status of the previous execution before you trigger the campaign again.
* **What happens if I trigger the campaign outside its start and end dates?** If you have configured a specific start and/or end date when creating the campaign, it is not executed outside these dates, and API calls fail.
* **What is the timeout of the Interactive Message Execution REST API call?** The call has a timeout of 60 sec. Internal retries are in place in case of unexpected timeouts to guarantee the delivery.
* **Where are the endpoints for standard and High throughput campaigns listed?** In the Interactive Message Execution API documentation.

**Troubleshooting:**

* **Email delivery delays:** If email delivery times exceed expectations, investigate potential outages or performance issues with external services, such as cloud infrastructure providers or email service providers. Journey Optimizer logs record message departure timestamps, which can help determine whether delays occurred downstream in the delivery pipeline.
* **500 Internal Server Errors with a 403 Forbidden error from Azure Cosmos DB:** The system logs show a message such as "Access to your account is currently revoked because the Azure Cosmos DB service is unable to obtain the AAD authentication token for the account's default identity". This error typically occurs when the Azure service principal required for Cosmos DB authentication has been disabled, deleted, or misconfigured. To resolve it, verify that your Azure service principal or managed identity is enabled and has not been disabled or deleted in your Azure Active Directory, confirm that the service principal has the necessary permissions to access the Azure Key Vault and Cosmos DB resources, consult the Azure Cosmos DB CMK troubleshooting guide if you are using Customer-Managed Keys (CMK), then re-enable the service principal if it was disabled and re-test your transactional campaign API calls.

**Best practices:**

* As a best practice, generate a new `x-request-id` header value for every API call, for example a UUID.
* Keeping the Azure service principal enabled and properly configured will prevent the Azure Cosmos DB authentication error in the future.

**Related pages:**

* For High throughput campaigns: [High throughput campaigns](/help/using/campaigns/api-triggered-high-throughput.md)

**Personas:**

* **marketer:** Can open the campaign and copy-paste the payload request from the cURL request section, which is available once the campaign is live. Can use this cURL request in the APIs to build the payload and trigger the campaign. The page states that only one batch execution can run at a time for a campaign. Where: "Trigger the campaign".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Open the campaign, then copy-paste the payload request from the cURL request section.

+++

<!-- ai-section-version: 1 | source-hash: c3252683 -->
