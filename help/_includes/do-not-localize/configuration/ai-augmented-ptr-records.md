---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** In Journey Optimizer, PTR records are automatically created for your IPs once you delegate your first subdomain to Adobe, and you can access them, edit them to assign another delegated subdomain, and check the status of each PTR record update.

**Intents:**

* Understand what a PTR record is and how receiving mail servers use it.
* Access the PTR records from the Administration > Channels > Email settings > PTR records menu and open a PTR record to display its associated subdomain name and IP address.
* Edit a PTR record to assign a subdomain that is fully delegated to Adobe.
* Edit a PTR record to assign a subdomain delegated to Adobe using the CNAME method, after creating a new forward DNS record on your hosting platform.
* Check the update details of a PTR record, such as the update status and the requested changes.

**Glossary:**

* **PTR record (pointer record):** A type of Domain Name System (DNS) record that provides the domain name linked to an IP address. With PTR records, receiving mail servers can check the authenticity of sending mail servers by identifying whether their IP addresses correspond to the names that the servers connect to.
* **PTR record format** *(product-specific)*: In Journey Optimizer, PTR records have the format 'rxx.subdomain': "r" for record, "xx" for the two last figures of the IP address, and the subdomain name, where 'subdomain' is the first subdomain you delegated in Journey Optimizer.
* **Processing** *(product-specific)*: The PTR record update status when the update has been submitted and is going through a verification process. During this validation process, several deliverability checks are performed to verify that the new subdomain to associate with the IP address is valid, and the old subdomain is still associated with the IP address.
* **Success** *(product-specific)*: The PTR record update status when the updated PTR record has been verified and the new subdomain is now associated with the IP address. Once the validation process is successful, the new subdomain is automatically associated with the IP address.
* **Failed** *(product-specific)*: The PTR record update status when one or several checks have failed during the PTR record update verification. The older PTR record is displayed and the valid subdomain that was previously associated with the IP address remains unchanged.

**Guardrails:**

* In Journey Optimizer, you cannot manually create PTR records; they are automatically created for your IPs once you delegate your first subdomain to Adobe.
* Each of your IPs receives a single PTR record.
* PTR records are common to all environments: any modification to a PTR record also impacts the production sandboxes. Proceed with extra care when editing PTR records and, in case of any doubt, contact a deliverability expert.
* You cannot modify the IP and PTR record fields of a PTR record.
* The update processing of a PTR record can take up to 3 hours.
* You cannot modify a PTR record while its update is in progress: you can still open it, but the Subdomain field is greyed out, and the changes are not reflected until the update is successful.
* When adding a new forward DNS record for the new subdomain on your hosting platform, do not remove the forward DNS record for the old subdomain until the move completes. Removing the old record before the process is finished causes editing the PTR record to fail.

**Terminology:**

* Canonical name: Pointer record — Acronym: PTR — variants: PTR record
* Canonical name: Domain Name System — Acronym: DNS
* Do not confuse: "Processing" ≠ "Success" ≠ "Failed" (the three PTR record update statuses)

**FAQ:**

* **Can I manually create a PTR record in Journey Optimizer?** No. PTR records are automatically created for your IPs once you delegate your first subdomain to Adobe.
* **Where can I access my PTR records?** From the Administration > Channels > Email settings > PTR records menu.
* **When do I need to modify PTR records?** When you create additional subdomains, you need to modify one or more of the PTR records and assign the new subdomains to them.
* **Does editing a PTR record affect production sandboxes?** Yes. PTR records are common to all environments, so any modification to a PTR record also impacts the production sandboxes.
* **How long does a PTR record update take?** The update processing can take up to 3 hours. During the validation process, the old subdomain is still associated with the IP address.
* **What happens if a PTR record update fails?** The older PTR record is displayed, the valid subdomain that was previously associated with the IP address remains unchanged, and the PTR record becomes editable again so you can update the subdomain again.

**Troubleshooting:**

* **"Please create forward DNS first and then try again"** (when editing a PTR record with a subdomain delegated using the CNAME method): check on the DNS provider if the forward DNS record was successfully created. Records across the DNS may not synchronize immediately: wait for a few minutes, and try again.
* **Failed PTR record update:** the possible update error types are "Failure to create a new forward DNS for the PTR record", "Failure to update the record" and "Failure to re-onboard the affinities". Upon update failing, the PTR record becomes editable again and you can open it and update the subdomain again.

**Related pages:**

* To delegate your first subdomain to Adobe, which creates the PTR records: delegate (configuration/delegate-subdomain.md)
* To set up a subdomain fully delegated to Adobe: fully delegated (configuration/delegate-subdomain.md)
* To set up a subdomain delegated to Adobe using the CNAME method: CNAME method (configuration/delegate-subdomain.md)

**Personas:**

* **admin:** Can access the PTR records from the Administration > Channels > Email settings > PTR records menu. Can open a PTR record from the list to display the associated subdomain name and IP address. Can edit a PTR record to assign a subdomain fully delegated to Adobe. Can edit a PTR record to assign a subdomain delegated to Adobe using the CNAME method. Can check the PTR record update details, such as the update status and the requested changes. The page states that PTR records are common to all environments, so any modification to a PTR record will also impact the production sandboxes. Where: "Edit a PTR record".

**Onboarding:**

* **Level:** Experienced
* **First minimal step:** Open the Administration > Channels > Email settings > PTR records menu to access your PTR records.
* **Success check:** The PTR record update has the Success status, and the new subdomain is now associated with the IP address.
* **Previous:** PTR records are automatically created once you delegate your first subdomain to Adobe: delegate (configuration/delegate-subdomain.md)

+++

<!-- ai-section-version: 1 | source-hash: e01aa791 -->
