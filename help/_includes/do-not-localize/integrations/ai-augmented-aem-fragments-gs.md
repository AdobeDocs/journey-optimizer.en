---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** Integrating Adobe Experience Manager as a Cloud Service and Adobe Experience Manager Managed Service with Adobe Journey Optimizer lets you use AEM Content Fragments in journeys and campaigns, and the Content Fragment lifecycle across the Author tier and the Publish tier determines which fragments are available in Journey Optimizer.

**Intents:**

* Use AEM Content Fragments in journeys and campaigns by integrating Adobe Experience Manager as a Cloud Service or Adobe Experience Manager Managed Service with Adobe Journey Optimizer.
* Set up an Adobe Experience Manager Managed Service integration: contact your Adobe Managed Services representative for instance setup, then configure Adobe Experience Manager repository access to add your Managed Services repository.
* Understand which Content Fragments Journey Optimizer surfaces, based on their lifecycle stage.
* Make changes made to a Content Fragment after publication available in Journey Optimizer by republishing the Content Fragment.

**Glossary:**

* **Author tier** *(product-specific)*: The Adobe Experience Manager tier on which content is created and managed.
* **Publish tier** *(product-specific)*: The Adobe Experience Manager tier on which a copy of a Content Fragment is created when the Content Fragment is published, exposed through a public, unauthenticated endpoint.

**Guardrails:**

* Journey Optimizer surfaces only Published or Modified Content Fragments and always uses the latest published version.
* Any changes made to a Content Fragment after publication are not reflected in Journey Optimizer until the Content Fragment is republished.
* For Adobe Experience Manager as a Cloud Service, Journey Optimizer supports integration with both the Author tier and the Publish tier.
* For Adobe Experience Manager Managed Service, the integration supports the Author and Publish tiers on AEM Long Term Support (LTS) SP2.
* For Adobe Experience Manager Managed Service, real-time updates from Adobe Experience Manager are not available in this release.

**Prerequisites and permissions:**

* For Healthcare customers, the integration is enabled only upon licensing the Journey Optimizer Healthcare Shield and Adobe Experience Manager Enhanced Security add-on offerings.

**Applicability:**

* Content Fragment statuses such as New, Draft, Published, Modified, or Unpublished: apply only on the Author tier, where they support content creation and review.

**Terminology:**

* Canonical name: Adobe Experience Manager — Acronym: AEM — variants: Experience Manager
* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: AEM Long Term Support — Acronym: LTS
* Canonical name: AEM Content Fragments — variants: Content Fragments, Content Fragment, Adobe Experience Manager content fragments, fragments

**FAQ:**

* **Which Adobe Experience Manager services can be integrated with Adobe Journey Optimizer to use AEM Content Fragments?** Adobe Experience Manager as a Cloud Service and Adobe Experience Manager Managed Service.
* **Which Content Fragments does Journey Optimizer surface?** Journey Optimizer surfaces only Published or Modified Content Fragments and always uses the latest published version.
* **Are changes made to a Content Fragment after publication reflected in Journey Optimizer?** Not until the Content Fragment is republished.
* **Are real-time updates from Adobe Experience Manager available for Adobe Experience Manager Managed Service?** No, real-time updates from Adobe Experience Manager are not available in this release.
* **How do I add my Managed Services repository?** Contact your Adobe Managed Services representative for instance setup, then configure Adobe Experience Manager repository access.
* **Is the integration available for Healthcare customers?** For Healthcare customers, the integration is enabled only upon licensing the Journey Optimizer Healthcare Shield and Adobe Experience Manager Enhanced Security add-on offerings.

**Related pages:**

* To add your Managed Services repository: [configure Adobe Experience Manager repository access](/help/using/integrations/aem-admin-settings.md)

**Personas:**

* **marketer:** Can use AEM Content Fragments in journeys and campaigns by integrating Adobe Experience Manager as a Cloud Service or Adobe Experience Manager Managed Service with Adobe Journey Optimizer. The page states that Journey Optimizer surfaces only Published or Modified Content Fragments and always uses the latest published version. Where: "FAQ".

**Onboarding:**

* **Level:** Beginner
* **First minimal step:** For Adobe Experience Manager Managed Service, contact your Adobe Managed Services representative for instance setup.
* **Next:** To add your Managed Services repository after the instance setup by your Adobe Managed Services representative: [configure Adobe Experience Manager repository access](/help/using/integrations/aem-admin-settings.md)

+++

<!-- ai-section-version: 1 | source-hash: a3552160 -->
