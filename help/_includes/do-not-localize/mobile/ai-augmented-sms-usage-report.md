---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** The page explains how an administrator creates a Sinch MMS API credential and configures, retrieves, views and downloads SMS usage reports that support reconciliation between vendor billing and messaging activity in Journey Optimizer.

**Intents:**

* Create a Sinch MMS API credential from Administration > Channels > SMS Settings > API Credentials, with a Name, Project ID, App ID and API Token.
* Edit a credential with Edit, or delete it with the bin icon next to it, in the API Credentials menu.
* Configure a new SMS usage report from the View SMS usage metrics menu with a Report name, an SMS credentials selection, a Start date and an End date.
* Retrieve a configured report from the Submitted reports list and open it with View once its status is Ready.
* Export the report you are viewing as a CSV file with Download CSV.

**Glossary:**

* **Sinch MMS API credential** *(product-specific)*: an API credential with SMS vendor set to Sinch MMS, used only to retrieve usage data from Sinch.
* **Project ID**: the ID of your Sinch project.
* **App ID**: the ID of the application associated with your Sinch project.
* **API Token**: the API token used to authenticate requests to Sinch.
* **Pending**: the report status while the report is generated, after you select Retrieve report.
* **Usage summary**: the part of the report that gives total mobile-originated (MO) and mobile-terminated (MT) messages for the selected dates, broken down by short code.
* **Daily SMS volume**: the part of the report that gives SMS volume by day, broken down by short code.

**Guardrails:**

* Usage data is available only for the last 90 days.

**Prerequisites and permissions:**

* SMS usage metrics are available when you purchase SMS through Adobe Journey Optimizer.
* Creating the credential and configuring and retrieving a report require the Manage SMS settings permission.
* Usage reports require an API credential with SMS vendor set to Sinch MMS.

**Terminology:**

* Canonical name: Mobile-terminated — Acronym: MT — variants: mobile-terminated (MT) messages
* Canonical name: Mobile-originated — Acronym: MO — variants: mobile-originated (MO) messages
* Canonical name: Mobile message — variants: SMS
* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Do not confuse: "Sinch MMS API credential for usage reports" ≠ "Sinch credentials used to send SMS or MMS messages". The two are separate, although the field values come from the same Sinch project.

**FAQ:**

* **How far back does SMS usage data go?** Usage data is available only for the last 90 days.
* **Which permission do I need to generate SMS usage reports?** The Manage SMS settings permission.
* **Is the usage report credential the same as the Sinch credentials used to send SMS or MMS messages?** Usage reports require an API credential with SMS vendor set to Sinch MMS. It is separate from the Sinch credentials used to send SMS or MMS messages, although the field values come from the same Sinch project.
* **When can I open a report?** The status is Pending while the report is generated. Once the status is Ready, select View to open the report.
* **What does the report include?** A Usage summary with total MO and MT messages for the selected dates, broken down by short code, and Daily SMS volume, with SMS volume by day, broken down by short code.
* **How do I export a report?** Select Download CSV: Journey Optimizer downloads a CSV file for the report you are viewing.

**Related pages:**

* For the permissions required to create credentials and configure reports: [Learn more about permissions](/help/using/administration/high-low-permissions.md)

**Personas:**

* **admin:** Can create a Sinch MMS API credential with a Name, Project ID, App ID and API Token, used only to retrieve usage data from Sinch. Can modify a credential with Edit, or delete it with the bin icon next to it, in the API Credentials menu. Can configure an SMS usage report with a Report name, SMS credentials, a Start date and an End date. The page states that usage data is available only for the last 90 days. Can retrieve the report from the Submitted reports list, view it once its status is Ready, and download it as a CSV file. The page states that these steps require the Manage SMS settings permission. Where: "Generate SMS usage report".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** In the left rail, go to Administration > Channels > SMS Settings, select API Credentials, then select Create new API credentials.
* **Success check:** The credential is now available for configuring SMS usage reports.

+++

<!-- ai-section-version: 1 | source-hash: f562d47f -->
