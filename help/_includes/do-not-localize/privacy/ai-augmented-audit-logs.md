---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how audit logs record user actions on Journey Optimizer resources (journeys, campaigns, content, landing pages, channel configuration, subdomains and IPs, decisioning, decision management, loyalty, business rules and experimentation, and other resources such as Field Group) and lists the categories and actions they capture.

**Intents:**

* Identify actions performed by users in Journey Optimizer on services and capabilities such as journeys, messages and landing pages.
* Increase the visibility of activities performed in the system and troubleshoot issues.
* Help the business comply with regulations and corporate data stewardship policies.
* Find which Journey Optimizer categories and actions are recorded, using the names displayed in the Category and Action filters of audit logs.
* Locate the audit logs related to decision management in the downloaded CSV file.

**Glossary:**

* **Audit logs:** Records of each action performed by users, stored with metadata and accessible in Adobe Experience Platform.
* **Category:** The audit log filter that holds the Journey Optimizer resource type, for example Journey, Campaign, AJO Landing Page or Offer Decision. *(product-specific)*
* **Action:** The audit log filter that holds the recorded operation on a category, for example Create, Delete, Update, Publish or Simulate. *(product-specific)*
* **Download log:** The button that downloads the CSV file of audit logs. *(product-specific)*

**Guardrails:**

* Audit logs related to decision management are only visible from the CSV file that can be downloaded using the Download log button.

**Prerequisites and permissions:**

* To view and export audit log, you must have the View User Activity Log permission granted.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer (AJO is the prefix of many category names, for example AJO Message, AJO Subdomain).
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Platform.
* Do not confuse: "Decisioning" categories (prefixed ExD, for example ExD Decision Policy, ExD Offer Item) ≠ "Decision management" categories (for example Offer, Offer Decision, Ranking Strategy).
* Do not confuse: "Journey Fragment" (listed under Journeys: Activate / Archive / Create / Deactivate / Update) ≠ "AJO Fragment" (listed under Content: Archive / Create / Unarchive / Update).
* Do not confuse: "Campaign" (listed under Campaigns, with actions such as Activate, Approve, Request Approval, Stop) ≠ "Orchestrated Campaign" (Create / Delete / Publish / Stop / Update).
* Do not confuse: "AJO Landing Page" (Create / Delete / Publish / Unpublish / Update, under Landing pages) ≠ "AJO Landing Page Subdomain" (Create / Delete / Update, under Subdomains and IPs).
* Do not confuse: "AJO Message Preset" (under Channel configuration) ≠ "AJO Message" (under Content, with a Publish action).
* Do not confuse: "AJO IP Warmup Plan" ≠ "AJO IP Warmup Plan-Phase" ≠ "AJO IP Warmup Plan-Run": three separate categories with different actions (for example Reupload for the plan, Split for the phase, Cancel for the run).
* Do not confuse: the journey simulation actions "Simulate", "Start Simulation", "Stop Simulation" and "Reset Simulation" (Journey category) ≠ the "Simulated User" category (Archive / Bulk Create / Create / Update).

**FAQ:**

* **Which permission do I need to view and export audit log?** You must have the View User Activity Log permission granted.
* **Where are the audit logs accessible?** Each action is recorded with metadata in audit logs, which are accessible in Adobe Experience Platform.
* **How do I view the audit logs related to decision management?** They are only visible from the CSV file that can be downloaded using the Download log button.
* **Which journey actions are recorded?** For the Journey category: Approve, Cancel Approval Request, Create, Delete, Pause, Publish, Reject, Request Approval, Request Changes, Reset Simulation, Resume, Simulate, Start Simulation, Stop, Stop Simulation and Update.
* **Are actions on the suppression list recorded?** Yes. The AJO Suppression List category records Create, Delete and Download CSV.
* **Where do I find the actions recorded on Adobe Experience Platform resources?** The page refers to the Adobe Experience Platform documentation for those actions.

**Examples:**

* Engagement Strategy (Business rules and experimentation): Activate / Add / Archive / Create / Delete / Remove / Update.
* Loyalty Product Catalog (Loyalty): Export / Import; Loyalty Challenge: Duplicate.
* ExD Offer Item (Decisioning): Approve / Archive / Create / Delete / Duplicate / Undo Approve / Update.
* AJO Language Setting (Channel configuration): Activate / Create / Deactivate / Delete / Update.

**Personas:**

* **marketer:** Can identify actions performed by users on journeys, messages, landing pages and other Journey Optimizer resources. Can find them with the names displayed in the Category and Action filters of audit logs. The page states that audit logs related to decision management are only visible from the CSV file downloaded with the Download log button. Where: "Event types captured by audit logs".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Have the View User Activity Log permission granted to view and export audit log.

+++

<!-- ai-section-version: 1 | source-hash: 5c9a9466 -->
