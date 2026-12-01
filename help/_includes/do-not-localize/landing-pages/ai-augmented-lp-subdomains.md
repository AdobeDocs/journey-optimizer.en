---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to set up the subdomains used for your landing pages in Journey Optimizer, by using a subdomain already delegated to Adobe or by configuring a new one, and how to migrate a landing page subdomain to Cloudflare or undelegate it.

**Intents:**

* Use a subdomain that is already delegated to Adobe as a landing page subdomain, by selecting Use delegated domain from the Configuration type section.
* Configure a new landing page subdomain by selecting Add your own domain from the Configuration type section and generating the matching DNS record in your domain-hosting solution.
* Follow the status of a landing page subdomain until it gets the Success status and is ready to be used to create landing page presets.
* Request the migration of a landing page subdomain to Cloudflare and, for a subdomain delegated using the CNAME method, create or update the DNS records that Adobe provides on your hosting platform.
* Undelegate a landing page subdomain.

**Glossary:**

* **Landing page subdomain** *(product-specific)*: A subdomain that defines your landing page URLs. You need it to create landing page presets.
* **Prefix** *(product-specific)*: The text that displays in your landing page URL, entered when you use a subdomain already delegated to Adobe.
* **Processing** *(product-specific)*: The status of a landing page subdomain once it is submitted, while Adobe performs the required checks.
* **Success** *(product-specific)*: The status a landing page subdomain gets once the checks are successful. The subdomain is then ready to be used to create landing page presets.
* **Cloudflare**: Provides edge caching and security, for faster page delivery and improved resilience against high-volume traffic and DDoS attacks.
* **Allowed IPs**: Once a landing page subdomain is delegated, managing allowed IPs lets you enforce that all inbound traffic to that subdomain flows exclusively through your Web Application Firewall.

**Guardrails:**

* For the prefix of a subdomain already delegated to Adobe, only alphanumeric characters and hyphens are allowed.
* Do not use `cdn` or `data` prefixes, as these are reserved for internal use. Other restricted or reserved prefixes such as `dmarc` or `spf` should also be avoided.
* When you use a subdomain already delegated to Adobe, you cannot select a subdomain that is already used as a landing page subdomain.
* When you configure a new subdomain, you cannot use an existing landing page subdomain.
* You cannot use multiple delegated subdomains of the same parent domain for your landing pages. Multi-level subdomains are supported for landing pages.
* Capital letters are not allowed in subdomains when you configure a new landing page subdomain.
* Delegating an invalid subdomain to Adobe is not allowed. Make sure you enter a valid subdomain which is owned by your organization.
* By default, Journey Optimizer allows you to delegate a maximum of 10 subdomains in total (default), combining email, landing page, and web channels. Depending on your license contract, you may be able to delegate up to 3000 subdomains.
* After a landing page subdomain is submitted, the checks performed by Adobe can take up to 4 hours.

**Prerequisites and permissions:**

* To access and edit landing page subdomains, you must have the Manage Landing Page Subdomains permission on the production sandbox, because landing page subdomain configuration is common to all environments.
* To use an existing subdomain, the subdomain must already be delegated to Adobe.
* If you select a domain that was delegated to Adobe using the CNAME method, you must create the DNS record on your hosting platform, with the same process as when you configure a new landing page subdomain.
* The migration to Cloudflare is required to use public landing pages, which are available in Limited Availability. Contact your Adobe representative to request access.
* Before you undelegate a landing page subdomain, unpublish all the landing pages associated with the subdomain.

**Applicability:**

* Managing allowed IPs is currently not supported for subdomains used for public landing pages.
* The steps to complete the Cloudflare migration by creating or updating DNS records only apply to subdomains delegated using the CNAME method.

**Terminology:**

* Canonical name: Use an existing subdomain — variants: Use delegated domain, subdomain already delegated to Adobe
* Canonical name: Configure a new subdomain — variants: Add your own domain
* Do not confuse: "subdomains fully delegated to Adobe" ≠ "subdomains delegated using the CNAME method". For the Cloudflare migration of a fully delegated subdomain, Adobe performs the migration with no other action on your side; for a subdomain delegated using the CNAME method, Adobe prepares the migration and provides DNS records that you must create or update on your hosting platform.

**FAQ:**

* **Can I use a subdomain that is already delegated to Adobe for my landing pages?** Yes. Select Use delegated domain from the Configuration type section, enter the prefix and select a delegated subdomain from the list.
* **When can I use a new landing page subdomain?** You must wait until Adobe performs the required checks, which can take up to 4 hours. Once the checks are successful, the subdomain gets the Success status.
* **Can I use two delegated subdomains of the same parent domain for my landing pages?** No. You can use a subdomain of the subdomain already used for your landing pages, because multi-level subdomains are supported, or a different parent domain.
* **Does a change to a landing page subdomain affect the production sandboxes?** Yes. Any modification to a landing page subdomain also impacts the production sandboxes.
* **How do I request the migration of my landing page subdomains to Cloudflare?** Contact your Adobe representative.
* **How do I undelegate a landing page subdomain?** Unpublish all the landing pages associated with the subdomain, optionally delete the CNAME DNS record you created for it if it points to a CNAME record, then reach out to your Adobe representative with the subdomain you want to undelegate.

**Troubleshooting:**

* **Failed status on a new landing page subdomain:** The subdomain is marked as Failed if you fail to create the validation record on your hosting solution.

**Examples:**

* If 'marketing1.yourcompany.com' is already delegated to Adobe for your landing pages, you will not be able to use 'marketing2.yourcompany.com', but you may use a subdomain of 'marketing1.yourcompany.com' such as 'email.marketing1.yourcompany.com'.
* A multi-level subdomain for landing pages: 'email.marketing.yourcompany.com'. A valid subdomain owned by your organization: marketing.yourcompany.com.
* For the Cloudflare migration of a subdomain delegated using the CNAME method, Adobe provides two CNAME records for each subdomain: host `_acme-challenge.<hostname>` with value `cf-validation.<hostname>.cname.cjm.adobe.com`, and host `<hostname>` with a value provided by Adobe, where `<hostname>` is your landing page subdomain.

**Related pages:**

* To create landing page presets once a subdomain is set up: create landing page presets (landing-pages/lp-presets.md)
* To restrict inbound traffic to a delegated landing page subdomain: Learn how to manage allowed IPs (configuration/waf-ip-allowlist.md)
* For public landing pages, which require the Cloudflare migration: public landing pages (landing-pages/lp-anonymous.md)
* To learn more about delegating subdomains to Adobe: Delegate a subdomain (configuration/delegate-subdomain.md)
* For the CNAME method of subdomain delegation: CNAME method (configuration/delegate-subdomain.md)
* For more on subdomain statuses: Delegate a subdomain, Access delegated subdomains (configuration/delegate-subdomain.md)
* To learn more about the number of subdomains you can delegate: Delegate a subdomain, Guardrails (configuration/delegate-subdomain.md)
* To unpublish the landing pages associated with a subdomain before undelegating it: Create a landing page (landing-pages/create-lp.md)

**Personas:**

* **admin:** Can set up a landing page subdomain with the Use delegated domain or Add your own domain configuration type. The page states that accessing and editing landing page subdomains requires the Manage Landing Page Subdomains permission on the production sandbox. Where: "Get started with landing page subdomains".

**Onboarding:**

* **Level:** Experienced
* **First minimal step:** Access the Administration > Channels menu, then select Landing page settings > Landing page subdomains.
* **Success check:** Once the checks are successful, the subdomain gets the Success status and is ready to be used to create landing page presets.
* **Next:** To create landing page presets once a landing page subdomain is set up: create landing page presets (landing-pages/lp-presets.md)

+++

<!-- ai-section-version: 1 | source-hash: 3e9fea54 -->
