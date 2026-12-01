---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** In Journey Optimizer, you can create, edit, and delete IP pools that group together the IP addresses of your subdomains, so that the reputation of a subdomain does not impact your other subdomains.

**Intents:**

* Create an IP pool from the Administration > Channels > Email settings > IP pools menu, with a name, an optional description and the IP addresses to include.
* See the PTR records associated with the IPs when selecting IPs for an IP pool, to verify the branding information for each IP (for example, to select IPs with the same branding information).
* Create a dedicated high throughput IP pool with the Enable high-throughput option.
* Edit an IP pool to modify its description and add or remove IP addresses.
* Check the IP pool update status from More actions > Recent updates.
* Delete an IP pool with the Delete button.

**Glossary:**

* **IP pool** *(product-specific)*: A group of the IP addresses of your subdomains, created in Journey Optimizer. Selecting an IP pool in the list gives access to its properties and displays the associated channel configuration.
* **High throughput IP pool** *(product-specific)*: A dedicated IP pool created when the Enable high-throughput option is selected. It can only be used with High throughput channel configurations.
* **Success** *(product-specific)*: The status of an IP pool update when the IP pool is not associated with any channel configuration. The update is instantaneous.
* **Processing** *(product-specific)*: The status of an IP pool update when the IP pool is associated with a channel configuration. The update can take up to 3 hours.

**Guardrails:**

* IP pool configuration is common to all environments: any IP pool creation or edition also impacts the production sandboxes.
* The IP pool name must begin with a letter (A-Z) and include only alpha-numeric characters or special characters ( _, ., - ).
* If no PTR record is configured for an IP, you cannot select that IP for an IP pool.
* The type of an IP pool cannot be changed after creation: a standard IP pool cannot be converted to High throughput, and a High throughput IP pool cannot be converted back to standard.
* The IP pool name is not editable. To rename an IP pool, delete the pool and create a new one.
* When creating a channel configuration, if you select an IP pool in Processing status that has never been associated with the selected subdomain, you cannot proceed with the channel configuration creation.
* Once an IP pool is updated successfully, allow a few minutes before the update takes effect for real-time messages, or wait until the next batch job for batch messages.
* You cannot delete an IP pool that has been associated with a channel configuration.

**Prerequisites and permissions:**

* The Enable high-throughput option is for organizations that have purchased the High throughput transactional messaging add-on.

**Terminology:**

* Canonical name: channel configuration — variants: message preset

**FAQ:**

* **Why create IP pools?** Creating IP pools is strongly recommended for email deliverability: it prevents the reputation of a subdomain from impacting your other subdomains.
* **Which IP addresses can I add to an IP pool?** All IP addresses provisioned with your instance are available in the drop-down list. An IP with no PTR record configured cannot be selected; reach out to your Adobe representative to configure the PTR record of that IP.
* **Where can I see the PTR information of an IP after the IP pool is created?** PTR information is visible when hovering over the IP addresses displayed below the IP pool drop-down list.
* **How long does an IP pool update take?** The update is instantaneous (Success status) if the IP pool is not associated with any channel configuration, and can take up to 3 hours (Processing status) if it is associated with a channel configuration.
* **Can I convert a standard IP pool to High throughput?** No. The type of an IP pool cannot be changed after creation.
* **Can I rename an IP pool?** No. The IP pool name is not editable: delete the pool and create a new one.

**Best practices:**

* Creating IP pools is strongly recommended for email deliverability.
* One best practice is to have one IP pool for your marketing messages and another one for your transactional messages. This way, if a marketing message performs badly and is declared as spam by a customer, the transactional messages sent to this same customer (for example, purchase confirmations and password recovery messages) are not affected.
* Proceed with extra care when considering deleting an IP from an IP pool, as this puts additional load on the other IPs and may have severe impacts on your deliverability. In case of any doubt, contact a deliverability expert.

**Related pages:**

* To learn about PTR records: Learn more about PTR records (configuration/ptr-records.md)
* For the add-on required by the Enable high-throughput option: High throughput transactional messaging (campaigns/api-triggered-high-throughput.md)
* For the channel configurations that can use a high throughput IP pool: High throughput channel configurations (campaigns/api-triggered-high-throughput.md)
* To associate a channel configuration with an IP pool: Set up channel configurations (configuration/channel-surfaces.md)
* For creating a channel configuration with an IP pool: creating a channel configuration (configuration/channel-surfaces.md)

**Personas:**

* **admin:** Can create an IP pool from the Administration > Channels > Email settings > IP pools menu, with a name, an optional description and IP addresses. Can edit an IP pool to modify its description and add or remove IP addresses. Can check the IP pool update status from More actions > Recent updates. The page states that IP pool configuration is common to all environments, so any IP pool creation or edition also impacts the production sandboxes. Where: "Create an IP pool".

**Onboarding:**

* **Level:** Experienced
* **First minimal step:** Access the Administration > Channels > Email settings > IP pools menu, then select Create IP Pool.
* **Success check:** The IP pool is now created and displays in the list.

+++

<!-- ai-section-version: 1 | source-hash: fe0d8f4d -->
