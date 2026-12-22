---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page gives fixes for the errors and warnings that Adobe Journey Optimizer returns when you configure, schedule, or activate a campaign, grouped by feature, including campaign versions and folders, channel optimization, business rules, and wave sending.

**Intents:**

* Find the meaning and the fix of a CJMCMP error code returned when you configure, schedule, or activate a campaign.
* Fix the errors and warnings that occur when you select the audience of a campaign and its identity type.
* Fix the errors that occur when you configure the action of a campaign, such as a missing or unpublished message.
* Fix the errors that occur when you schedule or activate a campaign, such as an invalid schedule or a campaign that is not approved.
* Fix the errors that occur when you turn on rapid delivery mode for a push campaign or configure a content experiment on a campaign.
* Know which details to note before you contact your administrator or Adobe Support when an error persists.
* Fix channel optimization errors by selecting a method and configuring supported outbound actions.
* Fix wave sending errors by checking wave sizes, distribution, and timing.

**Glossary:**

* **CJMCMP:** The prefix of campaign errors, followed by an error number and an HTTP status (for example CJMCMP-2000-400). *(product-specific)*
* **Warning:** A campaign error code with the status 200 (for example CJMCMP-2060-200). *(product-specific)*

**Guardrails:**

* The audience cannot be updated for an activated campaign (CJMCMP-2025-400).
* The selected audience must be evaluated before a campaign can be activated (warning CJMCMP-2060-200).
* The use of audiences and attributes from Audience Composition is currently unavailable for use with Healthcare Shield or Privacy and Security Shield (CJMCMP-2075-400).
* A new profile is not allowed for the provisioned campaign (CJMCMP-2024-400).
* Channel surfaces are deprecated: the current surface cannot be used anymore for new actions (CJMCMP-2119-400).
* Priority can only be in the range of 0-100 (hard limit), and priority is disabled for Transactional campaigns (CJMCMP-2074-400).
* The rapid delivery mode cannot be enabled for a recurring schedule (CJMCMP-2310-400), for a headless campaign (CJMCMP-2311-400), or for an experimental campaign (CJMCMP-2312-400).
* For rapid delivery, the audience segment cannot be larger than 30M (hard limit) (CJMCMP-2030-400).
* The audience composition is not available for the campaign publication in rapid delivery mode (CJMCMP-2041-400).
* Only one holdout is allowed in a content experiment (CJMCMP-2038-400).
* All actions in a campaign must use the same target identity namespace (CJMCMP-2086-400).
* Channel optimization requires at least two enabled outbound actions, with only one enabled action per outbound channel (CJMCMP-2130-400, CJMCMP-2131-400).
* Wave sending uses between 2 and 10 waves, with at least 30 minutes between wave starts.
* Wave sizes must be positive, and percentage sizes must total 100% (CJMCMP-2519-400).

**Terminology:**

* Canonical name: Object level access control — Acronym: OLAC — variants: OLAC permissions
* Canonical name: Rapid delivery mode — variants: rapid delivery

**FAQ:**

* **What should I do if the error persists after I follow the steps?** Note the error code, the message, the request ID, and the campaign, journey, or activity concerned, and keep the logs or screenshots. Then contact your administrator for a permission or access error, or contact Adobe Support with these details.
* **How do I fix CJMCMP-2025-400 (Cannot update the audience for an activated campaign)?** For a recurring Action campaign, select Modify campaign to create a new version, or duplicate the campaign, then change the audience.
* **What should I do when I get the warning CJMCMP-2060-200?** Wait until the audience is evaluated, then activate the campaign.
* **How do I fix CJMCMP-2074-400 about the priority?** Enter a priority from 0 to 100, and do not set a priority for a transactional campaign.
* **How do I fix the rapid delivery errors CJMCMP-2310-400, CJMCMP-2311-400 and CJMCMP-2312-400?** Turn off rapid delivery, or respectively change the schedule so that it does not recur, use a campaign that is not headless, or remove the experiment from the campaign.

**Troubleshooting:**

* **CJMCMP-2000-400** "The audience is required": select an audience for the campaign.
* **CJMCMP-2028-400** "Permission denied for the audience": check whether the audience carries an access label that your role does not include, and ask your administrator to add that label to your role. If access cannot be granted, select another audience.
* **CJMCMP-2031-400** "You do not have permissions to perform this action. Contact your administrator to set OLAC permissions, and try again": check the access labels set on the campaign with Manage access, and ask your administrator to add a matching label to your role.
* **CJMCMP-2061-400** "You do not have required permissions to perform this action. Contact your administrator to grant you access.": check that your role includes the permission for this action, such as Manage campaigns to edit or Publish campaigns to publish, and the access labels set on the campaign, and ask your administrator to add what is missing.
* **CJMCMP-2024-400**: turn off the Create new profiles option and select an audience of existing profiles.
* **CJMCMP-2075-400** (Audience Composition with Healthcare Shield or Privacy and Security Shield): select an audience that does not come from audience composition.
* **CJMCMP-2119-400** (channel surfaces deprecated): select a channel configuration instead of the surface.
* **CJMCMP-2104-400** "The message is required": create or select the message of the action.
* **CJMCMP-2201-400** "Message ID is required": select the message of the action.
* **CJMCMP-2202-400** "The message has not been published": publish the message, then activate the campaign.
* **CJMCMP-2105-400** "The `{channel}` channel is not allowed for the provided campaign type" and **CJMCMP-2115-400** "The `{channel}` channel bound is not allowed": select a channel that the campaign type supports.
* **CJMCMP-2017-400** "The campaign schedule is required": define the schedule of the campaign.
* **CJMCMP-2120-400** "The selected schedule is invalid and will never be fired. Please update and try again.": set a start date in the future, and an end date after the start date.
* **CJMRT-150001-400** "The schedule will never fire for `{triggerExpression}`. Please update.": update the start date, end date or frequency so that at least one execution is in the future.
* **CJMRT-150002-400** "The End time `{endTime}` must be set after the Start time `{startTime}`": set an end time later than the start time.
* **CJMCMP-2309-400** "The inbound schedule does not match with the campaign schedule": align the schedule of the action with the schedule of the campaign.
* **CJMCMP-2121-400** "The campaign is not approved": request approval, wait for it, then activate the campaign.
* **CJMCMP-2052-400** "The draft version has already been created": open the draft version from the campaign list with Open draft version.
* **CJMCMP-2030-400** "The audience segment cannot be larger than 30M for rapid delivery": select an audience of fewer than 30M profiles, or turn off rapid delivery.
* **CJMCMP-2041-400** "The audience composition is not available for the campaign publication in rapid delivery mode": select an audience that does not come from audience composition, or turn off rapid delivery.
* **CJMCMP-2019-400** "The experiment treatment is required" and **CJMCMP-2036-400** "At least one experiment treatment is required": select Add treatment to define at least one treatment for the experiment.
* **CJMCMP-2037-400** "The success metric is required": select a Success metric for the experiment.
* **CJMCMP-2038-400**: remove the extra holdout so that the experiment has only one.
* **CJMCMP-2039-400** "The treatment percentage is not allowed for the uniform allocation": remove the treatment percentages, or switch off the Distribute evenly toggle to set them.
* **CJMCMP-2040-400** "The treatment percentage is required for the custom allocation": set a percentage for each treatment, or switch on the Distribute evenly toggle.
* **CJMCMP-2058-400** "The experiment dimension entered must be an URL": enter a URL as the dimension.
* **CJMCMP-2012-400** "The campaign already has an experiment": edit the existing experiment instead of creating another one.
* **CJMCMP-2009-400** "The campaign status doesn't allow to create an experiment": create the experiment while the campaign is in draft.
* **CJMCMP-2059-400** "The experiment is not allowed": edit the existing experiment, or create the experiment while the campaign is in draft.
* **CJMCMP-2027-404**: use Select audience in the Audience tab to choose an available audience, then review the campaign again.
* **CJMCMP-2060-400**: wait for audience evaluation to finish before activation, or select an audience that has already been evaluated.
* **CJMCMP-2061-403**: ask the administrator to check role permissions and campaign access labels, and grant the missing access.
* **CJMCMP-2086-400**: select the Identity type in the Audience tab to use across the campaign, then review the actions against that selection.
* **CJMCMP-2085-400**: open Show folders and select an existing folder.
* **CJMCMP-2087-400**: for a recurring Action campaign, use Modify campaign to create a new version; for another campaign, duplicate it before editing.
* **CJMCMP-2127-400**: keep the channel configuration wanted for the action and remove the other configurations.
* **CJMCMP-2129-400**: choose Manual priority, Customer profile attribute, or AI optimized in Channel optimization.
* **CJMCMP-2130-400**: use Add action to add another outbound channel, select its configuration, and check that the actions are enabled.
* **CJMCMP-2131-400**: keep one action per channel, and remove or disable the other actions for that channel.
* **CJMCMP-2132-400**: replace the unsupported action with native Email, Push, or Mobile message and select its configuration.
* **CJMCMP-2515-400**: select an active channel rule set in Business rules.
* **CJMCMP-2517-400**: set at least 30 minutes between wave starts.
* **CJMCMP-2518-400**: with Schedule each wave, enter a start date and time for every wave in chronological order, after the action starts.
* **CJMCMP-2519-400**: with Custom distribution, enter a positive size for each wave and make percentage sizes total 100%.
* **CJMCMP-2520-400**: select Deliver campaign actions in waves, set at least 2 waves, and configure their size and timing.
* **CJMCMP-2521-400**: choose equal waves, Custom distribution, or Schedule each wave, and complete the settings for that option.
* **CJMCMP-2522-400**: review each wave size; make percentage sizes total 100%, or check that Numbers sizes cover the intended audience.
* **CJMCMP-2523-400**: keep between 2 and 10 waves and redistribute the audience.
* **CJMCMP-2524-400**: review the action schedule alongside the wave start times, then adjust the delivery window so every wave can finish before the action stops.

**Related pages:**

* For the other error code prefixes and all the support options: [error codes reference](/help/using/building-journeys/error-codes-reference.md)
* To contact Adobe Support when an error persists: [contact Adobe Support](/help/using/start/user-interface.md)
* For audience errors: [Define the Action campaign audience](/help/using/campaigns/campaign-audience.md)
* For action and channel configuration errors and rapid delivery errors: [Configure the campaign action](/help/using/campaigns/campaign-action.md)
* For schedule errors: [Schedule the Action campaign](/help/using/campaigns/campaign-schedule.md)
* For schedule and activation errors: [Review and activate the campaign](/help/using/campaigns/review-activate-campaign.md)
* For content experiment errors: [Create a content experiment](/help/using/content-management/content-experiment.md)
* To access and manage campaigns: [Access and manage campaigns](/help/using/campaigns/manage-campaigns.md)
* For API-triggered campaigns: [Work with API-triggered campaigns](/help/using/campaigns/api-triggered-campaigns.md)
* For channel optimization: [Channel optimization](/help/using/building-journeys/channel-optimization.md)
* For wave sizes and timing: [Send using waves](/help/using/delivery/send-using-waves.md)
* For business rule sets: [Work with rule sets](/help/using/conflict-prioritization/rule-sets.md)
* For the rapid delivery audience limit: [Create a push notification](/help/using/push/create-push.md)

**Personas:**

* **marketer:** Can find the cause and the fix for each CJMCMP error code that is returned when configuring, scheduling, or activating a campaign. Can wait until the audience is evaluated, then activate the campaign, when the warning CJMCMP-2060-200 appears. Can request approval, wait for it, then activate the campaign when the error CJMCMP-2121-400 appears. The page states that the audience segment cannot be larger than 30M for rapid delivery. Where: "Troubleshooting".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Find the cause and the fix for the error in the table of the feature concerned.
* **Next:** If the error persists after you follow the steps: [contact Adobe Support](/help/using/start/user-interface.md)

+++

<!-- ai-section-version: 1 | source-hash: 6875c668 -->
