---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to set up an SMS subdomain, which you need to shorten URLs added to SMS/RCS/MMS messages and which you select when creating an SMS configuration, either by using a subdomain already delegated to Adobe or by configuring a new subdomain with a DNS record.

**Intents:**

* Set up an SMS subdomain from a subdomain that is already delegated to Adobe, by selecting Use delegated subdomain in the Configuration type section.
* Configure a new SMS subdomain by selecting Add your own domain in the Configuration type section, and generate the matching DNS record in your domain-hosting solution.
* Follow the status of a submitted SMS subdomain until it gets the Success status and is ready to be used to create SMS channel configurations.
* Request the undelegation of an SMS subdomain from your Adobe representative.

**Glossary:**

* **SMS subdomain** *(product-specific)*: The subdomain you set up to be able to shorten URLs added to your SMS/RCS/MMS messages. You select it when creating an SMS configuration. SMS subdomains are listed under Administration > Channels > SMS settings > SMS subdomains.
* **Use delegated subdomain** *(product-specific)*: The option of the Configuration type section to use a subdomain that is already delegated to Adobe. You enter the prefix that will display in your SMS URL and select a delegated subdomain from the list.
* **Add your own domain** *(product-specific)*: The option of the Configuration type section to configure a new subdomain. You specify the subdomain to delegate, then the record to be placed in your DNS servers displays: you copy this record, or download a CSV file, to generate the matching DNS record in your domain-hosting solution. A new SMS subdomain always points to a CNAME record.
* **Processing** *(product-specific)*: The status a subdomain displays with in the list once it is submitted.
* **Success** *(product-specific)*: The status a subdomain gets once the checks performed by Adobe are successful. The subdomain is then ready to be used to create SMS channel configurations.
* **Failed** *(product-specific)*: For a new SMS subdomain, the status the subdomain is marked with if you fail to create the validation record on your hosting solution.

**Guardrails:**

* SMS subdomain configuration is shared between all environments. Any modification to an SMS subdomain also impacts other production sandboxes.
* In the prefix that will display in your SMS URL, only alpha-numeric characters and hyphens are allowed.
* Do not use `cdn` or `data` prefixes, as these are reserved for internal use. Other restricted or reserved prefixes such as `dmarc` or `spf` should also be avoided.
* With Use delegated subdomain, you cannot select a subdomain that is already used as an SMS subdomain.
* With Use delegated subdomain, if you select a domain that was delegated to Adobe using the CNAME method, you must create the DNS record on your hosting platform. To generate the DNS record, the process is the same as when you configure a new SMS subdomain.
* With Add your own domain, you cannot use an existing SMS subdomain.
* With Add your own domain, capital letters are not allowed in subdomains.
* With Add your own domain, delegating an invalid subdomain to Adobe is not allowed. Make sure you enter a valid subdomain which is owned by your organization.
* Before using a subdomain to send messages, you must wait until Adobe performs the required checks, which can take up to 4 hours.
* Currently, the Journey Optimizer user interface does not support the deletion or undelegation of SMS subdomains once they have been set up.
* When you undelegate an SMS subdomain that points to a CNAME record, you can delete the CNAME DNS record that you created for the SMS subdomain from your hosting solution, but do not delete the original email subdomain if any.

**Prerequisites and permissions:**

* To access and edit SMS subdomains, you must have the Manage SMS Subdomains permission on the production sandbox.

**Terminology:**

* Canonical name: Mobile message — variants: SMS

**FAQ:**

* **Can I use a subdomain that is already delegated to Adobe?** Yes. Select Use delegated subdomain in the Configuration type section, enter the prefix and select a delegated subdomain from the list. You can also configure a new subdomain with Add your own domain.
* **How long does it take before I can use a new SMS subdomain?** You must wait until Adobe performs the required checks, which can take up to 4 hours. Once the checks are successful, the subdomain gets the Success status.
* **When is a new SMS subdomain marked as Failed?** A new SMS subdomain is marked as Failed if you fail to create the validation record on your hosting solution.
* **Does a modification to an SMS subdomain impact other production sandboxes?** Yes. SMS subdomain configuration is shared between all environments, so any modification also impacts other production sandboxes.
* **When does an SMS subdomain point to a CNAME record?** When it is an existing subdomain delegated to Adobe using the CNAME method, or a new SMS subdomain that you configured.
* **How do I undelegate an SMS subdomain?** Reach out to your Adobe representative with the subdomain you want to undelegate. If the SMS subdomain points to a CNAME record, you can delete the CNAME DNS record that you created for it from your hosting solution. After your request is handled by Adobe, the undelegated domain is no longer displayed on the subdomain inventory page.

**Examples:**

* With Add your own domain, a valid subdomain owned by your organization: marketing.yourcompany.com.
* Multi-level subdomains (of the same parent domain) are supported with Add your own domain, for example sms.marketing.yourcompany.com.

**Best practices:**

* As a best practice, maintain a tidy environment by only creating necessary components and configurations. When testing features within Journey Optimizer, it may be necessary to create an SMS subdomain, which can lead to cluttered environments with unnecessary configurations.
* In situations where there is a business impact, contact your Adobe representative, who may be able to assist with the removal or undelegation of the SMS subdomain.
* If further assistance is required, reach out to Adobe for guidance on managing your instance effectively.

**Related pages:**

* To select the subdomain when creating an SMS configuration: creating an SMS configuration (mobile/mobile-configuration.md)
* To learn more about delegating subdomains to Adobe and about subdomain statuses: Delegate a subdomain (configuration/delegate-subdomain.md)
* For a domain delegated to Adobe with CNAMEs: CNAME method (configuration/delegate-subdomain.md)
* To learn more about permissions: Permission levels (administration/high-low-permissions.md)

**Personas:**

* **admin:** Can set up the subdomain to select when creating an SMS configuration, using a subdomain already delegated to Adobe or configuring another subdomain. Can access and edit SMS subdomains only with the Manage SMS Subdomains permission on the production sandbox. The page states that any modification to an SMS subdomain also impacts other production sandboxes. Where: "Get started with SMS subdomains".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Browse to the Administration > Channels menu, and select SMS settings > SMS subdomains.
* **Success check:** Once the checks are successful, the subdomain gets the Success status. It is ready to be used to create SMS channel configurations.
* **Next:** To select the subdomain you set up when creating an SMS configuration: creating an SMS configuration (mobile/mobile-configuration.md)

+++

<!-- ai-section-version: 1 | source-hash: 2fd16e12 -->
