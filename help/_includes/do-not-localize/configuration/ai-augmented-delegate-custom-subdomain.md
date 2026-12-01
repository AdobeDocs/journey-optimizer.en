---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to set up a custom subdomain in Adobe Journey Optimizer with the Custom delegation method, which lets you take the ownership of your subdomains and have full control over the generated certificates.

**Intents:**

* Set up a custom subdomain from the Administration > Channels > Email settings > Subdomains menu by selecting Set up subdomain and then Custom delegation in the Set up method section.
* Copy the DNS records displayed for the custom subdomain, one by one or by downloading a CSV file, and generate the matching DNS records in your domain hosting solution.
* Generate and download the Certificate Signing Request (CSR), send it to the Certificate Authority (CA), and upload the SSL certificate received to Journey Optimizer.
* Complete the Feedback Loop steps on the Yahoo! Sender Hub website to verify domain ownership with the FBL reporting email address and the One-Time Password (OTP).
* Copy the SSL CDN URL validation record that Adobe generates into your hosting platform and submit the custom subdomain.

**Glossary:**

* **Custom delegation** *(product-specific)*: A subdomain set up method, offered as an alternative to the Fully delegated and CNAME set up methods, that allows you to take the ownership of your subdomains within Journey Optimizer and to have full control over the generated certificates.
* **Certificate Signing Request (CSR):** The request you generate from the form displayed in the SSL Certificate section, download, and send to the Certificate Authority to get your SSL certificate.
* **FBL reporting email address** *(product-specific)*: The Adobe-owned email address listed under Value, which you enter on Yahoo! Sender Hub to verify domain ownership. The One-Time Password that Yahoo! Sender Hub generates is sent to this address.
* **SSL CDN URL validation record** *(product-specific)*: A validation record that Adobe generates and that you copy into your hosting platform before you submit the custom subdomain.

**Guardrails:**

* The same sending domain cannot be used to send out messages from Adobe Journey Optimizer and from another product, such as Adobe Campaign or Adobe Marketo Engage.
* The key length of the CSR can be 2048 or 4096-bit only. The key length cannot be changed after the subdomain is submitted.
* The SSL certificate is uploaded in .pem format with the complete certificate chain.
* When the SSL certificate expiration date is reached, you need to upload a new certificate.
* The OTP is valid only for 24 hours, so make sure you reach out to Adobe as soon as the OTP is generated.
* OTP requests can only be made on weekdays. There is no support on weekends.

**Prerequisites and permissions:**

* The Custom delegation capability is available in Limited Availability. Contact your Adobe representative to gain access.

**Terminology:**

* Canonical name: Certificate Signing Request — Acronym: CSR
* Canonical name: Certificate Authority — Acronym: CA
* Canonical name: One-Time Password — Acronym: OTP
* Canonical name: Subject Alternative Names — Acronym: SANs
* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer

**FAQ:**

* **Can a subdomain currently set up with CNAME be migrated to custom delegation?** Yes. If your subdomain is currently set up with CNAME, you can also migrate it to custom delegation.
* **Do I need to add Subject Alternative Names to the CSR before sending it to the CA?** No. The downloaded CSR already includes both `data.subdomain.com` and `cdn.subdomain.com` as Subject Alternative Names (SANs), so no manual SAN additions are required before submitting to your CA. Once signed, the CA issues a single certificate covering both the Data domain and the CDN subdomain.
* **How do I get the OTP sent by Yahoo! Sender Hub?** The OTP is sent to the Adobe-owned FBL reporting email address. Reach out to the Adobe Deliverability team, who will provide you with this OTP.
* **How long does Adobe take to verify the records after I select Continue?** Adobe verifies that the records are generated without errors on your hosting solution. This process can take up to 2 minutes.
* **Why do I need to upload an SSL certificate and complete the Feedback Loop steps?** Adobe needs to make sure that your DNS is accordingly configured for delivering, rendering and tracking messages.

**Troubleshooting:**

* **Errors occur while trying to submit your custom subdomain:** Check that all DNS records have properly propagated using DNS lookup tools, verify that your certificate meets all technical requirements before uploading, and make sure that your certificate is uploaded in the correct format.

**Examples:**

* If you are delegating `example.adobe.com`, the CSR covers both `data.example.adobe.com` and `cdn.example.adobe.com`.
* A sample of the .pem file format starts with `-----BEGIN CERTIFICATE-----`, followed by the base64 encoded data, and ends with `-----END CERTIFICATE-----`.

**Related pages:**

* For the alternative Fully delegated method: Fully delegated (configuration/about-subdomain-delegation.md)
* For the alternative CNAME set up method: CNAME set up (configuration/about-subdomain-delegation.md)
* To migrate a subdomain currently set up with CNAME to custom delegation: Migrate an email subdomain from CNAME to custom delegation (configuration/custom-subdomain-migration.md)
* For the checks Adobe performs when you submit the subdomain: Delegate a subdomain, section "Submit your subdomain setup" (configuration/delegate-subdomain.md)

**Personas:**

* **admin:** Can generate the Certificate Signing Request (CSR) from the SSL Certificate section, download it and send it to the Certificate Authority (CA). Can upload the SSL certificate to Journey Optimizer in .pem format with the complete certificate chain. The page states that the key length can be 2048 or 4096-bit only and cannot be changed after the subdomain is submitted. Where: "Upload the SSL Certificate".

**Onboarding:**

* **Level:** Experienced
* **First minimal step:** Access the Administration > Channels > Email settings > Subdomains menu and select Set up subdomain.

+++

<!-- ai-section-version: 1 | source-hash: a4c755e7 -->
