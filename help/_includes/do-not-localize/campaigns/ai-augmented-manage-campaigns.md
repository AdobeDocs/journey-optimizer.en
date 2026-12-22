---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to access, search, organize, and manage Action, API-triggered, and Orchestrated campaigns in Journey Optimizer, including campaign statuses, operations, versions, stopping, archiving, deleting, and duplicating.

**Intents:**

* Browse campaigns by type from the Campaigns menu and find them with the search bar, filters, and folders.
* Understand what each campaign status means and which next actions it allows.
* Perform operations from the More actions button, such as reports, tags, duplicate, delete, archive, alerts, and packages.
* Modify a recurring Action campaign by creating a new version, then activate it.
* Stop a recurring Action campaign.
* Archive, delete, or duplicate a campaign.

**Glossary:**

* **Campaigns inventory** *(product-specific)*: the list of campaigns available from the Campaigns menu, with one tab per campaign type (Action, API triggered, Orchestration) and a More actions button to perform operations on campaigns.
* **Draft** *(product-specific)*: status of a campaign that is being edited and not activated.
* **Scheduled** *(product-specific)*: status of a campaign configured for a specific start date.
* **Live** *(product-specific)*: status of a campaign that is activated and running.
* **In review** *(product-specific)*: status of a campaign submitted for approval.
* **Stopped** *(product-specific)*: status of a campaign that was manually stopped and cannot be reactivated, except that a one-time campaign can be resumed once.
* **Completed** *(product-specific)*: status of a campaign whose execution is complete. It is auto-assigned 3 days after activation, or at the end date for recurring campaigns.
* **Failed** *(product-specific)*: status of a campaign whose execution failed.
* **Archived** *(product-specific)*: status of an archived campaign.
* **Publishing** *(product-specific)*: status of an Orchestrated campaign that is being published.
* **Draft version** *(product-specific)*: the new version of a campaign created with Modify campaign. It has its own version ID, and the current live version remains available while you work on it.
* **Open draft version** *(product-specific)*: the action, and the icon next to a Live or Scheduled status, that indicates a new version has been created and has not been activated yet, and gives access to that draft version.
* **Back to draft** *(product-specific)*: the action that unpublishes an Orchestrated campaign and reverts it to draft status for error recovery.
* **Error indicator** *(product-specific)*: a warning icon that appears alongside a campaign's status when an error occurs within the campaign.

**Guardrails:**

* All archived campaigns are deleted on a rolling schedule 30 days after their last modified date.
* Archive is available for Completed, Stopped, and Failed campaigns.
* Delete is available for Draft campaigns only.
* Back to draft is available when a scheduled campaign has not yet started, or when a live campaign encounters an error before any executions are completed.
* Stopping a campaign does not stop an ongoing sending, but it stops a scheduled sending or the next occurrences if sending is already ongoing.
* A stopped one-time campaign can be resumed only within a limited time after it is stopped. If you stop it again after resuming it, you cannot resume it a second time.
* Activating the draft version replaces the live version of the campaign.
* For Action and API-triggered campaigns, a published message cannot be updated directly and cannot be set back to Draft. A new version can only be created from a published (Live) message; a message that is still a draft is edited directly.
* For campaigns with a decision policy that includes a content experiment, a campaign version can contain a cloned decision policy and a separate experiment. Treatment assignments, including test and control group membership, may be re-segmented between versions, so do not assume assignments or results are continuous across versions. Account for the version boundary when interpreting experiment results.
* Assets and images are accessible in delivered content for up to 2 years (730 days) since their first publication in any fragment or inline message. Re-publishing is required after this period to keep them accessible for another 2 years. A re-publication done within 730 days of the first publication does not extend the expiry.
* Folders for journeys and campaigns are in limited availability.

**Prerequisites and permissions:**

* The campaign types available in the Campaigns menu depend on your license agreement and your permissions.

**Applicability:**

* View all time report, View last 24 hours report, Edit tags, Duplicate, Delete, and Archive: apply to all campaign types.
* Subscribe to alerts, Add to package, and Open draft version: apply to Action and API triggered campaigns only.
* Back to draft: applies to Orchestrated campaigns only.
* In review and Failed statuses: apply to Action and API-triggered campaigns, not to Orchestrated campaigns.
* Publishing status: applies to Orchestrated campaigns only.
* Job schedules view in Adobe Experience Platform: applies to Action campaigns that target a batch audience.

**Terminology:**

* Canonical name: API-triggered campaigns — variants: API triggered campaigns.
* Canonical name: More actions button — variants: ellipsis button.
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Platform.
* Do not confuse: "Draft" (a campaign status) ≠ "draft version" (a new version of an activated campaign that has not been activated yet).
* Do not confuse: "Back to draft" (Orchestrated campaigns) ≠ creating a new version of the campaign (Action and API-triggered campaigns).
* Do not confuse: "Archive" ≠ "Delete". Archived campaigns can be retrieved using the dedicated filter in the list.

**FAQ:**

* **Why do I not see my stopped, completed, or archived campaigns in the list?** For Action and API triggered campaigns, the list shows Draft, Scheduled, and Live campaigns by default. To display stopped, completed, and archived campaigns, you need to clear the filter.
* **How do I change a Live Action campaign?** Open it and select Modify campaign to create a new version, edit the draft version, then activate it. Activating the draft replaces the live version.
* **Can I delete a campaign that is Live or Completed?** No. Delete is available for Draft campaigns only. You can archive Completed, Stopped, and Failed campaigns instead.
* **What happens to archived campaigns?** They are deleted on a rolling schedule 30 days after their last modified date. Until then, they can be retrieved using the dedicated filter in the list.
* **How do I execute an Orchestrated campaign that has been stopped?** Select Duplicate from the More actions button, enter the name of the campaign, and confirm.
* **Does stopping a campaign stop a sending in progress?** No. It stops a scheduled sending or the next occurrences, but not an ongoing sending.

**Troubleshooting:**

* **Warning icon alongside the campaign status:** an error occurred within the campaign, for example the campaign message has not been published or the chosen configuration is incorrect. Select the icon to display information regarding the alert.
* **Failed status:** the execution failed. Check logs, fix issues, duplicate the campaign to retry, or archive it.

**Examples:**

* Filter campaigns to display only those associated to a given channel or tag, or those created during a specific date range.
* Duplicate an Orchestrated campaign that has been stopped in order to execute it again.

**Related pages:**

* To choose a campaign type: [Choose your campaign type](/help/using/campaigns/get-started-with-campaigns.md)
* To create an Action campaign: [Create Action campaign](/help/using/campaigns/create-campaign.md)
* To create an API-triggered campaign: [Create API-triggered campaign](/help/using/campaigns/api-triggered-campaigns.md)
* To create an Orchestrated campaign: [Create Orchestrated campaign](/help/using/orchestrated/gs-orchestrated-campaigns.md)
* To activate a campaign or a new version: [Review and activate a campaign](/help/using/campaigns/review-activate-campaign.md)
* To view campaign performance: [Campaign reports](/help/using/reports/campaign-global-report-cja.md)
* To work with folders, tags, and bulk actions: [Learn how to work with folders](/help/using/start/search-filter-categorize.md)
* To check the release status of folders: [Journey Optimizer release cycle](/help/using/rn/releases.md)
* To subscribe a campaign to system alerts: [Learn more about system alerts](/help/using/reports/alerts.md)
* To export a campaign to another sandbox: [Learn how to export objects](/help/using/configuration/copy-objects-to-sandbox.md)
* To revert an Orchestrated campaign to draft: [Learn more about reverting campaigns](/help/using/orchestrated/start-monitor-campaigns.md)
* For campaigns In review: [approval](/help/using/test-approve/gs-approval.md)
* To view campaign schedules with journey schedules: [Learn how to use the Calendar](/help/using/start/calendar.md)
* To manage conflicts: [Conflict management guide](/help/using/conflict-prioritization/gs-conflict-prioritization.md)
* To configure campaign properties: [Campaign properties](/help/using/campaigns/campaign-properties.md)
* To configure campaign actions: [Campaign actions](/help/using/campaigns/campaign-action.md)
* To design campaign content: [Campaign content](/help/using/campaigns/campaign-content.md)
* To select the campaign audience: [Campaign audience](/help/using/campaigns/campaign-audience.md)
* To schedule a campaign: [Campaign schedule](/help/using/campaigns/campaign-schedule.md)
* To list, search, filter, and count your Orchestrated campaigns with the Orchestrated Campaign Workflow skill: [Coworker for campaigns](/help/using/campaigns/campaigns-coworker-skills.md#orchestrated-campaign-workflow)

**Personas:**

* **marketer:** Can browse Action, API triggered, and Orchestration campaigns from the Campaigns menu, and find them with the search bar, filters, and folders. From the More actions button, the marketer can view reports, edit tags, duplicate campaigns, archive Completed, Stopped, and Failed campaigns, and delete Draft campaigns. The marketer can also select Modify campaign to create a new version of a recurring Action campaign, or select Stop campaign to stop it. The page states that all archived campaigns are deleted on a rolling schedule 30 days after their last modified date. Where: "Campaign operations".

**Onboarding:**

* **Level:** Beginner
* **First minimal step:** Open the Campaigns menu and select the Action, API triggered, or Orchestration tab to browse campaigns by type.
* **Success check:** After you duplicate a campaign, the campaign is created and added to the campaign list.
* **Next:** When the changes to the draft version of an Action campaign are ready, activate the new version: [Review and activate a campaign](/help/using/campaigns/review-activate-campaign.md)

+++

<!-- ai-section-version: 1 | source-hash: f6598137 -->
