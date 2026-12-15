---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** Message Export writes the content of sent email and mobile messages from Journey Optimizer to the AJO Message Export Dataset in Adobe Experience Platform, so that you can transfer it to your own storage through Experience Platform destinations.

**Intents:**

* Set up the export dataflow in Experience Platform by defining the destination and the dataset export flow for the AJO Message Export Dataset.
* Enable Message Export at the level of an Email or Mobile channel configuration in Journey Optimizer.
* Access and preview the exported message records in the AJO Message Export Dataset.
* Export sent message content to the external system of your choice through the configured Experience Platform destination.
* Review the sample exported JSON records for mobile and email.

**Glossary:**

* **Message Export** *(product-specific)*: A capability that lets you export fully rendered messages (Email and Mobile) that were sent to end users, and transfer that content from Journey Optimizer to your own storage through Adobe Experience Platform destinations. The page describes it as an enabler, not a full archival or compliance product.
* **AJO Message Export Dataset** *(product-specific)*: The system-generated dataset in Adobe Experience Platform that contains a snapshot of each message at send time, including subject line, message body, recipient email address or phone number, sender address or phone number, date and time sent, personalization data, and more.
* **Adobe Experience Platform destinations**: The destinations that enable you to deliver data out of Experience Platform into external endpoints.
* **Dataset export flow**: The flow created in Experience Platform with the AJO Message Export Dataset as source dataset, a file format (JSON or Parquet) and a schedule.
* **Enable Message Export** *(product-specific)*: The option of an Email or Mobile channel configuration that you must enable to apply Message Export to your campaigns and journeys. Once messages are sent with this channel configuration, email and mobile messages are written to the AJO Message Export Dataset.

**Guardrails:**

* Message Export only supports the Email and Mobile channels.
* Records in the AJO Message Export Dataset are retained for seven calendar days from ingestion.
* Backfill is not supported for messages sent before enabling Message Export: only new records after enabling exports and sending messages appear.
* The export dataflow setup must be configured for each sandbox.
* Message Export does not embed media files directly in the export: it includes HTML content with references (URLs) to images and other media.
* Message Export does not automatically anonymize or redact rendered message content.
* Message Export does not generate or return a mirror page URL.

**Prerequisites and permissions:**

* The organization has purchased the Message Export add-on offering.
* The export process (the Experience Platform destination and the dataset export flow) is set up before you can export your data.

**Terminology:**

* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Experience Platform, Platform
* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: AJO Message Export Dataset — variants: Message Export dataset
* Canonical name: Mobile message — variants: mobile message, mobile

**FAQ:**

* **Which channels are supported?** Message Export supports Email and Mobile message.
* **Does Message Export capture fully personalized messages?** Yes. It captures the fully rendered message sent to each recipient, including personalization and dynamic content as rendered at send time.
* **Are images and media included in the export?** Message Export includes HTML content with references (URLs) to images and other media. If an image or asset URL becomes invalid, restricted, or unpublished after send time, Message Export cannot recover that asset.
* **How are links handled in Message Export?** Exported messages contain encrypted tracked links, consistent with how links are handled at send time.
* **What happens when the Enable Message Export toggle is disabled?** New records for this channel configuration stop being ingested into the dataset. Existing records remain until retention expires.
* **Is the Message Export schema available before purchase?** No. The Message Export dataset and schema become available in the product only after the Message Export add-on is purchased and enabled. There is no trial or "try-before-you-buy" option for Message Export.

**Examples:**

* Common use cases of Message Export: regulatory or compliance review, message archival, integration with third-party systems, internal audit or support workflows, and analytics beyond Adobe applications.
* Mobile export example: a record in the AJO Message Export Dataset whose channel `_id` is `https://ns.adobe.com/xdm/channels/sms`, with the message text in `smsContent.message` and the recipient and sender numbers in `smsMetadata`. Values in the sample are illustrative.
* Email export example: a record whose channel `_id` is `https://ns.adobe.com/xdm/channels/email`, with `subject` and `html` in `emailContent` and the recipient and sender details in `emailMetadata`. Values in the sample are illustrative.

**Best practices:**

* For the dataset export flow, choose the file format (JSON or Parquet) based on downstream tools, and ensure the schedule runs within the 7-day retention window.
* Customers should export the data within the retention period and store it in their own systems if longer retention is required.
* Customers may validate their downstream systems using sample export files, since Message Export relies on standard AEP dataset and destination functionality.

**Related pages:**

* For a full view of the dataset structure and all available fields: [AJO Message Export schema](/help/using/configuration/message-export-schema.md)
* For a comparison of the archiving options in Journey Optimizer: [Get started with message archiving](/help/using/configuration/archiving-overview.md)
* For detailed steps, supported cloud destinations and required permissions to set up the export dataflow: [Export datasets to cloud storage locations](/help/using/data/export-datasets.md)
* To edit or create the Email or Mobile channel configuration: [channel configuration](/help/using/configuration/channel-surfaces.md)
* For more about datasets: [Get Started with datasets](/help/using/data/get-started-datasets.md)
* For mirror pages: [Track your messages, Link to a mirror page section](/help/using/email/message-tracking.md)

**Personas:**

* **admin:** Can set up the export dataflow by defining the Experience Platform destination and a dataset export flow with the AJO Message Export Dataset as source dataset. Can select the Enable Message Export option in an Email or Mobile channel configuration, then save and submit it. Can disable the Enable Message Export toggle to stop new records for this channel configuration from being ingested into the dataset. The page states that the export dataflow setup must be configured for each sandbox. Where: "Enable message export".

**Onboarding:**

* **Level:** Experienced
* **First minimal step:** Set up the export dataflow in Experience Platform by defining the destination and the dataset export flow.
* **Success check:** Once you have sent messages via campaigns or journeys using this channel configuration, email and mobile messages are written to the AJO Message Export Dataset.

+++

<!-- ai-section-version: 1 | source-hash: 08ec8fe5 -->
