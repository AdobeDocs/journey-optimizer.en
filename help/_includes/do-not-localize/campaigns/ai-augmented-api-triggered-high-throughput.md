---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** Activate High throughput mode for API-triggered campaigns to send very large-scale, real-time transactional email and push messages without relying on profiles, and learn how it differs from standard API-triggered campaigns and how to set it up.

**Intents:**

* Decide whether a standard API-triggered campaign or a High throughput campaign fits a use case.
* Complete the one-time backend activation by contacting Adobe Customer Care or your Adobe representative after purchasing the High throughput transactional messaging add-on.
* Create a dedicated High throughput IP pool by selecting the Enable high-throughput option and one or more secondary region IPs.
* Create a High throughput email channel configuration with the Transactional email type, the Create as a High throughput configuration toggle enabled and a High throughput IP pool selected in the IP pool details section.
* Create a High throughput push channel configuration with the Create as a High throughput configuration toggle enabled and the platform(s) and corresponding App id(s) selected.

**Glossary:**

* **High throughput mode** *(product-specific)*: A mode of API-triggered campaigns designed for organizations that need very large-scale, real-time transactional messaging. High throughput campaigns operate independently of Adobe Profiles and require a different configuration model than regular API-triggered campaigns.
* **Dedicated IP pool** *(product-specific)*: The IP pool that High throughput email requires, created with the Enable high-throughput option selected, because High throughput is built to maintain high availability and performance across two regions.
* **Secondary region** *(product-specific)*: When you purchase the High throughput add-on, sending IPs are provisioned in a secondary region, in addition to the IPs allocated to you in your primary region.
* **Failover**: If the primary region becomes unavailable, all High throughput traffic automatically switches to the secondary region, so transactional messages keep being delivered.
* **IP warm-up**: Part of the High throughput traffic is routed through the secondary region on an ongoing basis, which keeps the secondary region IPs warm. Sending from IPs with no sending history could cause internet service providers (ISPs) to reject emails.

**Guardrails:**

* Throughput: High throughput campaigns support up to 5000 transactions per second; standard API-triggered campaigns support up to 500 transactions per second.
* The throughput provisioned under the High throughput add-on is exclusively reserved for High throughput campaigns. There is no sharing of throughput between standard and High throughput API-triggered campaigns.
* High throughput is available across all regions except Switzerland.
* Channels: High throughput campaigns support Email and Push. Standard API-triggered campaigns support Email, Mobile message and Push.
* In High throughput campaigns, all personalization must be included in the API payload as contextual data. Profile-based personalization is not supported: if profile variables are used, validation errors will occur.
* High throughput channel configurations do not support contextual or profile-based personalization.
* High throughput campaigns, channel configurations and IP pools can only be used with each other. Standard and High throughput resources cannot be mixed.
* The type of a channel configuration or an IP pool cannot be changed after creation: a standard resource cannot be converted to High throughput, and vice versa.
* High throughput campaigns use a different API endpoint than standard API-triggered campaigns.
* High throughput campaigns do not use Adobe Profiles. Messages are delivered whether or not a profile exists.
* A campaign cannot be used for both profile-enabled and non-profile use cases. If you need both, create two separate campaigns, and ensure the calling system decides which one to trigger based on the context.
* Feedback and tracking data for High throughput campaigns are stored in dedicated datasets that are not enabled for profiles, so these events are not stitched to profiles, even if a matching profile exists. AJO Message Feedback Event Dataset - Non Profile is used for both email and push feedback. AJO Email Tracking Experience Event Dataset - Non Profile is used for email tracking only.
* A dedicated non-profile tracking dataset for push is not yet available.
* Message Export and dynamic subdomains are not supported for High throughput.
* Personalized PDF attachments are not supported when High throughput traffic is routed through the secondary region.
* High throughput web push campaigns run on shared infrastructure and do not benefit from the dedicated capacity reserved for High throughput mobile push.
* High throughput push notifications: the maximum payload size is 5 KB (hard limit).
* For High throughput push notifications, when a message hits a denylist, delivery feedback is retained but no profile-update feedback is produced: denylist responses do not trigger profile updates or token invalidation in Adobe Experience Platform.
* When the Create as a High throughput configuration toggle is enabled in a push channel configuration, push App id personalization is not available.
* In the IP pool details section of a High throughput email channel configuration, only High throughput IP pools are listed.
* When you create a High throughput API-triggered email or push campaign, only High throughput channel configurations are available for selection.
* Uptime: 99,9% for standard API-triggered campaigns and 99,99% for High throughput campaigns.

**Prerequisites and permissions:**

* The High throughput transactional messaging add-on.
* After purchasing the add-on, contact Adobe Customer Care or your Adobe representative so that the required backend activation can be completed. This is needed once, not for each channel configuration.

**Terminology:**

* Canonical name: High throughput mode — variants: High throughput, High throughput campaigns, High throughput API-triggered campaigns, high-throughput
* Canonical name: Standard API-triggered campaign — variants: standard API-triggered campaigns, regular API-triggered campaigns, Standard API-triggered
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Platform

**FAQ:**

* **When should I choose a High throughput campaign?** When you need throughput above 500 transactions per second, you do not require profile stitching, you can pass all personalization in the API payload, and you want to use the Email or Push channel.
* **When should I choose a standard API-triggered campaign?** When you do not have High throughput contracted, your throughput needs are below 500 transactions per second, you require personalization based on Adobe Profiles, you want campaign data stitched to profiles for future targeting, or you want to use another channel than Email or Push.
* **How else do standard and High throughput campaigns differ?** Standard campaigns are included in the base offering and use the standard entitlement and message packs and standard infrastructure. High throughput campaigns require the High throughput transactional messaging add-on and use separate tiered message volumes and enhanced infrastructure. Both have a health check API.
* **Can I use profile variables to personalize a High throughput campaign?** No. Profile-based personalization is not supported and validation errors will occur. Include all personalization in the API payload as contextual data.
* **Can I convert a standard channel configuration or IP pool to High throughput?** No. Their type cannot be changed after creation.
* **Do I need to contact Adobe for each High throughput channel configuration?** No. The backend activation is needed only once, not for each channel configuration.

**Related pages:**

* To personalize High throughput campaign content with contextual data: [Learn how to personalize content using contextual data](/help/using/campaigns/api-triggered-campaign-content.md)
* For the High throughput API endpoint: [Execute an API triggered campaign](/help/using/campaigns/trigger-campaigns.md)
* Message Export, not supported for High throughput: [Message Export](/help/using/configuration/message-export.md)
* Dynamic subdomains, not supported for High throughput: [dynamic subdomains](/help/using/email/surface-personalization.md)
* Personalized PDF attachments, not supported when High throughput traffic is routed through the secondary region: [Learn more about personalized PDF attachments](/help/using/email/pdf-attachments.md)
* To create the IP pool: [Create IP pools](/help/using/configuration/ip-pools.md)
* To create the email channel configuration: [Set up channel configurations](/help/using/configuration/channel-surfaces.md)
* To create the push channel configuration: [Push notification configuration](/help/using/push/push-configuration.md)

**Personas:**

* **developer:** Can trigger High throughput campaigns through a different API endpoint than standard API-triggered campaigns. Can include all personalization in the API payload as contextual data. Can find email and push feedback data in the AJO Message Feedback Event Dataset - Non Profile. Can find email tracking data in the AJO Email Tracking Experience Event Dataset - Non Profile. The page states that profile-based personalization is not supported, and validation errors will occur if profile variables are used. Where: "Guardrails & limitations".

**Onboarding:**

* **Level:** Experienced
* **First minimal step:** After purchasing the High throughput transactional messaging add-on, contact Adobe Customer Care or your Adobe representative so that the required backend activation can be completed.
* **Success check:** When you create a High throughput API-triggered email or push campaign, only High throughput channel configurations are available for selection.

+++

<!-- ai-section-version: 1 | source-hash: 2cd73288 -->
