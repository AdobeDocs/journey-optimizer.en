---
solution: Journey Optimizer
product: journey optimizer
title: Campaign errors
description: Learn what common errors mean when you configure, schedule, and activate Action and API-triggered campaigns in Adobe Journey Optimizer, and how to fix them
feature: Campaigns, Experimentation
topic: Content Management
role: User
level: Intermediate
keywords: error, troubleshooting, campaign, audience, schedule, experiment, rapid delivery
---
# Campaign errors {#campaign-errors}

>[!BEGINSHADEBOX]

**On this page:** Find the cause and the fix for the errors and warnings that [!DNL Adobe Journey Optimizer] returns when you configure, schedule, or activate a campaign, grouped by feature.

>[!ENDSHADEBOX]

Campaign errors use the prefix **CJMCMP**, followed by an error number and an HTTP status. Codes with the status 200 are warnings. For the other error code prefixes, see the [error codes reference](../building-journeys/error-codes-reference.md).

If the error persists after you follow the steps, note the error code, the message, the request ID, and the campaign, journey, or activity concerned, and keep the logs or screenshots. Then contact your administrator for a permission or access error, or [contact Adobe Support](../start/user-interface.md#support-ticket-guidelines) with these details. For all the support options, see [Getting support](../building-journeys/error-codes-reference.md#getting-support).

## Audience {#audience}

These errors and warnings occur when you select the audience of a campaign and its identity type.

See also [Define the Action campaign audience](campaign-audience.md).

| Error code | Message | How to fix |
|---|---|---|
| **CJMCMP-2000-400** | The audience is required | Select an audience for the campaign. [Learn more](campaign-audience.md) |
| **CJMCMP-2025-400** | Cannot update the audience for an activated campaign | For a recurring Action campaign, click **[!UICONTROL Modify campaign]** to create a new version, or duplicate the campaign, then change the audience. [Learn more](manage-campaigns.md#modify) |
| **CJMCMP-2028-400** | Permission denied for the audience | Check whether the audience carries an access label that your role does not include, and ask your administrator to add that label to your role. If access cannot be granted, select another audience. [Learn more](../administration/attribute-based-access.md) |
| **CJMCMP-2031-400** | You do not have permissions to perform this action. Contact your administrator to set OLAC permissions, and try again | Check the access labels set on the campaign with **[!UICONTROL Manage access]**, and ask your administrator to add a matching label to your role. [Learn more](../administration/object-based-access.md) |
| **CJMCMP-2061-400** | You do not have required permissions to perform this action. Contact your administrator to grant you access. | Check that your role includes the permission for this action, such as **[!DNL Manage campaigns]** to edit or **[!DNL Publish campaigns]** to publish, and the access labels set on the campaign, and ask your administrator to add what is missing. [Learn more](../administration/object-based-access.md) |
| **CJMCMP-2060-200** | The selected audience has not been evaluated yet. The audience must be evaluated before a campaign can be activated | Warning. Wait until the audience is evaluated, then activate the campaign. [Learn more](campaign-audience.md) |
| **CJMCMP-2075-400** | The use of audiences and attributes from Audience Composition is currently unavailable for use with Healthcare Shield or Privacy and Security Shield | Select an audience that does not come from audience composition. [Learn more](campaign-audience.md) |
| **CJMCMP-2024-400** | A new profile is not allowed for the provisioned campaign | Turn off the **[!UICONTROL Create new profiles]** option and select an audience of existing profiles. [Learn more](api-triggered-campaign-audience.md) |
| **CJMCMP-2027-404** | The campaign audience is incorrect. Select another audience and try again. | In the **[!UICONTROL Audience]** tab, use **[!UICONTROL Select audience]** to choose an available audience, then review the campaign again. [Learn more](campaign-audience.md#action-campaign-audience) |
| **CJMCMP-2060-400** | The selected audience hasn't been evaluated yet. Evaluate the audience, then activate the campaign. | Wait for audience evaluation to finish before you activate the campaign, or select an audience that has already been evaluated. [Learn more](campaign-audience.md#action-campaign-audience) |
| **CJMCMP-2061-403** | You do not have required permissions to perform this action. Contact your administrator to grant you access. | Ask your administrator to check the permissions of your role and the access labels on the campaign, and grant the missing access. [Learn more](../administration/object-based-access.md#prereq-labels) |
| **CJMCMP-2086-400** | All actions in a campaign must use the same target identity namespace. Update the actions and try again. | In the **[!UICONTROL Audience]** tab, select the **[!UICONTROL Identity type]** to use across the campaign, then review the actions against that selection. [Learn more](campaign-audience.md#action-campaign-audience) |

## Campaign versions and folders {#versions-folders}

These errors occur when you edit a campaign version or organize campaigns in folders.

See also [Access and manage campaigns](manage-campaigns.md).

| Error code | Message | How to fix |
|---|---|---|
| **CJMCMP-2085-400** | The folder ID is incorrect. Select another folder and try again. | Open the folder view with **[!UICONTROL Show folders]** and select an existing folder for the campaign. [Learn more](manage-campaigns.md#folders) |
| **CJMCMP-2087-400** | This campaign doesn't have an editable draft version. Create a draft and try again. | For a recurring Action campaign, click **[!UICONTROL Modify campaign]** to create a new version. For another campaign, duplicate it before editing. [Learn more](manage-campaigns.md#modify-an-action-campaign) |

## Action and channel configuration {#action}

These errors occur when you configure the action of a campaign.

See also [Configure the campaign action](campaign-action.md).

| Error code | Message | How to fix |
|---|---|---|
| **CJMCMP-2119-400** | Channel surfaces are now deprecated. The current surface cannot be used anymore for new actions. Please select a channel configuration instead | Select a channel configuration instead of the surface. [Learn more](campaign-action.md) |
| **CJMCMP-2104-400** | The message is required | Create or select the message of the action. [Learn more](campaign-action.md) |
| **CJMCMP-2201-400** | Message ID is required | Select the message of the action. [Learn more](campaign-action.md) |
| **CJMCMP-2202-400** | The message has not been published | The message is not published. Publish the message, then activate the campaign. [Learn more](review-activate-campaign.md) |
| **CJMCMP-2105-400** | The {channel} channel is not allowed for the provided campaign type | Select a channel that the campaign type supports. [Learn more](campaign-action.md) |
| **CJMCMP-2115-400** | The {channel} channel bound is not allowed | Select a channel that the campaign type supports. [Learn more](campaign-action.md) |
| **CJMCMP-2074-400** | Priority can only be in the range of 0-100. Priority is disabled for Transactional campaigns. | Enter a priority from 0 to 100. Do not set a priority for a transactional campaign. [Learn more](campaign-action.md#action-campaign-action) |
| **CJMCMP-2127-400** | An action can have only one configuration. Remove the extra configurations and try again. | In the **[!UICONTROL Actions]** tab, keep the channel configuration you want to use for the action and remove the other configurations. [Learn more](campaign-action.md#action-campaign-action) |

## Channel optimization {#channel-optimization}

These errors occur when you configure multiple outbound actions for channel optimization.

See also [Channel optimization](../building-journeys/channel-optimization.md).

| Error code | Message | How to fix |
|---|---|---|
| **CJMCMP-2129-400** | A selection method is required when channel optimization is turned on. Select a method and try again. | In the **[!UICONTROL Channel optimization]** section, choose **[!UICONTROL Manual priority]**, **[!UICONTROL Customer profile attribute]**, or **[!UICONTROL AI optimized]**. [Learn more](../building-journeys/channel-optimization.md#optimization-modes) |
| **CJMCMP-2130-400** | Channel optimization requires at least 2 enabled outbound actions. Add or enable an action and try again. | In the **[!UICONTROL Actions]** tab, click **[!UICONTROL Add action]** to add another outbound channel, select its configuration, and check that the actions are enabled. [Learn more](../building-journeys/channel-optimization.md#configure) |
| **CJMCMP-2131-400** | Only one enabled action per outbound channel is allowed. Disable or remove the duplicate action. | In the **[!UICONTROL Actions]** tab, keep the action you want to use for each channel and remove or disable the other actions for that channel. [Learn more](../building-journeys/channel-optimization.md#configure) |
| **CJMCMP-2132-400** | This channel isn't supported for channel optimization. Remove the action or select another channel. | Replace the unsupported action with native Email, Push, or Mobile message, and select a channel configuration for it. [Learn more](../building-journeys/channel-optimization.md#limitations) |

## Business rules {#business-rules}

These errors occur when you select a business rule set for a campaign.

See also [Work with rule sets](../conflict-prioritization/rule-sets.md).

| Error code | Message | How to fix |
|---|---|---|
| **CJMCMP-2515-400** | The selected business rule is incorrect. Select another business rule and try again. | In the **[!UICONTROL Business rules]** drop-down list, select an active channel rule set for the action. [Learn more](campaign-action.md#action-campaign-action) |

## Schedule and approval {#schedule}

These errors occur when you schedule or activate a campaign.

See also [Schedule the Action campaign](campaign-schedule.md) and [Review and activate the campaign](review-activate-campaign.md).

| Error code | Message | How to fix |
|---|---|---|
| **CJMCMP-2017-400** | The campaign schedule is required | Define the schedule of the campaign. [Learn more](campaign-schedule.md) |
| **CJMCMP-2120-400** | The selected schedule is invalid and will never be fired. Please update and try again. | Set a start date in the future, and an end date after the start date. [Learn more](campaign-schedule.md) |
| **CJMRT-150001-400** | The schedule will never fire for {triggerExpression}. Please update. | Update the start date, end date or frequency so that at least one execution is in the future. [Learn more](campaign-schedule.md) |
| **CJMRT-150002-400** | The End time {endTime} must be set after the Start time {startTime} | Set an end time later than the start time. [Learn more](campaign-schedule.md#set-an-end-date) |
| **CJMCMP-2309-400** | The inbound schedule does not match with the campaign schedule | Align the schedule of the action with the schedule of the campaign. [Learn more](campaign-schedule.md) |
| **CJMCMP-2121-400** | The campaign is not approved | The campaign is not approved. Request approval, wait for it, then activate the campaign. [Learn more](../test-approve/gs-approval.md) |
| **CJMCMP-2052-400** | The draft version has already been created | Open the draft version from the campaign list with **[!UICONTROL Open draft version]**. [Learn more](manage-campaigns.md#statuses) |

## Wave sending {#waves}

These errors occur when you configure wave sizes or the timing of an Action campaign.

See also [Send using waves](../delivery/send-using-waves.md).

| Error code | Message | How to fix |
|---|---|---|
| **CJMCMP-2517-400** | An interval between waves is required for interval scheduling. Set the interval and try again. | Set the interval between wave starts in the wave schedule. Use at least 30 minutes between starts. [Learn more](../delivery/send-using-waves.md#equal-waves) |
| **CJMCMP-2518-400** | Wave dates are missing or out of order. Schedule each wave after the action start and the previous wave. | With **[!UICONTROL Schedule each wave]**, enter a start date and time for every wave in chronological order, after the action starts. [Learn more](../delivery/send-using-waves.md#custom-schedule) |
| **CJMCMP-2519-400** | Wave sizes must be greater than 0, and percentages must add up to 100. Update the sizes and try again. | With **[!UICONTROL Custom distribution]**, enter a positive size for each wave. For percentage sizes, adjust the distribution to total 100%. [Learn more](../delivery/send-using-waves.md#custom-distribution) |
| **CJMCMP-2520-400** | The wave schedule doesn't contain any waves. Add at least one wave and try again. | In the **[!UICONTROL Schedule]** tab, select **[!UICONTROL Deliver campaign actions in waves]**, set at least 2 waves, and configure their size and timing. [Learn more](../delivery/send-using-waves.md#configure-wave-sending) |
| **CJMCMP-2521-400** | The wave schedule mode is incorrect. Select another mode and try again. | Choose equal waves, **[!UICONTROL Custom distribution]**, or **[!UICONTROL Schedule each wave]**, then complete the settings for that option. [Learn more](../delivery/send-using-waves.md#wave-options) |
| **CJMCMP-2522-400** | The wave schedule distribution is incorrect. Fix the distribution and try again. | With **[!UICONTROL Custom distribution]**, review the size of each wave. For percentages, make the total 100%; for **[!UICONTROL Numbers]**, check that the sizes cover the intended audience. [Learn more](../delivery/send-using-waves.md#custom-distribution) |
| **CJMCMP-2523-400** | A wave schedule can have up to 10 waves. Reduce the number of waves and try again. | In the **[!UICONTROL Schedule]** tab, keep between 2 and 10 waves and redistribute the audience across them. [Learn more](../delivery/send-using-waves.md#limitations-guardrails) |
| **CJMCMP-2524-400** | The last wave ends after the action end date. Move the waves earlier or extend the end date. | Review the action schedule alongside the wave start times, then adjust the delivery window so every wave can finish before the action stops. [Learn more](../delivery/send-using-waves.md#custom-schedule) |

## Rapid delivery {#rapid}

These errors occur when you turn on rapid delivery mode for a push campaign.

See also [Enable Rapid delivery mode](campaign-action.md).

| Error code | Message | How to fix |
|---|---|---|
| **CJMCMP-2310-400** | The rapid delivery mode cannot be enabled for a recurring schedule | Turn off rapid delivery, or change the schedule so that it does not recur. [Learn more](campaign-action.md) |
| **CJMCMP-2311-400** | The rapid delivery mode cannot be enabled for a headless campaign | Turn off rapid delivery, or use a campaign that is not headless. [Learn more](campaign-action.md) |
| **CJMCMP-2312-400** | The rapid delivery mode cannot be enabled for an experimental campaign | Turn off rapid delivery, or remove the experiment from the campaign. [Learn more](campaign-action.md) |
| **CJMCMP-2030-400** | The audience segment cannot be larger than 30M for rapid delivery | Select an audience of fewer than 30M profiles, or turn off rapid delivery. [Learn more](../push/create-push.md#rapid-delivery) |
| **CJMCMP-2041-400** | The audience composition is not available for the campaign publication in rapid delivery mode | Select an audience that does not come from audience composition, or turn off rapid delivery. [Learn more](campaign-action.md) |

## Content experiments {#experiment}

These errors occur when you configure a content experiment on a campaign.

See also [Create a content experiment](../content-management/content-experiment.md).

| Error code | Message | How to fix |
|---|---|---|
| **CJMCMP-2019-400** | The experiment treatment is required | Click **[!UICONTROL Add treatment]** to define at least one treatment for the experiment. [Learn more](../content-management/content-experiment.md#treatment-experiment) |
| **CJMCMP-2036-400** | At least one experiment treatment is required | Click **[!UICONTROL Add treatment]** to define at least one treatment for the experiment. [Learn more](../content-management/content-experiment.md#treatment-experiment) |
| **CJMCMP-2037-400** | The success metric is required | Select a **[!UICONTROL Success metric]** for the experiment. [Learn more](../content-management/content-experiment.md#configure-experiment) |
| **CJMCMP-2038-400** | Only one holdout is allowed | Remove the extra holdout so that the experiment has only one. [Learn more](../content-management/content-experiment.md) |
| **CJMCMP-2039-400** | The treatment percentage is not allowed for the uniform allocation | Remove the treatment percentages, or switch off the **[!UICONTROL Distribute evenly]** toggle to set them. [Learn more](../content-management/content-experiment.md#configure-experiment) |
| **CJMCMP-2040-400** | The treatment percentage is required for the custom allocation | Set a percentage for each treatment, or switch on the **[!UICONTROL Distribute evenly]** toggle. [Learn more](../content-management/content-experiment.md#configure-experiment) |
| **CJMCMP-2058-400** | The experiment dimension entered must be an URL | Enter a URL as the dimension. [Learn more](../content-management/content-experiment.md#configure-experiment) |
| **CJMCMP-2012-400** | The campaign already has an experiment | Edit the existing experiment instead of creating another one. [Learn more](../content-management/content-experiment.md) |
| **CJMCMP-2009-400** | The campaign status doesn't allow to create an experiment | Create the experiment while the campaign is in draft. [Learn more](../content-management/content-experiment.md) |
| **CJMCMP-2059-400** | The experiment is not allowed | Edit the existing experiment, or create the experiment while the campaign is in draft. [Learn more](../content-management/content-experiment.md) |

## Related topics {#related}

* [Access and manage campaigns](manage-campaigns.md)
* [Review and activate an Action campaign](review-activate-campaign.md)
* [Work with API-triggered campaigns](api-triggered-campaigns.md)
* [Error codes reference](../building-journeys/error-codes-reference.md)

{{$include /help/_includes/do-not-localize/campaigns/ai-augmented-campaign-errors.md}}
