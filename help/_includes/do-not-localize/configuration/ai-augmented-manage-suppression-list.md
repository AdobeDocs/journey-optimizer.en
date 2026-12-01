---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to access, filter, add to, remove from, and download the Journey Optimizer suppression list, which holds the email addresses and domains excluded from your sending.

**Intents:**

* Access the suppression list from Administration > Channels > Email settings > Suppression list.
* Filter the suppression list on Suppression category, Address type, or Reason, and check the Type, Reason, who added each entry, and the date and time it was added.
* Add one email address or domain to the suppression list with the One by one option, or add several in bulk with the Upload CSV option.
* Check the status of the latest uploaded CSV files with the Recent uploads button and download the error report of an upload.
* Remove an email address or a domain from the suppression list with the Delete button, for example after an ISP outage.
* Export the suppression list as a CSV file with the Download CSV button.

**Glossary:**

* **Suppression list** *(product-specific)*: The list of addresses and domains to exclude from your audiences. It gathers the email addresses and domains that are suppressed across all mailings in a single client environment, meaning specific to an organization ID associated with a sandbox ID. Email addresses that are automatically excluded from sending in a journey or a campaign, such as hard bounces, soft bounces, and spam complaints, are automatically collected into it.
* **Global suppression list** *(product-specific)*: A list of known bad addresses, proven to be detrimental to engagement and mailing reputation, that Adobe keeps updated and that is common across all Adobe customers. Adobe ensures emails are not delivered to these addresses. Its addresses and domain names are hidden; only the number of excluded recipients is indicated in the delivery reports.
* **Suppression REST API** *(product-specific)*: The Journey Optimizer API that you can use to control your outgoing messages using suppression and allow lists.
* **Pending**: Upload status meaning that the file upload is processing.
* **Error**: Upload status meaning that the file upload process failed due to a technical issue or to a file format error.
* **Complete**: Upload status meaning that the file upload process was successfully completed.

**Guardrails:**

* The CSV file size should not exceed 1 MB.
* Do not change the name of the columns in the CSV template.
* All ASCII printable characters comprised between 32 and 126 are allowed in the reason field of the One by one option and in the COMMENT column of the CSV template.
* It can take up to 60 minutes for Journey Optimizer to take into account the suppressed addresses in outgoing emails.
* One download request can be processed at a time for a given sandbox.
* The link of the notification that downloads the suppression list file is valid for 24 hours.
* Removing an email address from quarantine is a sensitive operation and can affect your IP reputation and deliverability rates. Make sure to proceed with caution.

**Prerequisites and permissions:**

* Permissions to view, export and manage the suppression list are restricted to Journey Administrators.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Internet Service Provider — Acronym: ISP

**FAQ:**

* **How are email addresses added to the suppression list?** When a message fails to be delivered to an email address, this address is automatically added to the suppression list based on the defined suppression rule or bounce count. You can also manually add email addresses and domains, one at a time or in bulk mode through a CSV file upload.
* **Can I see the addresses in the global suppression list?** No. The addresses and domain names contained in the global suppression list are hidden; only the number of excluded recipients is indicated in the delivery reports.
* **Where do I update the retry threshold?** From the Suppression list view, use the Edit suppression rules button to edit the retry parameter associated to the suppression rules. This updates the retry threshold for the current sandbox.
* **What happens when I delete an email address or a domain from the suppression list?** Adobe Journey Optimizer can start again delivering to this address or domain. Proceed with extra care, and in case of any doubt, contact a deliverability expert.
* **Can I include suppressed addresses in an email delivery?** If you have a compliance requirement, you can include the addresses on your suppression list in a specific email delivery. This capability is available in Limited Availability.
* **How do I get the downloaded suppression list file?** Once the file is generated, you receive a notification. Display it from the bell icon on top right of the screen, then select the notification itself to download the file. Download time depends on the file size, meaning the number of addresses that are on the suppression list.

**Troubleshooting:**

* **Some addresses of an uploaded CSV file are not added to the suppression list:** During the upload, addresses that are not in the correct format are not added to the Journey Optimizer suppression list. When the upload is complete, it is associated with a report: download it from Recent uploads to check the errors encountered. Each entry of the report gives a failureReason, for example `Invalid format for value: examplemail.com`.

**Examples:**

* CSV template for a bulk upload to the suppression list: the columns `TYPE,VALUE,COMMENT`, with rows such as `EMAIL,abc@somedomain.com,Comment` and `DOMAIN,somedomain.com,Comment`.
* Valid values for the One by one option: an email address such as abc@company.com, or a domain such as abc.company.com.
* Error report of a CSV upload: the columns `type,value,comments,failureReason`, with entries such as `Email,example@mail,MANUAL,Invalid format for value: example@mail` and `Domain,example.!com,MANUAL,Invalid format for value: example.!com`.
* ISP outage: in the case of an Internet Service Provider (ISP) outage, emails are wrongly marked as hard bounces because they cannot be successfully delivered to their recipient, and these email addresses must be removed from the suppression list. Run a specific query with custom parameters, based on the context of the outage, to retrieve those addresses. Then filter the suppression list to display them: for example, if an ISP outage happened from Nov 11, 2022 to Nov 13, 2022 on the test.com domain, filter the addresses added to the suppression list in that timeframe, and remove the quarantined email addresses with the Delete button.

**Related pages:**

* For the suppression list concept and usage: Suppression list (reports/suppression-list.md)
* For suppression categories and failure reasons: Suppression list, section Suppression categories and failure reasons (reports/suppression-list.md)
* To include suppressed addresses in a specific email delivery for a compliance requirement: Suppression list, section Include suppressed addresses in an email delivery (reports/suppression-list.md)
* For the Journey Administrators who hold the suppression list permissions: Journey Administrators (administration/ootb-product-profiles.md)
* For managing Journey Optimizer users' access rights: Get started with access control (administration/permissions-overview.md)
* For retries and the retry threshold: Learn more about retries (configuration/retries.md)
* For deliverability: Get started with deliverability (reports/deliverability.md)
* To retrieve the addresses affected by an ISP outage with a query: Query examples, section Identify quarantined addresses after an ISP outage (data/datasets-query-examples.md)

**Personas:**

* **admin:** Can access the suppression list from Administration > Channels > Email settings > Suppression list, and filter it on Suppression category, Address type, or Reason. Can edit the retry parameter associated to the suppression rules from the Edit suppression rules button, to update the retry threshold for the current sandbox. Can add email addresses or domains with the One by one option or the Upload CSV option. Can remove an address from the suppression list with the Delete button, and export the list with the Download CSV button. The page states that permissions to view, export and manage the suppression list are restricted to Journey Administrators. Where: "Access the suppression list".

**Onboarding:**

* **Level:** Experienced
* **First minimal step:** Browse to Administration > Channels > Email settings, and select Suppression list.
* **Success check:** In Recent uploads, the Complete status shows that the file upload process was successfully completed.

+++

<!-- ai-section-version: 1 | source-hash: 205e28ab -->
