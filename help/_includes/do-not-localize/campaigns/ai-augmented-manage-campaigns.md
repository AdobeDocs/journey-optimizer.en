---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to access, search, organize and operate on Journey Optimizer campaigns from the Campaigns menu, and what each campaign status means.

**Intents:**

* Browse campaigns by type from the Campaigns menu, using the Action, API triggered and Orchestration tabs.
* Search and filter the campaign list, for example to display only campaigns associated to a given channel or tag, or created during a specific date range.
* Open the folder view with the Show folders icon in the Campaigns inventory to organize campaigns.
* Use the More actions button in the campaigns inventory to view reports, edit tags, duplicate, delete or archive a campaign.
* Select multiple campaigns and apply bulk operations, including adding items to a package, moving them to a folder, editing tags, managing access and deleting.
* Create a new version of a recurring Action campaign with Modify campaign, and stop a recurring campaign with Stop campaign.

**Glossary:**

* **Draft** *(product-specific)*: Campaign status: the campaign is being edited and is not activated.
* **Scheduled** *(product-specific)*: Campaign status: the campaign is configured for a specific start date.
* **Live** *(product-specific)*: Campaign status: the campaign is activated and running. When a campaign is activated, its messages are published and the campaign is Live.
* **In review** *(product-specific)*: Campaign status for Action and API-triggered campaigns: the campaign is submitted for approval.
* **Stopped** *(product-specific)*: Campaign status: the campaign was manually stopped and cannot be reactivated.
* **Completed** *(product-specific)*: Campaign status: execution is complete. It is auto-assigned 3 days after activation, or at the end date for recurring campaigns.
* **Failed** *(product-specific)*: Campaign status for Action and API-triggered campaigns: execution failed.
* **Archived** *(product-specific)*: Campaign status: the campaign is archived. Archived campaigns can be retrieved using the dedicated filter in the list.
* **Publishing** *(product-specific)*: Campaign status for Orchestrated campaigns: the campaign is being published.
* **Draft version** *(product-specific)*: The new version of a recurring Action campaign created with Modify campaign. It has its own version ID, the current live version remains available while you work on it, and activating it replaces the live version.
* **Open draft version icon** *(product-specific)*: For Action and API-triggered campaigns, an icon next to a Live or Scheduled status that indicates that a new version has been created and has not been activated yet. Selecting the icon in the Status column opens the draft version.
* **Warning icon** *(product-specific)*: An icon that appears alongside the campaign status when an error occurs within the campaign, for example when the campaign message has not been published or the chosen configuration is incorrect. Selecting it displays information regarding the alert.

**Guardrails:**

* All archived campaigns are deleted on a rolling schedule 30 days after their last modified date.
* The Archive action is available for Completed, Stopped, and Failed campaigns.
* The Delete option is available for Draft campaigns only.
* Available campaign types depend on your license agreement and your permissions.
* Folders for journeys and campaigns are in limited availability.
* For Action and API-triggered campaigns, a published message cannot be updated directly: to change it, create a new version of the campaign, edit the draft version, then activate it.
* For Action and API-triggered campaigns, a new version can only be created from a published (Live) message; a message that is still a draft is edited directly.
* For Action and API-triggered campaigns, a published message cannot be set back to Draft.
* Stopping a campaign does not stop an ongoing sending, but it stops a scheduled sending or the next occurrences if sending is already ongoing.
* A stopped one-time campaign can be resumed only once, within a limited time after it is stopped. If you stop it again after resuming it, you cannot resume it a second time.
* For campaigns with a decision policy that includes a content experiment, a campaign version can contain a cloned decision policy and a separate experiment. Treatment assignments, including test and control group membership, may be re-segmented between versions, so do not assume assignments or results are continuous across versions.
* Assets and images are accessible in delivered content for up to 2 years (730 days) since their first publication in any fragment or inline message. Re-publishing is required after this expiry period to keep them accessible for another 2 years. A re-publication done within 730 days of the first publication does not extend the expiry of assets and images.

**Applicability:**

* The View all time report, View last 24 hours report, Edit tags, Duplicate, Delete and Archive actions apply to all campaign types.
* The Subscribe to alerts, Add to package and Open draft version actions apply to Action and API triggered campaigns only.
* The Back to draft action applies to Orchestrated campaigns only. It is available when a scheduled campaign has not yet started, or when a live campaign encounters an error before any executions are completed.

**Terminology:**

* Canonical name: API-triggered campaigns — variants: API triggered campaigns
* Canonical name: Orchestrated campaigns — variants: Orchestration (tab label)
* Canonical name: More actions button — variants: ellipsis button

**FAQ:**

* **Why do stopped, completed and archived campaigns not appear in the Action or API triggered campaign list?** By default, the list shows all campaigns with the Draft, Scheduled and Live statuses. To display stopped, completed and archived campaigns, you need to clear the filter.
* **Can I delete a Live campaign?** No. The Delete option is available for Draft campaigns only.
* **When are archived campaigns deleted?** All archived campaigns are deleted on a rolling schedule 30 days after their last modified date.
* **How do I change a published message in an Action or API-triggered campaign?** Create a new version of the campaign, edit the draft version, then activate it. Activating the draft replaces the live version.
* **Does stopping a campaign stop an ongoing sending?** No. Stopping a campaign does not stop an ongoing sending, but it stops a scheduled sending or the next occurrences if sending is already ongoing.
* **How can I reuse a stopped campaign?** A stopped campaign cannot be reactivated, except that a stopped one-time campaign can be resumed once. Duplicate it to reuse it: use the More actions button, select Duplicate, enter the name of the campaign and confirm.

**Related pages:**

* To choose your campaign type: [Choose your campaign type](/help/using/campaigns/get-started-with-campaigns.md)
* To create an Action campaign: [Create Action campaign](/help/using/campaigns/create-campaign.md)
* To create an API-triggered campaign: [Create API-triggered campaign](/help/using/campaigns/api-triggered-campaigns.md)
* To create an Orchestrated campaign: [Create Orchestrated campaign](/help/using/orchestrated/gs-orchestrated-campaigns.md)
* To activate a Draft campaign or a new version: [Review and activate a campaign](/help/using/campaigns/review-activate-campaign.md)
* To view campaign reports and measure the impact and performances of campaigns: [Campaign reports](/help/using/reports/campaign-global-report-cja.md)
* To work with folders, tags and bulk actions: [Learn how to work with folders](/help/using/start/search-filter-categorize.md)
* For the current release status of folders: [Journey Optimizer release cycle](/help/using/rn/releases.md)
* To subscribe to campaign lifecycle system alerts: [Set up alerts](/help/using/reports/alerts.md)
* To view the details and job runs of Action campaigns that target a batch audience, such as audience export and delivery jobs: [Job schedule details (Adobe Experience Platform)](https://experienceleague.adobe.com/en/docs/experience-platform/run-and-operate/job-schedules/job-schedules-details#campaign-details)
* To add a campaign to a package and export it to another sandbox: [Export campaigns to other sandboxes](/help/using/configuration/copy-objects-to-sandbox.md)
* To use Back to draft on an Orchestrated campaign: [Learn more about reverting campaigns](/help/using/orchestrated/start-monitor-campaigns.md)
* For campaigns In review that wait for approval: [Approval workflows](/help/using/test-approve/gs-approval.md)
* To view campaign schedules with journey schedules: [Learn how to use the Calendar](/help/using/start/calendar.md)
* To manage conflicts: [Conflict management guide](/help/using/conflict-prioritization/gs-conflict-prioritization.md)
* For frequency capping by channel: [Frequency capping by channel](/help/using/conflict-prioritization/channel-capping.md)
* For priority scores: [Priority scores](/help/using/conflict-prioritization/priority-scores.md)
* To manage permissions: [Manage permissions](/help/using/administration/ootb-product-profiles.md)
* Related topic when modifying an Action campaign: [Campaign properties](/help/using/campaigns/campaign-properties.md)
* Related topic when modifying an Action campaign: [Campaign actions](/help/using/campaigns/campaign-action.md)
* Related topic when modifying an Action campaign: [Campaign content](/help/using/campaigns/campaign-content.md)
* Related topic when modifying an Action campaign: [Campaign audience](/help/using/campaigns/campaign-audience.md)
* Related topic when modifying an Action campaign: [Campaign schedule](/help/using/campaigns/campaign-schedule.md)

**Personas:**

* **marketer:** Can browse campaigns by type from the Campaigns menu, then search and filter the campaign list. Can open the folder view with the Show folders icon to organize campaigns. Can use the More actions button to view reports, edit tags, duplicate, delete or archive a campaign. Can create a new version of a recurring Action campaign with Modify campaign, then activate it. Can stop a recurring campaign with Stop campaign. The page states that the Delete option is available for Draft campaigns only. Where: "Campaign operations".

**Onboarding:**

* **Level:** Beginner
* **First minimal step:** Open the Campaigns menu and select the Action tab to access the list of Action campaigns.
* **Success check:** By default, the list shows all campaigns with the Draft, Scheduled, and Live statuses.
* **Next:** Once your changes to the new version of a recurring Action campaign are ready, to activate it: [Review and activate a campaign](/help/using/campaigns/review-activate-campaign.md)

+++

<!-- ai-section-version: 1 | source-hash: d8e8a304 -->
