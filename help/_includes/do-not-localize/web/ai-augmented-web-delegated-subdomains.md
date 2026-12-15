---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to set up the web subdomain used to publish content coming from the Adobe Experience Manager Assets library in web experiences, either by using a subdomain already delegated to Adobe or by configuring a new subdomain.

**Intents:**

* Access the web subdomains list from Administration > Channels > Web settings > Web subdomains and filter it on the user who delegated each subdomain or on the delegation status (Draft, Processing, Success or Failed).
* Change the default web subdomain by selecting Set as default from the More actions button next to the desired subdomain.
* Set up a web subdomain from a subdomain already delegated to Adobe with the Use delegated subdomain option of the Configuration type section.
* Configure a new web subdomain with Add your own domain in the Configuration type section, then copy the DNS record or download a CSV file to generate the matching DNS record in your domain-hosting solution.
* Undelegate a web subdomain by reaching out to your Adobe representative with the subdomain you want to undelegate.

**Glossary:**

* **Web subdomain** *(product-specific)*: The subdomain that must be set up to publish content coming from the Adobe Experience Manager Assets library when you add this content to web experiences.
* **Default subdomain** *(product-specific)*: The web subdomain that is currently used as default; the Default badge is displayed next to it in the web subdomains list.
* **Use delegated subdomain** *(product-specific)*: The option of the Configuration type section that lets you choose a subdomain already delegated to Adobe from a list.
* **Add your own domain** *(product-specific)*: The Configuration type section entry used to specify a new subdomain to delegate.
* **Processing** *(product-specific)*: The status a new subdomain displays with in the list once its delegation has been submitted, while Adobe performs the required checks.
* **Success** *(product-specific)*: The status a subdomain gets when it is ready to be used. For a new subdomain, it is set once the checks are successful, and the subdomain is ready to be used to create web channel configurations.

**Guardrails:**

* Web subdomain configuration is common to all environments: any modification to a web subdomain will also impact the production sandboxes.
* You can create several web subdomains, but only the default subdomain will be used. You can change the default web subdomain, but only one can be used at a time.
* By default, Journey Optimizer allows you to delegate up to 10 subdomains in total, combining email, landing page, and web channels (default). Depending on your license contract, you may be able to delegate up to 3000 subdomains; reach out to your Adobe contact to learn more about the number of subdomains you are entitled to.
* You cannot select a subdomain that is already used as web subdomain when you use a delegated subdomain, and you cannot use an existing web subdomain when you add your own domain.
* When you use a delegated subdomain, the prefix that will display in your web URL is automatically added and you cannot change it.
* Capital letters are not allowed in subdomains.
* Delegating an invalid subdomain to Adobe is not allowed. Make sure you enter a valid subdomain which is owned by your organization.
* Before being able to use a new subdomain to send web messages, you must wait until Adobe performs the required checks, which can take up to 4 hours.

**Prerequisites and permissions:**

* To access and edit web subdomains, you must have the Manage Web Subdomains permission on the production sandbox.

**Terminology:**

* Canonical name: Adobe Experience Manager — Acronym: AEM

**FAQ:**

* **Which permission do I need to access and edit web subdomains?** You must have the Manage Web Subdomains permission on the production sandbox.
* **How many subdomains can I delegate?** By default, up to 10 subdomains in total, combining email, landing page, and web channels. Depending on your license contract, you may be able to delegate up to 3000 subdomains.
* **Can I use several web subdomains?** You can create several web subdomains, but only the default subdomain will be used, and only one can be used at a time.
* **What does a new web subdomain point to?** When you configure a new web subdomain, it always points to a CNAME record.
* **How long does it take before a new web subdomain can be used?** You must wait until Adobe performs the required checks, which can take up to 4 hours. Once the checks are successful, the subdomain gets the Success status.
* **How do I undelegate a web subdomain?** Reach out to your Adobe representative with the subdomain you want to undelegate. After your request is handled by Adobe, the undelegated domain is no longer displayed on the subdomain inventory page.

**Troubleshooting:**

* **Failed status (new subdomain):** The subdomain is marked as Failed if you fail to create the validation record on your hosting solution.
* **Failed status (delegated subdomain setup):** In very rare occasions, a subdomain setup could fail. You can delete the Failed subdomain to clean up the list using the Delete button from the More actions icon.

**Examples:**

* A valid subdomain owned by your organization: marketing.yourcompany.com.
* Multi-level subdomains (of the same parent domain) are supported, for example web.marketing.yourcompany.com.

**Related pages:**

* For content coming from the Adobe Experience Manager Assets library: [Adobe Experience Manager Assets](/help/using/integrations/assets.md)
* To learn more about delegating subdomains to Adobe and about subdomain statuses: [Delegate a subdomain](/help/using/configuration/delegate-subdomain.md)

**Personas:**

* **admin:** Can access the web subdomains from Administration > Channels > Web settings > Web subdomains. Can filter the list on the user who delegated each subdomain or on the delegation status. Can change the default web subdomain by selecting Set as default from the More actions button next to the desired subdomain. The page states that the Manage Web Subdomains permission on the production sandbox is required to access and edit web subdomains. Where: "Access and manage web subdomains".

**Onboarding:**

* **Level:** Experienced
* **First minimal step:** Browse to the Administration > Channels menu, then select Web settings > Web subdomains.
* **Success check:** The subdomain gets the Success status. It is ready to be used for your web experiences.

+++

<!-- ai-section-version: 1 | source-hash: e1b6f1c5 -->
