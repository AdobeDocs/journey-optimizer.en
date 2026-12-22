---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** Activate High throughput mode for API-triggered campaigns to send very large-scale, real-time transactional email and push messages without relying on profiles, using High throughput channel configurations (and, for email, a dedicated High throughput IP pool) that you set up in the product UI.

**Intents:**

* Decide whether a use case needs a standard API-triggered campaign or a High throughput campaign.
* Understand the guardrails and unsupported features of High throughput campaigns.
* Create a dedicated High throughput IP pool with secondary region IPs for email.
* Create a High throughput email channel configuration or a High throughput push channel configuration.
* Know where feedback and tracking data for High throughput campaigns is stored.

**Glossary:**

* **High throughput mode** *(product-specific)*: A mode for API-triggered campaigns designed for organizations that need very large-scale, real-time transactional messaging, with a configuration model different from regular API-triggered campaigns.
* **High throughput campaign** *(product-specific)*: An API-triggered campaign that runs in High throughput mode and operates independently of Adobe Profiles.
* **Standard API-triggered campaign** *(product-specific)*: A regular API-triggered campaign, included in the base offering, that uses Adobe Profiles.
* **High throughput transactional messaging add-on** *(product-specific)*: The add-on an organization purchases to use High throughput mode.
* **High throughput channel configuration** *(product-specific)*: An email or push channel configuration created with the Create as a High throughput configuration toggle enabled. For email, the channel configuration uses the Transactional email type.
* **Dedicated High throughput IP pool** *(product-specific)*: An IP pool created with the Enable high-throughput option selected, which contains one or more secondary region IPs. In the IP pool details section of a High throughput email channel configuration, only High throughput IP pools are listed.
* **Secondary region** *(product-specific)*: The region where sending IPs are provisioned when you purchase the High throughput add-on, in addition to the IPs allocated to you in your primary region.
* **Failover**: If the primary region becomes unavailable, all High throughput traffic automatically switches to the secondary region, so transactional messages keep being delivered.
* **IP warm-up**: Part of the High throughput traffic is routed through the secondary region on an ongoing basis to keep the secondary region IPs warm, because sending from IPs with no sending history could cause ISPs to reject emails.
* **Contextual data** *(product-specific)*: Personalization data included in the API payload of the campaign call.

**Guardrails:**

* **Throughput:** High throughput campaigns support up to 5000 transactions per second; standard API-triggered campaigns support up to 500 transactions per second.
* **Regions:** Available across all regions except Switzerland.
* **Channels:** Email and push notifications.
* **Personalization in High throughput campaigns:** All personalization must be included in the API payload as contextual data. Profile-based personalization is not supported: if profile variables are used, validation errors occur.
* **Personalization in High throughput channel configurations:** High throughput channel configurations do not support contextual or profile-based personalization. When the High throughput toggle is enabled on a push channel configuration, push App id personalization is not available.
* **Matching resources:** High throughput campaigns, channel configurations, and IP pools can only be used with each other. Standard and High throughput resources cannot be mixed. The type of a channel configuration or an IP pool cannot be changed after creation: a standard resource cannot be converted to High throughput, and vice versa. When you create a High throughput API-triggered email or push campaign, only High throughput channel configurations are available for selection.
* **API endpoint:** High throughput campaigns use a different endpoint than standard API-triggered campaigns.
* **Profiles:** High throughput campaigns do not use Adobe Profiles; messages are delivered whether or not a profile exists. A campaign cannot be used for both profile-enabled and non-profile use cases: if you need both, create two separate campaigns, and ensure the calling system decides which one to trigger based on the context.
* **Feedback and tracking:** Feedback and tracking data are stored in dedicated datasets that are not enabled for profiles, so these events are not stitched to profiles, even if a matching profile exists. AJO Message Feedback Event Dataset - Non Profile is used for both email and push feedback; AJO Email Tracking Experience Event Dataset - Non Profile is used for email tracking only. A dedicated non-profile tracking dataset for push is not yet available.
* **Throughput allocation:** The throughput provisioned under the High throughput add-on is exclusively reserved for High throughput campaigns. There is no sharing of throughput between standard and High throughput API-triggered campaigns.
* **Unsupported features:** Message Export and dynamic subdomains are not supported for High throughput. Personalized PDF attachments are not supported when High throughput traffic is routed through the secondary region.
* **Web push:** High throughput web push campaigns run on shared infrastructure and do not benefit from the dedicated capacity reserved for High throughput mobile push.
* **Push payload size:** The maximum payload size is 5 KB (hard limit).
* **Push denylist behavior:** When a message hits a denylist, delivery feedback is retained but no profile-update feedback is produced, so denylist responses do not trigger profile updates or token invalidation in Adobe Experience Platform.

**Prerequisites and permissions:**

* The High throughput transactional messaging add-on. After purchasing it, contact Adobe Customer Care or your Adobe representative so that the required backend activation can be completed. You only need to do this once, not for each channel configuration.
* Email: a dedicated High throughput IP pool must exist before you create the High throughput email channel configuration that uses it.

**Terminology:**

* Canonical name: High throughput mode — variants: High throughput.
* Canonical name: High throughput campaign — variants: High throughput API-triggered campaign.
* Canonical name: Standard API-triggered campaign — variants: regular API-triggered campaign.
* Canonical name: transactions per second — Acronym: TPS.
* Canonical name: internet service providers — Acronym: ISPs.
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Platform.
* Canonical name: Adobe Journey Optimizer — Acronym: AJO.
* Synonyms: "High throughput campaign" = "High throughput API-triggered campaign"; "standard API-triggered campaign" = "regular API-triggered campaign".
* Do not confuse: "High throughput campaign" ≠ "standard API-triggered campaign"; "personalization in High throughput campaigns" (contextual data in the API payload) ≠ "personalization in High throughput channel configurations" (not supported); "High throughput mobile push" (dedicated capacity) ≠ "High throughput web push" (shared infrastructure); "primary region" ≠ "secondary region"; "AJO Message Feedback Event Dataset - Non Profile" (email and push feedback) ≠ "AJO Email Tracking Experience Event Dataset - Non Profile" (email tracking only).

**FAQ:**

* **When should I choose a High throughput campaign instead of a standard API-triggered campaign?** Choose High throughput if you need throughput >500 TPS, you do not require profile stitching, you can pass all personalization in the API payload, and you want to use the Email or Push channel. Choose standard API-triggered campaigns if you do not have High throughput contracted, your throughput needs are <500 TPS, you require personalization based on Adobe Profiles, you want campaign data stitched to profiles for future targeting, or you want to use another channel than Email or Push.
* **Can I use profile-based personalization in High throughput campaigns?** No. All personalization must be included in the API payload as contextual data; if profile variables are used, validation errors occur.
* **Can I set up High throughput myself?** Yes. Once the prerequisite is met, you set up High throughput yourself in the product UI for both channels: a dedicated High throughput IP pool and a High throughput email channel configuration for email, and a High throughput push channel configuration for push.
* **Do I need to contact Adobe for each channel configuration?** No. You contact Adobe Customer Care or your Adobe representative once, after purchasing the add-on, not for each channel configuration.
* **Can I convert a standard channel configuration or IP pool to High throughput?** No. Their type cannot be changed after creation, in either direction.
* **Why does a High throughput email IP pool need secondary region IPs?** High throughput is built to maintain high availability and performance across two regions: the secondary region IPs are used for failover and are kept warm by routing part of the High throughput traffic through them.

**Related pages:**

* To personalize High throughput content with data from the API payload: [Learn how to personalize content using contextual data](/help/using/campaigns/api-triggered-campaign-content.md)
* For the endpoint used to trigger the campaign: [Execute an API triggered campaign](/help/using/campaigns/trigger-campaigns.md)
* About the unsupported Message Export feature: [Message Export](/help/using/configuration/message-export.md)
* About the unsupported dynamic subdomains feature: [dynamic subdomains](/help/using/email/surface-personalization.md)
* About personalized PDF attachments: [Learn more about personalized PDF attachments](/help/using/email/pdf-attachments.md)
* For other guardrails and limitations: [API triggered campaign guardrails](/help/using/campaigns/api-triggered-campaigns.md)
* About the push App id personalization that is not available with the High throughput toggle: [push App id personalization](/help/using/push/push-configuration.md)

**Personas:**

* **developer:** Can trigger High throughput campaigns through a different endpoint than standard API-triggered campaigns, with all personalization included in the API payload as contextual data. Feedback is stored in AJO Message Feedback Event Dataset - Non Profile, and email tracking in AJO Email Tracking Experience Event Dataset - Non Profile. The page states that if profile variables are used, validation errors will occur. Where: "Guardrails & limitations".

**Onboarding:**

* **Level:** Experienced
* **First minimal step:** After purchasing the High throughput transactional messaging add-on, contact Adobe Customer Care or your Adobe representative so that the required backend activation can be completed.
* **Success check:** When you create a High throughput API-triggered email or push campaign, only High throughput channel configurations are available for selection.
* **Next:** To personalize High throughput content with contextual data included in the API payload: [Learn how to personalize content using contextual data](/help/using/campaigns/api-triggered-campaign-content.md); For details on the endpoint that High throughput campaigns use: [Execute an API triggered campaign](/help/using/campaigns/trigger-campaigns.md)

+++

<!-- ai-section-version: 1 | source-hash: 775d4110 -->
