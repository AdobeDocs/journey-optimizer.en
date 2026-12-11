---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** Once an API triggered campaign has been activated, retrieve the generated sample cURL request from the campaign and use it in the API to build your payload and trigger the campaign.

**Intents:**

* Retrieve the payload request from the cURL request section of a live API triggered campaign.
* Use the cURL request in the APIs to build the payload and trigger the campaign.
* Know the start/end date, call timeout and one-execution-at-a-time constraints before triggering the campaign.
* Investigate email delivery delays.
* Resolve Azure Cosmos DB authentication errors that cause 500 Internal Server Errors.

**Glossary:**

* **cURL request** *(product-specific)*: The section of the campaign that holds the generated sample payload request. The payload includes all personalization (profile and context) variables used in the message. It is available once the campaign is live.
* **Interactive Message Execution REST API**: The API called to trigger the campaign.
* **Azure service principal**: The identity required for Cosmos DB authentication.

**Guardrails:**

* **Campaign start/end dates:** If you have configured a specific start and/or end date when creating the campaign, it is not executed outside these dates, and API calls fail.
* **Call timeout:** The call to the Interactive Message Execution REST API has a timeout of 60 sec. Internal retries are in place in case of unexpected timeouts to guarantee the delivery.
* **One audience execution at a time:** Only one batch execution can run at a time for a campaign. If you trigger the campaign while a previous execution is still running, the API returns a 422 error. Check the status of the previous execution before you trigger the campaign again.

**Terminology:**

* Canonical name: API triggered campaign — variants: API-triggered campaign.
* Canonical name: Customer-Managed Keys — Acronym: CMK.
* **Do not confuse:** "standard campaigns" ≠ "High throughput campaigns": the endpoints in the cURL section differ between them. All endpoints for both are listed in the Interactive Message Execution API documentation.

**FAQ:**

* **Where do I find the payload to trigger the campaign?** Open the campaign and copy-paste the payload request from the cURL request section. It is available once the campaign is live.
* **Why do API calls fail outside the campaign start and end dates?** If you configured a specific start and/or end date when creating the campaign, the campaign is not executed outside these dates, and API calls fail.
* **Why does the API return a 422 error when I trigger the campaign?** If you trigger the campaign while a previous execution is still running, the API returns a 422 error: only one batch execution can run at a time for a campaign. Check the status of the previous execution before you trigger the campaign again.
* **What is the timeout of the API call?** The call to the Interactive Message Execution REST API has a timeout of 60 sec, with internal retries in case of unexpected timeouts to guarantee the delivery.
* **Should I reuse an x-request-id value?** As a best practice, generate a new `x-request-id` header value for every API call.

**Troubleshooting:**

* **Email delivery times exceed expectations:** Investigate potential outages or performance issues with external services, such as cloud infrastructure providers or email service providers. Journey Optimizer logs record message departure timestamps, which can help determine whether delays occurred downstream in the delivery pipeline.
* **500 Internal Server Errors when triggering API-triggered campaigns, with a 403 Forbidden error from Azure Cosmos DB in the system logs** (for example _"Access to your account is currently revoked because the Azure Cosmos DB service is unable to obtain the AAD authentication token for the account's default identity"_): This error typically occurs when the Azure service principal required for Cosmos DB authentication has been disabled, deleted, or misconfigured. To resolve it, verify that the Azure service principal or managed identity is enabled and has not been disabled or deleted in your Azure Active Directory, confirm that it has the necessary permissions to access the Azure Key Vault and Cosmos DB resources, and, if you are using Customer-Managed Keys (CMK), consult the Azure Cosmos DB CMK troubleshooting guide. Then re-enable the service principal if it was disabled, and re-test the API calls to confirm that authentication succeeds and messages are delivered.

**Best practices:**

* Generate a new `x-request-id` header value for every API call, for example a UUID (recommended as a best practice). If you reuse a value, the system can treat the call as a duplicate of an earlier one and skip it, even when the calls target different campaigns.
* Keep the Azure service principal enabled and properly configured to prevent the Azure Cosmos DB authentication error.

**Related pages:**

* For other guardrails and limitations of API triggered campaigns: [API triggered campaign guardrails](/help/using/campaigns/api-triggered-campaigns.md)
* For High throughput campaigns: [High throughput campaigns](/help/using/campaigns/api-triggered-high-throughput.md)

**Personas:**

* **marketer:** Can open the live API triggered campaign, copy-paste the payload request from the cURL request section, and use it in the APIs to trigger the campaign. The page states that only one batch execution can run at a time for a campaign. Where: "Trigger the campaign".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Open the campaign, then copy-paste the payload request from the cURL request section.
* **Next:** For other guardrails and limitations of API triggered campaigns: [API triggered campaign guardrails](/help/using/campaigns/api-triggered-campaigns.md)

+++

<!-- ai-section-version: 1 | source-hash: 0fb71a6d -->
