---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to define the phases and runs of an IP warmup plan, activate the runs, monitor them through statuses, the Highlights section and reports, and manage the plan by splitting a phase, re-uploading the plan or marking it as completed.

**Intents:**

* Select the campaign for each phase of an IP warmup plan and configure exclusions in the Domain groups excluded, Campaign for exclusion of profiles and Journeys for exclusion of profiles sections.
* Replace or clear the campaign of a phase, add a phase after the last phase, or delete a phase with the Delete phase button.
* Configure each run: select a schedule, set a Retry run time from the Properties icon, update the numbers of addresses and the Last engaged field with Edit run from the More actions icon, and select the Cancel activated runs in case of errors option.
* Activate runs, cancel a live run whose campaign execution has not started, and duplicate a draft, live, or completed run with Duplicate run.
* Monitor the plan on a daily basis through the Highlights section, the run statuses and the Journey Optimizer campaign reports.
* Split runs to a new phase, re-upload an IP warmup plan file, or mark the plan as completed from the More button on top right of the IP warmup plan.

**Glossary:**

* **Phase** *(product-specific)*: a part of the IP warmup plan, composed of several runs, to which you assign a single campaign.
* **Profiles targeted in previous runs** *(product-specific)*: a read-only section showing that the profiles from the previous runs of that phase are always excluded.
* **Retry run time** *(product-specific)*: a drop-down list, accessed from the Properties icon on top left next to the name of the plan, that defines a time window during which the IP warmup campaign can be executed in case there are any delays in the audience evaluation.
* **Last engaged** *(product-specific)*: a field in Edit run that targets only the users engaged with your brand over a given period, for example the last 20 days. Entering 0 disables the engagement period for a run.
* **Cancel activated runs in case of errors** *(product-specific)*: an option that cancels a run if the qualified profiles are less than the targeted profiles once the audience has been evaluated for that run.
* **Highlights section** *(product-specific)*: a section displayed once the first run is activated for a phase. It provides a quick overview of the current run and of the upcoming run, and lets you edit and activate the next run.
* **Draft** (run status): whenever a run is created, either when creating a new plan or adding a run from the user interface, it takes the Draft status.
* **Live** (run status): whenever you activate a run, it takes the Live status. It means that the system has accepted the request to schedule the run, not that the sending has started. The View status button within the table tracks how many targeted profiles actually qualified.
* **Completed** (run status): the campaign execution for this run is completed. A detailed run report tracks the email delivery status of the run, including breakdowns specific to domain groups. The Campaign associated with a Completed run is set as Stopped.
* **Cancelled** (run status): a Live run was canceled using the Cancel button.
* **Failed** (run status): an error was encountered by the system, or the campaign used for the current phase was stopped, or the Cancel activated runs in case of errors option is enabled and an error happened.

**Guardrails:**

* Only campaigns with the IP warmup plan activation option enabled are available for selection in a phase.
* Only campaigns that use the same configuration as the selected IP warmup plan are available for selection in a phase.
* A campaign already in use in another IP warmup plan cannot be selected. The same campaign can be used in multiple phases of the same plan.
* Once a run is activated, exclusions cannot be modified anymore unless you split the run to a new phase.
* Domain exclusion requires an unexecuted phase, so you might need to split a running phase to add exclusions.
* You can only exclude a custom domain group that was added to the IP warmup plan template. If it was not added, update the template with the custom domain group and re-upload the plan.
* Once the IP warmup plan is running, if you update the execution address in the email channel configuration that is used in the IP warmup campaign, the domain exclusion could fail. Do not edit the email channel configuration after the IP warmup plan has started.
* Replacing or clearing the campaign of a phase is possible only prior to activating the first run of the phase. Once a run is activated, the campaign cannot be replaced, unless you split the run to a new phase.
* Clear removes the selected campaign and also the other phase-level properties (domain groups excludes, Campaign, Journey Exclusion, and others).
* The Delete phase action is only available if no run is executed in a phase, and it cannot be undone.
* The Retry run time can be set up to 240 minutes (4 hours). Retries happen every 30 minutes until the end of the defined time window. If no time window is specified, the run is attempted at the send time and fails if the audience evaluation is not completed.
* A live run can be canceled if the campaign execution has not started.
* Each run must be activated at least 12 hours before the actual send time and before the daily batch segmentation job. Otherwise, audience evaluation may not be completed.
* A new audience composition is created for every run. With a limit of 10, users running multiple campaigns, journeys, and IP warmup plans simultaneously using published audience compositions must plan ahead to stay within this limit for parallel operations.
* When running multiple IP warmup plans concurrently, all targeting the same IP pool and domains, it is crucial to anticipate the potential consequences: for instance, if an ISP enforces a daily limit of 100 emails, running several plans targeting the same domains might surpass this threshold.
* The Mark as completed option is only available if all the runs in the plan are in Completed or Draft status. If a run is Live, the option is greyed out.

**Prerequisites and permissions:**

* An IP warmup plan must be created and the file prepared with your deliverability consultant must be uploaded before you define the phases and runs.
* To use the Journeys for exclusion of profiles option, you need to establish a relationship between the AJO Message Feedback Event and AJO Entity Record schemas, using a custom Namespace as the identity type.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Split runs to a new phase — variants: split a phase, split the run, split a running phase
* Canonical name: Cancelled (run status) — variants: canceled
* Do not confuse: "cancel a live run" ≠ "stop the sending": canceling a live run cancels the run schedule; it does not stop the sending.

**FAQ:**

* **Which audiences are created when I activate a run?** When activating the first run of a phase, an audience is created for each exclusion used (if any): `<warmupName>-Phase<phaseNo>-Audience Exclusion` for the campaign audiences excluded, `<warmupName>-Phase<phaseNo>-Domain Exclusion` for the domain groups excluded and `<warmupName>-Phase<phaseNo>-Journey Audience Exclusion` for the journey audiences excluded. When activating any run, an audience is created for the last engagement filter (`<warmupName>-Phase<phaseNo>_Run<runNo>-Engagement Filter`), an audience composition is created (`<warmupName>-Phase<phaseNo>-Run<runNo>`) and an output audience is created (`IP Warmup Audience-<warmupName>-Phase<phaseNo>-Run<runNo>`).
* **When are the audiences created by the IP warmup plan cleaned up?** The exclusion audiences and the last engagement filter audience are cleaned up after the warmup plan is marked as completed. The audience composition (and hence the output audience) is cleaned up when the next iteration is activated. The system does not create a new audience in case there is no change in the excluded campaign audiences, excluded journey audiences, domain groups or last engagement filter for subsequent phases.
* **What happens to existing runs when I re-upload an IP warmup plan?** All the previously executed runs become read-only and are not affected, no matter their status. The IP warmup plan details change as per the newly uploaded file, and the new plan is displayed under the first plan.
* **What happens when I split runs to a new phase?** A new phase is created for the remaining runs of the current phase, just after the current phase. You can then use Replace or Clear for that new phase, and exclude the previous campaign or a domain that is not performing well.
* **Can I duplicate a run?** Yes. You can duplicate any draft, live, or completed run with Duplicate run. Upon duplication, the Edit run menu appears so that you can adjust the Total target profiles and the Send time.
* **When can I mark an IP warmup plan as completed?** You can mark it as completed if your IPs were warmed up with the desired volume, if your plan is not performing well enough, or if you want to drop it to create another one.

**Troubleshooting:**

* **A run has the Failed status:** if a run fails, you can schedule another run for the next day.
* **The IP warmup plan is not performing as expected (for example, some ISPs are marking your messages as spam):** you can ask your deliverability expert to set up another IP warmup plan file and re-upload it.
* **The ISP reputation with a domain is not good after running IP warmup for some days:** you can exclude that domain group (for example, the Adobe domain group) without stopping your IP warmup plan.

**Examples:**

* Retry run time: with a send time on a given day at 9am and a retry run time of 120 minutes, the run has a window of opportunity of 2 hours (9am - 11am) to be performed in case of unexpected delays in the audience evaluation.
* Cancel activated runs in case of errors: if 1500 Gmail addresses are targeted in the run but there are only 700 Gmail qualified profiles, the run fails and takes the Failed status when the option is enabled; when the option is not enabled, the run is executed, but only the available number of profiles is targeted.
* Campaign exclusion: if you had to split Phase 1, you can exclude the campaign used in Phase 1 so that the previously contacted profiles from Phase 1 are not included in Phase 2. You can also exclude campaigns from other IP warmup plans.
* Profiles targeted in previous runs: if in Run #1 a profile got covered in the first 4800 people being targeted, the system ensures that the same profile does not receive the email in Run #2.
* Split runs to a new phase: if you select this option for Run #4, Runs #4 to #8 are moved to a new phase just after the current phase.
* Re-upload: Phase 2 of the initial plan had 9 runs and 4 runs were executed (no matter if failed, completed or canceled). After re-uploading a new plan, Phase 2 with the first 4 executed runs goes into read-only mode, and the remaining 5 runs (in draft state) are moved to a new phase (Phase 3) as per the newly uploaded plan.

**Best practices:**

* It is recommended to modify the numbers of addresses in each column of a run in consultation with your deliverability expert.
* As a best practice, it is recommended to monitor your IP warmup plan on a daily basis.
* If you delete all phases, it is recommended to re-upload the plan.
* Make sure you have scheduled enough time to allow for the audience evaluation to be executed.

**Related pages:**

* To create the IP warmup plan and upload its file: created an IP warmup plan (configuration/ip-warmup-plan.md)
* To add a custom domain group before excluding it: IP warmup plan template (configuration/ip-warmup-plan.md)
* For the execution address used by the IP warmup campaign: execution address (email/email-settings.md)
* For the email channel configuration used in the IP warmup campaign: configuration (configuration/channel-surfaces.md)
* To check the performance of IP warmup campaigns: live report (reports/campaign-live-report.md)
* To check the performance of IP warmup campaigns: Customer Journey Analytics report (reports/campaign-global-report-cja-email.md)
* To access the reports of the campaigns used by the plan: Campaigns menu (campaigns/manage-campaigns.md)
* To view the campaigns in a calendar: View in calendar (campaigns/manage-campaigns.md)
* If an IP warmup plan returns an error code: IP warmup plan errors (configuration/ip-warmup-plan-errors.md)

**Personas:**

* **admin:** Can select the campaign for each phase and exclude domain groups, campaign audiences and journey audiences from that phase. Can set a Retry run time of up to 240 minutes (4 hours) from the Properties icon. Can split runs to a new phase, re-upload an IP warmup plan, or mark the plan as completed. The page states that each run must be activated at least 12 hours before the actual send time and before the daily batch segmentation job. Where: "Guardrails".

**Onboarding:**

* **Level:** Experienced
* **First minimal step:** Select the campaign you want to associate with the first phase of the IP warmup plan.
* **Success check:** The status of the run changes to Live, meaning that the system has accepted the request to schedule the run.
* **Previous:** Before defining the phases and runs, an IP warmup plan is created and the file prepared with your deliverability consultant is uploaded: created an IP warmup plan (configuration/ip-warmup-plan.md)

+++

<!-- ai-section-version: 1 | source-hash: 99cca624 -->
