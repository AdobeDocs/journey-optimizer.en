---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** The page explains how to migrate an email or landing page subdomain from CNAME delegation to custom delegation in Adobe Journey Optimizer.

**Intents:**

* Migrate a subdomain set up with CNAMEs to the Custom delegation method to meet your company's security policies.
* Start the migration of a subdomain with Migrate now, then confirm with Yes.
* Regenerate the CSR with Regenerate CSR, download it with Download CSR and send it to the Certificate Authority (CA) to get the SSL certificate.
* Delete the existing CNAME entries from your DNS hosting and check the box "I confirm that I have deleted the required records from hosting site".
* Upload the SSL certificate with Upload certificate in the SSL Certificate section and check the box "I confirm that I have uploaded the SSL certificate".
* Create the DNS records listed in the Records to be created section in your hosting platform, then select Submit.

**Glossary:**

* **Custom delegation** *(product-specific)*: The subdomain delegation method that gives you full ownership and control over your subdomains and certificates within Journey Optimizer.
* **Certificate Signing Request (CSR)**: The request you generate and send to the Certificate Authority (CA) to receive the SSL certificate.
* **Pre-migration CSR Generation** *(product-specific)*: The section of a subdomain set up with CNAMEs that you can use to generate the CSR for sending it to the Certificate Authority and have the SSL certificate ready when the migration process starts.
* **Feedback loop steps** *(product-specific)*: The migration steps that verify domain ownership and reporting email address. The process is the same as when setting up a new custom subdomain.

**Guardrails:**

* You can only migrate a subdomain set up with the CNAME method.
* Downtime begins as soon as you enter the migration flow. The subdomain moves to Draft status during the process and is unavailable until setup is complete.
* Ensure that no active channel configurations are using the subdomain: the migration process will interrupt their functionality.
* Ensure that no active campaigns or journeys are using a channel configuration linked to the subdomain, as this may cause delivery disruption.
* The key length of the CSR can be 2048 or 4096-bit only (hard limit). The key length cannot be changed after the subdomain is submitted.
* Upload the SSL certificate in .pem format with the complete certificate chain.
* If all the listed records in the Records to be created section are not created, an error displays when you submit.

**Prerequisites and permissions:**

* Make sure that the Custom delegation method is enabled for your organization. This capability is currently in Limited Availability: contact your Adobe representative to gain access.
* To complete the migration, you need an SSL certificate issued by a Certificate Authority (CA).

**Terminology:**

* Canonical name: Certificate Signing Request — Acronym: CSR
* Canonical name: Certificate Authority — Acronym: CA — variants: certificate authority
* Canonical name: Subject Alternative Names — Acronym: SAN — variants: SANs
* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Custom delegation — variants: Custom delegation method, custom delegation

**FAQ:**

* **Which subdomains can be migrated to custom delegation?** You can only migrate a subdomain set up with the CNAME method.
* **When does downtime begin during the migration?** Downtime begins as soon as you enter the migration flow, and the subdomain is unavailable until setup is complete.
* **Can I reactivate a channel configuration that I deactivated before the migration?** Yes. You can change it back to the active state after the migration workflow is completed.
* **Are manual SAN additions required in the CSR before submitting it to the CA?** No. The downloaded CSR already includes both `data.subdomain.com` and `cdn.subdomain.com` as Subject Alternative Names (SANs).
* **How long do the Adobe checks take after submitting?** After submitting, you must wait until Adobe performs the required checks, which can take up to 3 hours.
* **Do existing channel configurations need changes after the migration?** No. Once the subdomain is active again, no changes are needed to existing channel configurations that use it: they continue to work as before.

**Troubleshooting:**

If errors occur while trying to submit your custom subdomain:

* *Resource could not be validated. The DNS still exists and need to be deleted.*: Make sure to delete all the records from your hosting solution.
* *Resource could not be validated. Please upload your SSL certificate and try again.*: The SSL certificate was not uploaded. Make sure to upload it.
* *The certificate contains unexpected domains in its Subject Alternative Names (SAN).*: Make sure to upload the correct SSL certificate.
* *The certificate is missing the following required domains in its Subject Alternative Names (SAN).*: Make sure to upload the correct SSL certificate.

**Examples:**

* If you are delegating `example.adobe.com`, the downloaded CSR covers both `data.example.adobe.com` and `cdn.example.adobe.com`. Once signed, the CA issues a single certificate covering both the Data domain and the CDN subdomain.
* Sample of the .pem file format for the SSL certificate: `-----BEGIN CERTIFICATE----- MIIDXTCCAkWgAwIBAgIJALc3... (base64 encoded data) -----END CERTIFICATE-----`

**Best practices:**

* It is recommended to perform the pre-migration steps before starting the migration process, in order to have your SSL certificate ready and reduce downtime. The pre-migration steps are optional at this stage but strongly recommended.

**Related pages:**

* For subdomains currently set up with CNAMEs: CNAMEs (configuration/about-subdomain-delegation.md)
* For more on custom subdomains and for the feedback loop steps: Set up a custom subdomain (configuration/delegate-custom-subdomain.md)
* For the CNAME method of subdomain setup: CNAME method (configuration/delegate-subdomain.md)
* For the checks Adobe performs after a subdomain is submitted: Delegate a subdomain (configuration/delegate-subdomain.md)
* For the subdomain delegation methods: Subdomain delegation methods (configuration/about-subdomain-delegation.md)

**Personas:**

* **admin:** Can only migrate a subdomain set up with the CNAME method to the Custom delegation method. Can regenerate the CSR with a key length of 2048 or 4096-bit only. Can upload the SSL certificate in .pem format with the complete certificate chain. The page states that downtime begins as soon as you enter the migration flow. Where: "Guardrails".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Go to Administration > Channels > Email settings > Subdomains, then select a subdomain set up with CNAMEs and open it.
* **Success check:** Once the subdomain is active again, no changes are needed to existing channel configurations that use it.

+++

<!-- ai-section-version: 1 | source-hash: 2aa3c0bf -->
