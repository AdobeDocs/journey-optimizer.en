---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to attach a static PDF file to an email in Journey Optimizer and, for API-triggered campaigns, a personalized PDF file for each recipient, with the count, size and volume limits that apply.

**Intents:**

* Attach a static PDF file to an email created in a journey or a campaign, using Add asset in the Attachment section of the Content tab.
* Restrict the selection in the Assets Essentials repository to PDF files with the PDF filter in the MIME Type section.
* Remove a selected PDF file from an email using the More actions icon next to the file name.
* Attach a personalized PDF file for each recipient of an email sent through an API-triggered campaign.
* Retrieve the Data Landing Zone credentials for a sandbox using `type=ajoemailattachments`, upload personalized PDF files to the Data Landing Zone container, and reference each file in the API payload with an `attachments` array.

**Glossary:**

* **Static PDF attachment:** A PDF file attached to an email from the Assets Essentials repository. Unlike a personalized PDF attachment, it is not a different file for each recipient. *(product-specific)*
* **Personalized PDF attachment:** A recipient-specific PDF file attached to a single email sent through an API-triggered campaign, so that each recipient can receive a different file. Journey Optimizer fetches the file from the specified location at send time and attaches it to the message for that recipient. *(product-specific)*
* **Assets Essentials repository:** The repository that displays when you select Add asset; you access it directly from within the Journey Optimizer interface when designing messages. *(product-specific)*
* **Attachment-specific Data Landing Zone container:** The container where personalized PDF attachments must be uploaded before being referenced in the API payload. Its credentials are retrieved using `type=ajoemailattachments` for the same IMS organization and sandbox as the execution request. *(product-specific)*
* **PDF Attachments add-on:** An add-on that can be purchased for additional size or volume, and that raises the combined limit for personalized attachments to 10 MB. *(product-specific)*
* **`source.path`:** The object path of a personalized PDF file, relative to the attachment-specific Data Landing Zone container retrieved with `type=ajoemailattachments`.

**Guardrails:**

* You can send up to 6 messages with a PDF attachment per profile per year, whether the attachment is static or personalized (default). For additional volume, the PDF Attachments add-on can be purchased; contact your Adobe representative for more details.
* The maximum allowed file size for each attachment is 5 MB.
* For emails with personalized attachments, all static and personalized PDF attachments in the email share a combined 5 MB limit (default). With the PDF Attachments add-on, the combined limit for personalized attachments is 10 MB.
* For personalized PDF attachments, you can include up to five PDF attachments in an email, static and personalized attachments included. To send more, split them across multiple communications.
* Only the PDF format is allowed for attachments.
* You can only select one file at a time in the Assets Essentials repository.
* When you save a message as a content template, the PDF attachment is not retained with the template; an email created from that content template needs the file reattached.
* Data Landing Zone is currently the only supported storage location for personalized PDF attachments.
* Data Landing Zone automatically deletes files after seven days. Make sure the personalized PDF files remain available in the container until message delivery and any retries are complete.
* In the `attachments` array, `source.path` does not include the Azure container name, the AWS bucket or folder, credentials, or a full storage URL.
* Campaigns using personalized PDF attachments may have higher processing latency and lower throughput than campaigns without attachments, particularly when using multiple or larger PDF files.

**Applicability:**

* Static PDF attachments: apply to email messages sent with Journey Optimizer, in a journey or a campaign.
* Personalized PDF attachments: apply only to transactional API-triggered email campaigns.
* Personalized PDF attachments: apply to High Throughput campaigns in the primary region.
* Personalized PDF attachments: do not apply during regional failover.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Platform
* Canonical name: personalized PDF attachment — variants: personalized attachment, personalized PDF file, recipient-specific PDF file
* Canonical name: static PDF attachment — variants: static attachment, static PDF file

**FAQ:**

* **How many messages with a PDF attachment can I send per profile?** Up to 6 messages per profile per year, whether the attachment is static or personalized. For any additional volume, you can purchase the PDF Attachments add-on.
* **What is the maximum file size for a PDF attachment?** The maximum allowed file size for each attachment is 5 MB. In emails with personalized attachments, all PDF attachments share a combined 5 MB limit by default, raised to 10 MB with the PDF Attachments add-on.
* **Which campaigns support personalized PDF attachments?** Personalized PDF attachments are supported only for transactional API-triggered email campaigns.
* **Where must personalized PDF files be stored?** In the attachment-specific Data Landing Zone container, which is currently the only supported storage location. The files are then referenced in the API payload.
* **Is the PDF attachment kept when I save my message as a content template?** No. The PDF attachment is not retained with the template, so you need to reattach the file when you create a new email from that template.
* **How many PDF attachments can an email with personalized attachments contain?** Up to five, static and personalized attachments included.

**Examples:**

* Personalized PDF attachments: each recipient can receive a different file, such as an invoice, a boarding pass, a contract, or a shipping label.
* Attachment count: an email containing one static PDF can include up to four personalized PDFs.
* `attachments` array entry in the API payload for one recipient: `"name": "invoice-12345.pdf"`, `"contentType": "application/pdf"`, and a `source` with `"type": "dlzPath"` and `"path": "attachments/invoice-12345.pdf"`.

**Related pages:**

* To create the email before attaching a PDF file: [Create an email](/help/using/email/create-email.md)
* For the campaigns that support personalized PDF attachments: [API-triggered campaigns](/help/using/campaigns/api-triggered-campaigns.md)
* For saving a message as a template: [content template](/help/using/content-management/create-content-templates.md)
* To add the `attachments` array when personalizing the API payload: [Learn how to personalize your API-triggered campaign content](/help/using/campaigns/api-triggered-campaign-content.md)
* For High Throughput API-triggered campaigns: [High Throughput](/help/using/campaigns/api-triggered-high-throughput.md)

**Personas:**

* **marketer:** Can select Add asset from the Attachment section of the journey or campaign Content tab to attach a static PDF file. Can use the PDF filter in the MIME Type section to restrict selection to the correct file format. Can select only one file at a time, with a maximum allowed file size of 5 MB for each attachment. Can remove the selected file using the More actions icon next to the file name. Can send up to 6 messages with a PDF attachment per profile per year, whether the attachment is static or personalized. Where: "Attach a PDF file to an email".

**Onboarding:**

* **Level:** Beginner
* **First minimal step:** Create an email in a journey or a campaign.
* **Success check:** The name and size of the selected file display in the Attachment section.

+++

<!-- ai-section-version: 1 | source-hash: b1300752 -->
