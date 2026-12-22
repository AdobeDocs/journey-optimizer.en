---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to delegate email sending subdomains to Adobe in Adobe Journey Optimizer, using full delegation or a CNAME setup, and how to access, validate and undelegate them.

**Intents:**

* Fully delegate a subdomain to Adobe from the Set up subdomain flow, with the Fully delegated set up method.
* Set up a subdomain with CNAMEs that point to Adobe-specific records, including the SSL CDN URL validation record step.
* Save a subdomain setup with Save as draft and resume the delegation later by opening the subdomain from the subdomains list.
* Follow the delegation status of each subdomain (Draft, Processing, Success, Failed) and open a subdomain with the Success status to see its details.
* Add a Google site verification TXT record to a delegated subdomain with the Success status.
* Perform the steps required in Journey Optimizer before contacting your Adobe representative to undelegate a subdomain.

**Glossary:**

* **Domain name delegation:** A method that allows the owner of a domain name (a DNS zone) to delegate a subdivision of it (a DNS zone under it, which can be called a sub-zone) to another entity.
* **CNAME setup** *(product-specific)*: A subdomain setup that uses CNAMEs to point to Adobe-specific records. With this setup, both you and Adobe share responsibility for maintaining DNS, and you maintain and manage DNS records on your own.
* **Draft** *(product-specific)*: Subdomain delegation status: the subdomain delegation has been saved as a draft.
* **Processing** *(product-specific)*: Subdomain delegation status: the subdomain is going through several configuration checks before it can be used.
* **Success** *(product-specific)*: Subdomain delegation status: the subdomain has gone through the checks successfully and can be used to deliver messages.
* **Failed** *(product-specific)*: Subdomain delegation status: one or several checks have failed after the subdomain delegation was submitted.
* **Pre-validate:** The first subdomain validation check, in which Adobe checks whether the subdomain has been delegated to Adobe DNS (NS record, SOA record, Zone setup, ownership record).
* **MX record:** Mail server record that processes inbound emails sent to the subdomain.
* **SPF record:** Lists the mail servers' IPs that can send emails from the subdomain.
* **DKIM record:** Uses public-private key encryption to authenticate the message to avoid spoofing.
* **A record:** Default IP mapping.
* **CNAME record:** A type of DNS record that maps an alias name to a true or canonical domain name.
* **Tracking and mirror domain:** The domain created for tracking and mirror URLs during subdomain validation. It is secured by installing the SSL certificate.
* **CDN domain:** The domain created for the subdomain during subdomain validation. Adobe creates the CDN certificate for the CDN domain and attaches the certificate to it.
* **Forward DNS:** Created by Adobe if the subdomain is the first one that you delegate. It is required to create PTR records, one for each of your IPs.
* **PTR record:** Also known as reverse DNS record. It is required by the ISPs so that they do not mark the emails as spam.
* **Shared multi-SAN SSL certificate:** The SSL certificate that Adobe uses for delegated subdomains.

**Guardrails:**

* By default, Journey Optimizer allows you to delegate a maximum of 10 subdomains (default), combining email, landing page and web channels. Depending on your license contract, you may be able to delegate up to 3000 subdomains. Reach out to your Adobe contact to learn more about the number of subdomains you are entitled to.
* Parallel submission of subdomains is not supported. If you try to submit a subdomain for delegation when another one is in the Processing status, you get an error message.
* Delegating an invalid subdomain to Adobe is not allowed. Make sure you enter a valid subdomain which is owned by your organization, such as marketing.yourcompany.com.
* You cannot delegate a root-level domain. Delegate a subdomain instead, such as marketing.yourcompany.com.
* You cannot use the same sending domain to send out messages from Adobe Journey Optimizer and from another product, such as Adobe Campaign or Adobe Marketo Engage.
* Delegating both a parent and a subdomain is not supported. For example, if you delegated subdomain.domain.com, you cannot delegate email.subdomain.domain.com, and if you delegated email.subdomain.domain.com, you cannot delegate subdomain.domain.com.
* Subdomain configuration is common to all environments: any modification to a subdomain also impacts the production sandboxes.
* Adobe will not be able to assist in changing, maintaining or managing DNS for a subdomain configured through the CNAME method.
* You can only undelegate subdomains with the Success status. Subdomains with the Draft and Failed statuses can be deleted from the user interface.
* After a subdomain is undelegated, you cannot reactivate the channel configurations which were using that subdomain.
* After a subdomain is undelegated, you cannot delegate the same subdomain again through the user interface. To do so, reach out to your Adobe representative.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Mail eXchange record — Acronym: MX — variants: MX record
* Canonical name: Sender Policy Framework record — Acronym: SPF — variants: SPF record
* Canonical name: DomainKeys Identified Mail standard record — Acronym: DKIM — variants: DKIM record
* Canonical name: Canonical Name record — Acronym: CNAME — variants: CNAME record, CNAMEs
* Canonical name: CNAME setup — variants: CNAME method
* Canonical name: Subject Alternative Name — Acronym: SAN
* Canonical name: Certificate Authority Authorization — Acronym: CAA — variants: CAA records
* Canonical name: PTR record — variants: reverse DNS record
* Canonical name: Full subdomain delegation — variants: Fully delegated, full delegation
* Canonical name: Undelegate a subdomain — variants: undelegate

**FAQ:**

* **Which subdomain configuration method is recommended?** The full subdomain delegation is the recommended method. The CNAME method is recommended if your organization's policies restrict the full subdomain delegation method.
* **How long do the checks take after I submit a subdomain?** The checks and actions performed by Adobe can take up to 3 hours. Once they are successful, the subdomain gets the Success status and is ready to be used to deliver messages.
* **How long does Adobe take to verify the records when I set up a subdomain with CNAMEs?** After you select Continue, Adobe verifies that the records are generated without errors on your hosting solution. This process can take up to 2 minutes.
* **Can I submit a subdomain while another subdomain is in the Processing status?** No. Parallel submission of subdomains is not supported, and you get an error message.
* **What happens if I do not add values in the DMARC record section?** If you do not add any values, the default values are used.
* **How do I undelegate a subdomain?** Contact your Adobe representative, after you perform several steps in Journey Optimizer, such as deactivating the channel configurations associated with the subdomain and stopping the active campaigns and journeys associated with the subdomains.
* **Is an undelegated subdomain still listed?** No. After your request is handled by Adobe, the undelegated domain is no longer displayed on the subdomain inventory page.

**Troubleshooting:**

* **Delegation fails because a subdomain zone exists:** An existing subdomain zone causes the delegation to fail. Before submitting, make sure no separate DNS zone or SOA record exists for the subdomain in any DNS hosting provider. If one exists, remove the subdomain zone in your DNS hosting solution, configure NS records at the parent domain level pointing to Adobe's nameservers, and make sure these NS records resolve through all public DNS providers, including Google resolvers.
* **Pre-validation step fails:** An error is returned along with the corresponding reason.
* **CDNProvisioningStep fails:** A CAA or DNS validation issue on any domain included in the shared multi-SAN SSL certificate can fail the entire CDNProvisioningStep, even if the new subdomain's DNS is correct. Before delegating, check all subdomains sharing the certificate: required DNS validation records must be correct and available, and CAA records, if present, must allow issuance by Adobe's certificate authority.
* **Subdomain marked as Failed:** The subdomain is marked as Failed if you fail to create the validation record on your hosting solution.

**Examples:**

* Domain name delegation: if you are handling the "example.com" zone, you can delegate the sub-zone "marketing.example.com" to Adobe.
* Tracking and mirror domain: if the domain is email.example.com, the tracking/mirror domain is data.email.example.com.
* CDN domain: if the domain is email.example.com, the CDN domain is cdn.email.example.com.
* PTR record: if the IP is 192.1.2.1 and the subdomain is email.example.com, the PTR record is 192.1.2.1 PTR r1.email.example.com.

**Best practices:**

* After creating a new subdomain with your DNS provider, allow 24-48 hours for DNS propagation before attempting delegation to Adobe.
* Before using a subdomain to send messages, make sure that all DNS records are properly created.
* Gmail recommends having PTR records for each IP.

**Related pages:**

* For subdomain delegation and the different methods available: [Subdomain delegation in Journey Optimizer](/help/using/configuration/about-subdomain-delegation.md)
* To delegate a custom subdomain: [Delegate a custom subdomain](/help/using/configuration/delegate-custom-subdomain.md)
* To verify a subdomain with a Google site verification TXT record: [Add a Google TXT record to a subdomain](/help/using/configuration/google-txt.md)
* To set up the DMARC record of the subdomain: [DMARC record](/help/using/configuration/dmarc-record.md)
* For PTR records and how to edit them: [PTR records](/help/using/configuration/ptr-records.md)
* To deactivate the channel configurations associated with a subdomain before undelegation: [Set up channel configurations](/help/using/configuration/channel-surfaces.md)
* To undelegate landing page subdomains: [Configure landing page subdomains](/help/using/landing-pages/lp-subdomains.md)
* To undelegate SMS subdomains: [Configure subdomains for Mobile message](/help/using/mobile/mobile-subdomains.md)
* To undelegate web subdomains: [Configure web subdomains](/help/using/web/web-delegated-subdomains.md)
* To stop active campaigns associated with a subdomain: [Access & manage campaigns](/help/using/campaigns/manage-campaigns.md)
* To stop active journeys associated with a subdomain: [Journey ending](/help/using/building-journeys/end-journey.md)
* If subdomain delegation returns an error code: [Subdomain delegation and DNS errors](/help/using/configuration/subdomain-delegation-errors.md)
* To list and inspect your delegated subdomains with the Channel Operation skill: [Coworker for channels](/help/using/channels/channels-coworker-skills.md)

**Personas:**

* **admin:** Can select Set up subdomain in the Administration > Channels > Email settings > Subdomains menu, then choose the Fully delegated, CNAME set up or Custom delegation method. Can copy the DNS records one by one or by downloading a CSV file, then submit the subdomain so that Adobe performs the required checks. Can save the setup with Save as draft and resume the delegation by opening it from the subdomains list. Can follow the Draft, Processing, Success and Failed statuses in the Administration > Channels > Subdomains menu. Can undelegate a subdomain with the Success status by contacting the Adobe representative after performing the required steps in Journey Optimizer. The page states that, by default, a maximum of 10 subdomains can be delegated, combining email, landing page, and web channels. Where: "Set up a subdomain in Journey Optimizer".

**Onboarding:**

* **Level:** Experienced
* **First minimal step:** Access the Administration > Channels > Email settings > Subdomains menu, then select Set up subdomain.
* **Success check:** Once the checks are successful, the subdomain gets the Success status and is ready to be used to deliver messages.

+++

<!-- ai-section-version: 1 | source-hash: 4c531280 -->
