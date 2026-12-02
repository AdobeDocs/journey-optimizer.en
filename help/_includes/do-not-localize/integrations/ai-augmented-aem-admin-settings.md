---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** Administrators configure an Adobe Experience Manager repository per sandbox in the AEM Integration menu, with author-only or publish access, a custom domain and authentication, so that Content Fragments can be used in journeys and campaigns.

**Intents:**

* Create a repository configuration from Administration > Channels > AEM Integration with Create configuration.
* Configure an Adobe Experience Manager Managed Services repository by entering a repository hostname ending with `adobecqms.net` in the AMS repository hostname field.
* Choose Author only setup or Publish instance setup for the repository.
* Set up an authenticated publish instance by enabling Send token to publish instance and pasting a valid Service Credential JSON, and optionally provide a custom domain if your organization cannot reach the default AEM publish host (`publish-XX-XX.adobeaemcloud.com`) to fetch content.
* Confirm that the integration works by selecting a test Content Fragment in the Content Advisor window, then saving the configuration.
* Edit or disable a repository integration by accessing the previously created configuration from the AEM Integration menu.

**Glossary:**

* **AEM Integration** *(product-specific)*: The menu under Administration > Channels where administrators create repository configurations.
* **Author only setup** *(product-specific)*: The setup in which Journey Optimizer reads Content Fragments from the Adobe Experience Manager author environment only.
* **Publish instance setup** *(product-specific)*: The setup that turns on publish instance settings.
* **Send token to publish instance** *(product-specific)*: The setting that, when enabled, includes service credentials with requests to the publish instance.

**Guardrails:**

* Journey Optimizer stores one integration per organization, sandbox, and Adobe Experience Manager repository. Saving a new integration for that same combination replaces the previous settings, and only the latest configuration is kept.
* For Adobe Experience Manager as a Cloud Service, saving a new configuration for the same organization, sandbox, and repository replaces the default configuration, which is the publish repository.
* With Author only setup, replication from author to publish and live publish updates are not supported.

**Applicability:**

* Repository integrations saved in AEM Integration apply to their own sandbox and do not apply across sandboxes.

**Terminology:**

* Canonical name: Adobe Experience Manager — Acronym: AEM — variants: Experience Manager
* Canonical name: Adobe Experience Manager Managed Service — variants: Adobe Experience Manager Managed Services

**FAQ:**

* **Where are Content Fragments read from by default?** From the Adobe Experience Manager publish repository. Administrators can switch to author-only or adjust publish access in the AEM Integration menu.
* **What do I do if my publish instance is authenticated?** Select Publish instance setup, enable Send token to publish instance, and paste a valid Service Credential JSON for authentication.
* **Do I have to change the publish instance settings for an Adobe Experience Manager as a Cloud Service repository?** No. By default, every Adobe Experience Manager as a Cloud Service repository is configured to use the publish instance, and you can continue to the Content Fragment test step without changing these settings. Follow the Publish instance setup steps only if your publish instance is authenticated or you must use a custom publish domain.
* **What happens when I save with a test Content Fragment selected?** Validation runs automatically. If validation fails, an error list is displayed so you can fix the configuration.
* **How is the saved configuration used?** Journey Optimizer stores it for that repository in the current sandbox. You can then use that repository and its settings when browsing and selecting content in the Content Advisor selector.

**Related pages:**

* For authoring and selection tasks in Journey Optimizer once the repository is configured: [Work with Experience Manager Content Fragments](/help/using/integrations/aem-fragments.md)

**Personas:**

* **admin:** Can create a repository configuration per sandbox from Administration > Channels > AEM Integration with Create configuration. Can choose Author only setup or Publish instance setup for the repository. Can enable Send token to publish instance and paste a valid Service Credential JSON for authentication. Can optionally provide a custom domain if the organization cannot reach the default AEM publish host to fetch content. The page states that Journey Optimizer stores one integration per organization, sandbox, and Adobe Experience Manager repository, and only the latest configuration is kept. Where: "Configure repositories".

**Onboarding:**

* **Level:** Experienced
* **First minimal step:** Access Administration > Channels > AEM Integration and select Create configuration.
* **Success check:** When you save this configuration, Journey Optimizer stores it for that repository in the current sandbox. You can then use that repository and its settings when browsing and selecting content in the Content Advisor selector.
* **Next:** When the repository is configured, for authoring and selection tasks in Journey Optimizer: [Work with Experience Manager Content Fragments](/help/using/integrations/aem-fragments.md)

+++

<!-- ai-section-version: 1 | source-hash: 362ccba0 -->
