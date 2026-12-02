---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** The page explains how to activate, deactivate, populate, download and report on the allowed list, which restricts email sending from a sandbox to the email addresses or domains it contains.

**Intents:**

* Activate the allowed list on a sandbox so that only listed recipients can receive email messages from that sandbox.
* Activate an empty allowed list as an emergency brake to halt all outgoing communications from Journey Optimizer until a critical issue is resolved.
* Add an email address or a domain to the allowed list manually through the user interface, or with the suppression API using the `ALLOWED` value for the `listType` attribute.
* Search, filter by Address type, download as a CSV file, or delete entries of the allowed list.
* Deactivate the allowed list so that the allowed list logic no longer applies.
* Retrieve the email addresses or domains excluded from a sending because they were not on the allowed list, with the Adobe Experience Platform Query Service.

**Glossary:**

* **Allowed list** *(product-specific)*: A sending-safe list defined at the sandbox level. When active, it restricts email sending to specific addresses or domains, so that only explicitly listed recipients can receive messages from the sandbox.
* **Address type** *(product-specific)*: The type of an allowed list entry, either Email address or Domain address. You choose it when adding an entry and can filter the list on it.
* **Not allowed** *(product-specific)*: The reason given when the allowed list is active and an entity is not on the allowed list (and not on the suppression list): the corresponding recipients do not receive the email. Profiles with Not allowed status are excluded during the message sending process.
* **Suppressed** *(product-specific)*: The reason given when the allowed list is active and an entity is on the allowed list and also on the suppression list: the corresponding recipients do not receive the email.

**Guardrails:**

* The allowed list can contain up to 1,000 entries.
* You can only add one email address or domain at a time when populating the list manually.
* After activation, there is a 10-minute delay before the allowed list takes effect in journeys and campaigns. After deactivation, there is a 10-minute delay before the deactivation takes effect in journeys and campaigns.
* Updates to both the allowed list and suppression list can take up to 10 minutes to reflect.
* All ASCII characters in the range 32 to 126 are allowed in the Reason field.
* One download request can be processed at a time for a given sandbox.
* The download link of the generated CSV file is valid for 24 hours.

**Prerequisites and permissions:**

* Permissions to view, export and manage the allowed list are restricted to Journey Administrators.

**Applicability:**

* The allowed list applies only to the email channel.
* The allowed list is available on production and non-production sandboxes.
* When active, the allowed list applies in live journeys, when testing messages with proofs, and to journeys in test mode.

**Terminology:**

* Canonical name: Allowed list — variants: allow list
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Platform
* Do not confuse: "Not allowed" (entity not on the allowed list) ≠ "Suppressed" (entity on the allowed list and also on the suppression list).

**FAQ:**

* **What happens when the allowed list is active but empty?** No emails are sent.
* **What happens when the allowed list is deactivated?** All the emails sent from the current sandbox are sent out to all recipients, provided they are not on the suppression list, including real customer addresses.
* **Why do Journey reports show profiles that Email reports do not count as sent?** Profiles with Not allowed status are excluded during the message sending process. Journey reports show them as having moved through the journey (Read Audience and message activities), while Email reports do not include them in the Sent metrics because they are filtered out prior to email sending.
* **Why use the allowed list on a non-production sandbox?** On non-production sandboxes, where accidental sends can occur, the allowed list prevents unwanted messages from reaching real customer addresses, providing a secure environment for testing purposes.
* **Which API operations can be performed on the allowed list?** The Add, Delete and Get operations.
* **How do I get the downloaded CSV file?** Once the file is generated, you receive a notification. Display it with the bell icon on the top right of the screen, then select the notification itself to download the file.

**Examples:**

* Exclusion reporting query for the number of emails not sent because the recipients were not on the allowed list: `SELECT count(distinct _id) from cjm_message_feedback_event_dataset WHERE _experience.customerJourneyManagement.messageExecution.messageExecutionID = '<MESSAGE_EXECUTION_ID>' AND _experience.customerJourneyManagement.messageDeliveryfeedback.feedbackStatus = 'exclude' AND _experience.customerJourneyManagement.messageDeliveryfeedback.messageExclusion.reason = 'EmailNotAllowed'`
* Exclusion reporting query for the list of email addresses not sent because the recipients were not on the allowed list: `SELECT distinct(_experience.customerJourneyManagement.emailChannelContext.address) from cjm_message_feedback_event_dataset WHERE _experience.customerJourneyManagement.messageExecution.messageExecutionID IS NOT NULL AND _experience.customerJourneyManagement.messageDeliveryfeedback.feedbackStatus = 'exclude' AND _experience.customerJourneyManagement.messageDeliveryfeedback.messageExclusion.reason = 'EmailNotAllowed'`
* Valid entry formats: an email address such as abc@company.com, or a domain such as abc.company.com.

**Related pages:**

* For the sandbox level at which the allowed list is defined: [sandbox](/help/using/administration/sandboxes.md)
* For the Journey Administrators who can view, export and manage the allowed list: [Journey Administrators](/help/using/administration/ootb-product-profiles.md)
* To learn more about managing Journey Optimizer users' access rights: [User management overview](/help/using/administration/permissions-overview.md)
* For testing messages with proofs while the allowed list is active: [proofs](/help/using/content-management/proofs.md)
* For testing journeys while the allowed list is active: [test mode](/help/using/building-journeys/testing-the-journey.md)
* For entities that are also on the suppression list: [suppression list](/help/using/reports/suppression-list.md)
* For the journey activities that Not allowed profiles move through: [Read Audience (building-journeys/read-audience.md), message activities](/help/using/building-journeys/journey-action.md)
* To learn more about the reports: [Live Report (reports/live-report.md), Customer Journey Analytics report](/help/using/reports/report-gs-cja.md)

**Personas:**

* **admin:** Can activate or deactivate the allowed list from the Channels > Email configuration > Allow list menu. Can manually add one email address or domain at a time, choosing Email address or Domain address as the address type. Can search entries, filter on Address type, download the list as a CSV file, or delete an entry. The page states that the allowed list can contain up to 1,000 entries. Where: "Activate the allowed list".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Access the Channels > Email configuration > Allow list menu, select the toggle button, then select Activate allowed list.
* **Success check:** The allowed list is now active.

+++

<!-- ai-section-version: 1 | source-hash: 46f3621a -->
