---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page lists the errors that Adobe Journey Optimizer returns when you build, test, schedule, publish, or trigger an Orchestrated campaign, grouped by feature, with the cause and the fix of each.

**Intents:**
* Know what to note and whom to contact when an error persists after the listed steps

* Find the cause and the fix of an error returned for an Orchestrated campaign
* Fix permission and access errors when creating, editing, publishing, or triggering an Orchestrated campaign
* Fix errors caused by the status of the campaign (Draft, Live, running, started)
* Fix errors returned when starting or stopping a test, or when configuring activities, the schedule, signals, or waves
* Locate the activity concerned by an error through the campaign logs and the alerts on the canvas

**Glossary:**

* **CJMOC**: Prefix of all Orchestrated campaign errors, followed by an error number and an HTTP status, for example CJMOC-1001-403 *(product-specific)*
* **Campaign logs**: Logs that show the error code and the message; open them to find the activity concerned *(product-specific)*
* **Alerts on the canvas**: Alerts that show the error code and the message *(product-specific)*
* **Channel activity**: Activity of an Orchestrated campaign with a message attached to it (CJMOC-5001-400) *(product-specific)*
* **Targeting dimension**: Dimension selected in an activity, or set by a **Change dimension** activity *(product-specific)*
* **Signal**: Trigger of a campaign, from the API or from the **End** activity of another campaign *(product-specific)*
* **Waves**: Sending of messages in waves *(product-specific)*

**Guardrails:**

* A campaign can contain up to 10 channel activities (hard limit). Error CJMOC-6017-400 is returned when the number is exceeded. Reduce the number of channel activities, or split the delivery across several campaigns.
* A campaign needs at least one channel activity or **Save audience** activity (CJMOC-5002-400).
* A test can be started only while the campaign is in **Draft** status, and not while a test is already running on the campaign (CJMOC-2001-400, CJMOC-2002-400).
* A campaign must be in **Draft** status to be published (CJMOC-1203-400, CJMOC-6005-400); a campaign in **Live** status must be stopped, or sent back to draft with **Back to draft** when it is available, before it is edited and published again (CJMOC-1202-400).
* A campaign cannot be both triggered by a signal and recurring (CJMOC-6041-400).
* A recurring schedule cannot use a fixed time (CJMOC-5014-400).
* Waves are not supported for recurring campaigns or signal-triggered campaigns (CJMOC-6045-400, CJMOC-6046-400).
* A recurring campaign that already started cannot be unpublished (CJMOC-6040-500): stop it to prevent future executions, or duplicate it to make changes.
* When a side effect activity has already started (CJMOC-6039-500), stop the campaign and create a new campaign.
* A targeting dimension cannot be deleted while active channel configurations reference it (CJMOC-1226-400).
* The **Load file** activity is not meant to be used in a scheduled campaign, due to the short data lifetime of uploaded files (warning CJMOC-5023-199).

**Prerequisites and permissions:**

* The **Publish orchestrated campaigns** permission in your role to publish or trigger a campaign (CJMOC-1005-403).
* A permission in your role for the action, such as **Manage orchestrated campaigns** to edit or **Publish orchestrated campaigns** to publish (CJMOC-1001-403). For CJMOC-1005-403, the permission is named in the message.
* Access to the attributes used by the campaign (CJMOC-1004-403): the attributes may carry an access label that your role does not include. Ask your administrator to add that label to your role, or remove those attributes from the campaign if access cannot be granted.
* Object-level access to the object concerned (CJMOC-1215-403, CJMOC-1216-403, "OLAC check failed"): your role must have object-level access to the resource named in the message, or to create the object (CJMOC-1216-403).

**Applicability:**

* These errors apply to Orchestrated campaigns. The page documents the prefix CJMOC only; for the other prefixes, see the error codes reference.

**Terminology:**

* Canonical name: Orchestrated campaign errors — Acronym: OLAC (Object level access control) — variants: CJMOC errors
* Do not confuse: a recurring schedule ≠ **Triggered by a signal**

**FAQ:**
* **Q: What do I do if the error persists after the listed steps?** — Note the error code, the message, the request ID, and the campaign, journey, or activity concerned, and keep the logs or screenshots. For a permission or access error, contact your administrator; otherwise contact Adobe Support with these details. For all the support options, see the Getting support section of the error codes reference.

* **Q: How is an Orchestrated campaign error code structured?** — The prefix CJMOC, an error number, and an HTTP status.
* **Q: Where do I find the activity concerned by an error?** — The campaign logs and the alerts on the canvas show the error code and the message. Open the campaign logs to find the activity concerned.
* **Q: Which error is a warning?** — CJMOC-5023-199, about the **Load file** activity in a scheduled campaign. Use another data source for scheduled campaigns, or run the campaign once.
* **Q: Which permission do I need to publish or trigger a campaign?** — **Publish orchestrated campaigns** (CJMOC-1005-403). For CJMOC-1005-403, check the permission named in the message against the permissions of your role. For CJMOC-1001-403, check that your role includes the permission for the action, such as **Manage orchestrated campaigns** to edit. In both cases, ask your administrator to add the missing permission to your role.
* **Q: Why can I not publish or edit my campaign?** — The campaign is not in **Draft** status, or its ID is not set (CJMOC-1201-400), it cannot be published because it is not in **Draft** status (CJMOC-1203-400), or its current version is not in **Draft** status (CJMOC-6005-400): check the campaign status, and duplicate the campaign to start again from a Draft. The current version is in **Live** status (CJMOC-1202-400): stop the campaign, or click **Back to draft** when it is available, then edit the campaign and publish it again. The campaign is still running (CJMOC-6006-400): stop it, or wait for it to finish, then publish the campaign again.
* **Q: Why can I not start a test?** — The campaign is not in **Draft** status (CJMOC-2001-400: check the campaign status, or duplicate the campaign), a test is already running (CJMOC-2002-400: stop it or restart it, then start a new test), or the campaign has no orchestration defined (CJMOC-2006-400: add activities to the canvas and save the campaign).
* **Q: Why do I get a schedule error?** — The campaign has no schedule (CJMOC-5012-400: define a schedule), no execution in the future (CJMOC-5013-400: update the start date, or extend the validity period of the schedule), a fixed time with a recurring schedule (CJMOC-5014-400: remove the fixed time, or use a one-time schedule), or a fixed time in the past (CJMOC-5015-400: set a date and time in the future).
* **Q: Why can I not publish a campaign chained from an End activity?** — The downstream campaign must be live (CJMOC-6042-400) and set to **Triggered by a signal** (CJMOC-6043-400), and it must exist and be accessible (CJMOC-6044-400).

**Troubleshooting:**

* **CJMOC-1001-403**, "Unauthorized access to the resource." — Check that your role includes the permission for this action, such as **Manage orchestrated campaigns** to edit or **Publish orchestrated campaigns** to publish, and ask your administrator to add the missing one.
* **CJMOC-1005-403** — Check the permission named in the message against the permissions of your role, and ask your administrator to add it. Publishing or triggering a campaign requires **Publish orchestrated campaigns**.
* **CJMOC-1004-403** — Check whether the attributes used in the campaign carry an access label that your role does not include, and ask your administrator to add that label to your role. If access cannot be granted, remove those attributes from the campaign.
* **CJMOC-1215-403** and **CJMOC-1216-403** ("OLAC check failed") — Ask your administrator to check that your role has object-level access to the resource named in the message (CJMOC-1215-403) or to create this object (CJMOC-1216-403).
* **CJMOC-5008-400** — The activity named in the message is disabled. Enable the activity again, then retry.
* **CJMOC-5009-400** — The activity named in the message is paused. Enable the activity again, then retry.
* **CJMOC-5003-400** — The activity has an empty query. Open the activity and build the rule, or select an audience.
* **CJMOC-5016-400** — Open the **Read audience** activity and select an audience.
* **CJMOC-5022-400** — The **Read audience** activity has a merge policy that does not match the one of the campaign. Select an audience that uses the merge policy of the campaign, or change the merge policy of the campaign.
* **CJMOC-5011-400** — Select a targeting dimension in the activity, or add a **Change dimension** activity before it.
* **CJMOC-5001-400** — The activity has no campaign associated. Open the channel activity and create or select the message.
* **CJMOC-5026-400** — Enter both a title and a message in the **Alert** activity.
* **CJMOC-5027-400** — The activity has no date field. In the Incremental query activity, under Processed data, select the Path to the date field. The attribute must use the Date Time format.
* **CJMOC-5000-400** — Connect each outgoing transition of the activity to another activity, or delete the empty transition.
* **CJMOC-2009-400** — The activity must have been executed at least once. Run the campaign in test so that the activity executes, then check its data again.

**Related pages:**

* Campaign logs, test, lifecycle, and Back to draft: [Start and monitor the campaign](/help/using/orchestrated/start-monitor-campaigns.md)
* Activity limits: [Guardrails and limitations](/help/using/orchestrated/guardrails.md)
* Questions about Orchestrated campaigns: [Orchestrated campaigns FAQ](/help/using/orchestrated/orchestrated-campaigns-faq.md)
* Permissions: [Built-in permissions](/help/using/administration/ootb-permissions.md)
* Signals and chained campaigns: [Trigger Orchestrated campaigns using a signal](/help/using/orchestrated/trigger-orchestrated-campaign.md)
* Date field of the Incremental query activity (CJMOC-5027-400): [Incremental query](/help/using/orchestrated/activities/incremental-query.md)
* Other error code prefixes: [Error codes reference](/help/using/building-journeys/error-codes-reference.md)
* Contacting Adobe Support: [contact Adobe Support](/help/using/start/user-interface.md)

**Personas:**

* **marketer:** Can find the cause and the fix for errors returned when building, testing, scheduling, publishing, or triggering an Orchestrated campaign, grouped by feature. The campaign logs and the alerts on the canvas show the error code and message to locate the activity concerned. The page states that you note the error code, message, request ID, and campaign, journey, or activity, then contact the administrator or Adobe Support. Where: "FAQ".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Open the campaign logs to find the activity concerned by the error.
* **Success check:** The campaign logs and the alerts on the canvas show the error code and the message.
* **Previous:** Adding activities to the canvas before testing the campaign: [Create Orchestrated campaigns with Adobe Journey Optimizer](/help/using/orchestrated/orchestrate-activities.md); Scheduling the campaign before it runs: [Create and schedule Orchestrated campaigns with Journey Optimizer](/help/using/orchestrated/create-orchestrated-campaign.md)
* **Next:** Monitoring the campaign after fixing the error: [Start and monitor Orchestrated campaigns with Adobe Journey Optimizer](/help/using/orchestrated/start-monitor-campaigns.md); Checking the activity limits and other guardrails: [Orchestrated campaigns guardrails and limitations](/help/using/orchestrated/guardrails.md)

+++

<!-- ai-section-version: 1 | source-hash: 4696863a -->
