---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how audit logs record user actions on Journey Optimizer resources so you can increase visibility, troubleshoot issues, and demonstrate compliance with regulations and data stewardship policies.

**Intents:**

* Understand what audit logs record for Journey Optimizer resources
* Identify which resources and actions are captured by audit logs
* Learn the permission required to view and export audit logs
* Know where audit logs are accessible
* Understand how to access audit logs related to decision management

**Glossary:**

* **Audit logs**: records that capture actions performed by users in the system on services and capabilities such as journeys, messages, and landing pages, recorded with metadata and accessible in Adobe Experience Platform *(product-specific)*
* **[!DNL View User Activity Log]**: the permission that must be granted to view and export audit logs *(product-specific)*
* **[!UICONTROL Download log]**: the button used to download the CSV file *(product-specific)*
* **Decision management audit logs**: audit logs related to decision management, which are only visible from the downloaded CSV file *(product-specific)*

**Guardrails:**

* To view and export audit logs, you must have the [!DNL View User Activity Log] permission granted (prerequisite)
* Each action is recorded with metadata in audit logs, which are accessible in Adobe Experience Platform
* Audit logs related to decision management are only visible from the CSV file that can be downloaded using the [!UICONTROL Download log] button (constraint)

**Terminology:**

* Canonical name: Audit logs

**FAQ:**

* **Q: What permission is required to view and export audit logs?** — The [!DNL View User Activity Log] permission must be granted.
* **Q: Where are audit logs accessible?** — In Adobe Experience Platform.
* **Q: How do you access audit logs related to decision management?** — They are only visible from the CSV file downloaded using the [!UICONTROL Download log] button.
* **Q: Which resource actions are captured?** — Actions such as Create, Delete, Update, Activate, Stop, and Publish on resources including campaigns, journeys, landing pages, and others listed in the event types table.
* **Q: Which journey actions are captured?** — Approve, Cancel Approval Request, Create, Delete, Pause, Publish, Reject, Request Approval, Request Changes, Reset Simulation, Resume, Simulate, Start Simulation, Stop, Stop Simulation, and Update. Campaigns also record the approval actions: Approve, Cancel Approval Request, Reject, Request Approval, and Request Changes.
* **Q: How are the categories and actions named on this page?** — With the names displayed in the Category and Action filters of audit logs, grouped by area: journeys, campaigns, content, landing pages, channel configuration, subdomains and IPs, decisioning, decision management, loyalty, business rules and experimentation.

**Personas:**

* **marketer:** Can review audit logs that record actions such as Create, Delete, Update, Activate, Stop, and Publish on resources including journeys, AJO campaigns, and landing pages. The page states that the View User Activity Log permission must be granted to view and export audit logs. Where: "About audit logs".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Review the audit logs that record user actions on Journey Optimizer resources.
* **Success check:** Each action is recorded with metadata in audit logs, accessible in Adobe Experience Platform.
* **Previous:** Grant the View User Activity Log permission before viewing and exporting audit logs: [Journey Optimizer built-in Roles](/help/using/administration/ootb-product-profiles.md)

+++

<!-- ai-section-version: 1 | source-hash: 49c10ea3 -->
