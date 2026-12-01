---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** Use Adobe Experience Manager Assets (Assets Essentials or Assets as a Cloud Service) in Adobe Journey Optimizer to store, manage, and insert digital assets into your email content.

**Intents:**

* Access Assets Essentials or Assets as a Cloud Service, depending on your contract, from the Assets section of the Journey Optimizer left menu.
* Choose or change the Assets repository used in Journey Optimizer with Select Repository from the Account icon.
* Set up access from Journey Optimizer to an Adobe Experience Manager endpoint that restricts inbound traffic by source IP.
* Create a folder, upload assets with Add Assets, and edit assets with Adobe Photoshop Express through the Edit mode icon.
* Insert an asset into email content from the Asset picker menu in the left pane of the Email Designer by drag and drop.
* Restore broken images in emails when assets have expired.

**Glossary:**

* **Adobe Experience Manager Assets** *(product-specific)*: Natively integrated with Adobe Journey Optimizer, it provides a single, centralized repository of assets that you can use to populate your messages. It offers two asset workspaces: Assets as a Cloud Service and Assets Essentials.
* **Assets as a Cloud Service** *(product-specific)*: Adobe Experience Manager Assets as a Cloud Service, a cloud solution for Digital Asset Management and Dynamic Media operations, including Artificial Intelligence and Machine Learning features.
* **Assets Essentials** *(product-specific)*: Experience Manager Assets Essentials, the Assets as a Cloud Service lightweight solution for unified asset management and collaboration.
* **Content Advisor** *(product-specific)*: An AI-powered, unified interface for discovering and selecting Assets, Content Fragments, and Dynamic Media directly within Journey Optimizer authoring workflows. It is replacing the existing Asset Selector and Content Fragment selector experiences; existing integrations will continue to work during the transition period.
* **Asset TTL** *(product-specific)*: The Time-To-Live of the asset lifecycle policy that applies to assets managed via Adobe Experience Manager and used in Journey Optimizer.

**Guardrails:**

* Allowing access from Journey Optimizer to an IP-restricted repository is currently in Limited Availability. To gain access, contact your Adobe representative.
* Use the region that hosts your Journey Optimizer instance, not the region that hosts your Adobe Experience Manager repository. If the same Adobe Experience Manager endpoint is accessed by Journey Optimizer instances in multiple regions, allowlist every applicable Journey Optimizer regional value.
* Source IP address or range to allowlist per Journey Optimizer region: AUS5 `20.248.239.95`, CAN2 `20.175.143.15`, IND2 `4.213.114.171`, NLD2 `20.103.167.103`, VA7 `20.88.123.53` (regional egress proxy available).
* For the VA6 Journey Optimizer region, `66.117.18.0/24` is a regional Adobe range and the egress proxy is not used. Confirm with Adobe before changing the allowlist.
* For the CHE2 and GBR9 Journey Optimizer regions, the regional value is not currently available. Contact Adobe Customer Care before proceeding.
* Adding an allowlist entry alone does not enable regional egress routing for your IMS organization and sandbox.
* Keep existing allowlist entries until Adobe confirms that all relevant traffic for your organization and sandbox uses the regional egress path.
* Updates in Assets as a Cloud Service do not automatically propagate to live email campaigns. Any changes must be manually re-selected in the Email Designer.
* The asset TTL is managed by Adobe Journey Optimizer backend services and is not currently configurable by customers. The current TTL period is set to 730 days for all Journey Optimizer organizations.
* Republishing requirements apply to all environments (production, stage, development).

**Prerequisites and permissions:**

* Assets Essentials: you must add users to the Assets Essentials Consumer Users or/and Assets Essentials Users Product profiles.
* Assets Essentials: for Journey Optimizer products obtained before January 6, 2022, you must deploy Adobe Experience Manager Assets Essentials for your organization.
* Assets as a Cloud Service: you must add users to Assets Cloud Services.
* You can opt for an Assets Essentials or an Assets as a Cloud Service repository provided you own this solution.

**Applicability:**

* The regional egress values are needed only when all of the following are true: you use an Adobe Experience Manager Assets repository from Journey Optimizer; the Adobe Experience Manager endpoint restricts inbound traffic by source IP through a firewall, web application firewall (WAF), or IP allowlist; and Adobe has enabled the Adobe Experience Manager asset egress route for the relevant IMS organization or sandbox.
* No action is required when the Adobe Experience Manager endpoint is reachable without a source-IP restriction.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Adobe Experience Manager — Acronym: AEM — variants: Experience Manager
* Canonical name: Adobe Experience Manager Assets as a Cloud Service — variants: Assets as a Cloud Service
* Canonical name: Adobe Experience Manager Assets Essentials — variants: Assets Essentials, Experience Manager Assets Essentials
* Canonical name: Time-to-live — Acronym: TTL — variants: Time-To-Live
* Canonical name: web application firewall — Acronym: WAF

**FAQ:**

* **Can I continue using the Assets Essentials bundled repository within Journey Optimizer?** If you are provisioned on Adobe Experience Manager Assets as a Cloud Service, you have access to both the Assets Essentials and the Assets as a Cloud Service repositories if the user has the right permissions. These repositories are separate and not in sync. A user in Journey Optimizer will be able to see both repositories, including other environments that they are entitled to such as Stage and Dev, and should be able to switch between them with the repository selector.
* **How does Assets as a Cloud Service integrate with Journey Optimizer?** Assets as a Cloud Service integrates with Journey Optimizer similarly to Assets Essentials, and a binary copy is generated when modifications are made to assets.
* **Can I use Dynamic Media URLs while authoring emails in Journey Optimizer?** Yes. Paste the Dynamic Media URLs instead of selecting from the Asset Selector.
* **Can a Journey Optimizer user make changes to the Adobe Experience Manager Assets as a Cloud Service repository from the Journey Optimizer interface?** Yes, as long as the user is an entitled Adobe Experience Manager Assets as a Cloud Service standard user and has the Edit permission on the repository.
* **Why do images sometimes fail to load in emails sent from Journey Optimizer?** Assets managed via Adobe Experience Manager and used in Journey Optimizer are subject to an asset lifecycle policy with a TTL. After the TTL period expires, assets may be removed from storage (CDN), which can result in broken images in emails that reference those assets.

**Troubleshooting:**

* **Assets fail to load from an IP-restricted Adobe Experience Manager Assets repository, or a request returns an HTTP 403 response:** Confirm that the allowlisted value matches the Journey Optimizer region, not the Adobe Experience Manager Assets repository region. Confirm that the allowlist rule applies to the exact Adobe Experience Manager Assets host used by the repository. Confirm with Adobe Customer Care that regional egress routing is enabled for the correct IMS organization and sandbox. If assets still fail to load, record the error message, Adobe Experience Manager Assets host name, sandbox name, and the time of the failure, including the time zone, and include these details when submitting a support ticket.
* **Broken images due to asset expiration:** Republish the affected asset in Adobe Experience Manager to make it available again in the CDN. If you are using content fragments or templates that reference expired assets, create a draft or clone of the content fragment, re-add or re-select the asset, and publish the updated content.

**Best practices:**

* To avoid future disruptions from asset expiration, consider periodically reviewing and republishing assets used in active email campaigns, especially assets approaching the TTL expiration period.

**Related pages:**

* To access assets and folders when designing email content: [designing an email content](/help/using/email/get-started-email-design.md)
* To customize assets in email content with the Settings and Styles tabs: [Learn more about components settings](/help/using/email/content-components.md)

**Personas:**

* **marketer:** Can double-click a folder to open it, or create a new folder with Create folder. Can upload a new asset to the folder with Add Assets, then Browse files or Browse folders and Upload. Can edit assets with Adobe Photoshop Express through the Edit mode icon. Can select the Asset picker menu from the left pane of the Email Designer and drag and drop an asset in the email content. Can customize assets, such as adding an external link or a text, using the Settings and Styles tabs. Where: "Browse folders and upload assets".

**Onboarding:**

* **Level:** Beginner
* **First minimal step:** From the Journey Optimizer home page, select the Assets tab under the Content management menu to access Assets Essentials or Assets as a Cloud Service.

+++

<!-- ai-section-version: 1 | source-hash: 05fa3f82 -->
