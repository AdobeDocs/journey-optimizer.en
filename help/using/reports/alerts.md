---
solution: Journey Optimizer
product: journey optimizer
title: Access and subscribe to system alerts
description: Learn how to access, subscribe to, and manage system alerts in Adobe Journey Optimizer. Monitor journey and campaign lifecycle, custom action errors, profile issues, and email deliverability with proactive alert notifications.
feature: Journeys, Campaigns, Alerts, Monitoring
topic: Administration
role: User
level: Intermediate
exl-id: 0855ca5b-c7af-41c4-ad51-bed820ae5ecf
TQID: 'https://experienceleague.adobe.com/W7M7wDP69oM-fT5nbS2YqVIK9QhBgJhNGy-G0ontmQ4'
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: b49ca41f-eb7a-4f4b-abeb-a97c06fd0c04
    internal-label: Track and monitor
  - id: d998adac-2f81-400b-a669-d07bb196e4eb
    internal-label: Journeys
  - id: a653cc2e-bc85-4353-a306-399e5b247978
    internal-label: Journey Optimizer campaigns
subfeature_v2:
  - id: d145add9-d5b9-481b-aa8a-e15e6bb7f813
    internal-label: Performance monitoring
  - id: a7289281-9ae4-47b1-b8cf-4028b98af776
    internal-label: Deliverability
  - id: b5afe8bf-bda6-41b5-ba06-922638872d63
    internal-label: Metrics catalog
  - id: f8438d07-70d4-4505-9b79-dd9fb0f1c59f
    internal-label: Alerts
  - id: 9bb4b199-a2fd-5580-9021-eafbab678ff5
    internal-label: Monitoring
role_v2:
  - id: b69b2659-1057-424e-8fc5-ed9e016dc554
    internal-label: User
level_v2:
  - id: b5a62a22-46f7-4f0d-b151-3fc640bef588
    internal-label: Intermediate
topic_v2:
  - id: aa2f3246-cb95-4b30-8899-fdf7d73550cc
    internal-label: Reporting
  - id: bce87dde-a4ab-44c9-8a18-ad66e4ddb377
    internal-label: Customer experience
  - id: c1579802-ddd4-4214-8a91-97b2066abe11
    internal-label: Troubleshooting
  - id: eddd9b14-83bd-4ff4-9072-54a4a484abb7
    internal-label: Administration
---
# Access and subscribe to system alerts {#alerts}

>[!BEGINSHADEBOX]

**On this page:** Learn how to access, subscribe to, and manage system alerts in Adobe Journey Optimizer to proactively monitor journey and campaign lifecycle events, custom action errors, profile issues, and email deliverability.

>[!ENDSHADEBOX]

## Overview

Alerts are automated notifications that help you monitor and troubleshoot issues in Adobe Journey Optimizer. They provide real-time awareness of potential problems in your journeys, campaigns, and channel configurations, enabling you to take corrective action before customer experiences are impacted.

Adobe Journey Optimizer provides two types of alerts:

* **In-canvas validation alerts**: When building journeys and campaigns, use the **Alerts** button in the canvas to identify and resolve configuration errors before publishing. Learn how to [troubleshoot your journeys](../building-journeys/troubleshooting.md) and review your campaigns: [Action campaigns](../campaigns/review-activate-campaign.md) | [API-triggered campaigns](../campaigns/review-activate-api-triggered-campaign.md) | [Orchestrated campaigns](../orchestrated/start-monitor-campaigns.md).

* **System monitoring alerts** (detailed on this page): Receive proactive notifications when operational thresholds are exceeded or issues are detected in live journeys and channel configurations, and when important campaign lifecycle events occur (activation, delivery, stop, and related failures). System alerts monitor metrics such as error rates, profile discards, anomalous journey traffic, and email deliverability issues, in addition to those campaign events.

  **Key benefits of system alerts:**

  * Proactive issue detection before customer impact
  * Automated monitoring of journey performance and health
  * Early warning for email deliverability problems
  * Reduced time to identify and resolve operational issues

## How system alerts work

Alerts are sent via email and/or in-app notifications in the Journey Optimizer notification center (bell icon in the top-right corner). Configure your preferred delivery channels in your [Adobe Experience Cloud Preferences](../start/user-interface.md#in-product-uc).

![Notifications tab of the notification center with alert notifications](assets/alert-pulse.png)

Journey Optimizer provides both one-time alerts (informational events like "journey published") and repeating alerts (monitoring thresholds). Repeating alerts continue evaluating and notifying until the condition is resolved.

To prevent notification fatigue from fluctuating values, alerts automatically resolve after 1 hour even if the condition persists. This prevents continuous notifications when metrics hover around threshold values.

Alert lifecycle:

1. **Triggering**: The alert triggers when its specific condition is met (e.g., error rate exceeds 20%)
2. **Notification**: All subscribed users receive notifications via their configured channels
3. **Monitoring**: The alert continues to monitor the condition at regular intervals
4. **Resolution**: When the condition is resolved, subscribers receive a "Resolved" notification

For the **Journey Anomaly Detected** and **Custom action error rate exceeded** alerts, [AI Recommendations](../start/user-interface.md#cx-enterprise-coworker) can also surface a card on the Journey Optimizer home page, with the analysis already prepared in Coworker by the [Journey Analyze](../building-journeys/journeys-coworker-skills.md#journey-analyze-alerts) skill (Limited Availability).

System alerts can be managed from the **[!UICONTROL Alerts]** menu under **[!UICONTROL Administration]**. Adobe Experience Platform provides several predefined alert rules that you can enable, including [!DNL Adobe Journey Optimizer]-specific alerts for journeys and channel configurations.

## Prerequisites

Before working with alerts:

* **Permissions**: You need specific permissions to view and manage alerts. See [required permissions in Adobe Experience Platform](https://experienceleague.adobe.com/docs/experience-platform/observability/alerts/overview.html#permissions){target="_blank"}.

* **Sandbox awareness**: Alert subscriptions are sandbox-specific. When you subscribe to alerts, they apply only to the current sandbox. When a sandbox is reset, all alert subscriptions are also reset.

* **Notification preferences**: Configure how you receive alerts (email and/or in-app) in your [Adobe Experience Cloud Preferences](../start/user-interface.md#in-product-uc).

## Available alerts {#available-alerts}

Journey Optimizer provides pre-configured alert rules that monitor specific aspects of your journeys, campaigns, and channel configurations. You do not need to create these alerts - they are available out-of-the-box and can be enabled through subscription.

**To access the alerts list:**

Navigate to **[!UICONTROL Administration]** > **[!UICONTROL Alerts]** in the left menu. The **Browse** tab displays all pre-configured alerts available for Journey Optimizer.

![Browse tab of the Alerts page with the list of pre-configured alerts](assets/updated-alerts-list.png){width=60%}

Browse the tabs below to review journey, campaign, and channel configuration alerts. Select an alert name in a tab to expand its full description.

>[!BEGINTABS]

>[!TAB Journey alerts]

All journey notifications available in the user interface are listed in this tab. Select an alert name to expand its full description and guidance.

➡️ [Learn more about alert delivery](#subscribe-alerts) | [Learn how to manage alert subscriptions](#subscribe-alerts) | [Learn how to monitor and resolve journey issues](../building-journeys/troubleshooting-execution.md)

>[!CAUTION]
>
>Adobe Journey Optimizer specific alerts apply only to **live** journeys. Alerts are not triggered for journeys in test mode.

+++ Read Audience trigger unsuccessful

This alert warns you if a **Read Audience** activity has not processed any profile 10 mins after scheduled time of execution. This failure can be caused by technical issues, or because the audience is empty. If this failure is caused by technical issues, be aware that retries can still happen, depending on the type of issue (e.g., if the export job creation has failed, we will retry every 10mn for 1h max).

Alerts on **Read Audience** activities only apply to recurring journeys. **Read Audience** activities in live journeys that have a schedule to run **Once** or **As soon as possible** are ignored.

Alerts on **Read Audience** are resolved when a profile enters the **Read Audience** node, or after 1 hour.

The I/O event subscription name corresponding to the **Read Audience Trigger Unsuccessful** alert is **Journey read audience Delays, Failures and Errors**.

To troubleshoot **Read Audience** alerts, check your audience count in the Experience Platform interface.

➡️ [Configure Read Audience](../building-journeys/read-audience.md)

➡️ [Define and use audiences](../audience/about-audiences.md)

+++

+++ Profile discard rate exceeded

This alert warns you if the ratio of profile discards to entered profiles over the last 5 minutes exceeded threshold. The default threshold is set to 20% but you can define a custom threshold. On a journey with few entries in a 5-minute window, a single discard can exceed the threshold.

Click the name of the alert to check the alert details and configuration.

![Alerts page with the details panel of a selected alert](assets/profile-discard-alert.png)

There are several reasons a profile could be discarded, which will inform the method of troubleshooting. Some common reasons are listed below:

* Profile discarded at entry because it is already live in that unitary journey. To solve this, ensure that the profile has enough time to exit the journey before the next event arrives for that profile.
* Identity is not set for the profile or the namespace used by the read audience journey is not utilized in that profile. To solve this, ensure that the namespace in the journey matches the identity namespace used by the profiles.
* Event throughput rate is exceeded. To solve this, ensure that events coming into the system are not exceeding these limits.

➡️ [Troubleshoot journey issues](../building-journeys/troubleshooting.md)

➡️ [Define a custom alert threshold](#custom-threshold)

+++

+++ Custom action error rate exceeded

This alert warns you if the ratio of custom action errors to successful HTTP calls over the last 5 minutes exceeded threshold. The default threshold is set to 1% but you can define a custom threshold.

>[!NOTE]
>
>This alert replaces the previous **Journey Custom Action Failure** alert.

Click the name of the alert to check the alert details and configuration.

Custom action errors can happen for a variety of reasons. To troubleshoot these errors, you can:

* Check your custom action using test mode on another journey.
* Check your journey report to see error reasons on action.
* Check your journey stepEvents to look for more information around the "failureReason".
* Check that the custom action is configured correctly and validate that the authentication is still valid. Perform a manual check with Postman, for instance.
* Check that the endpoint is reachable and the custom action can reach it via the custom action connectivity checker.
* Verify the authentication credentials, check internet connectivity, etc.

➡️ [Validate in test mode](../building-journeys/testing-the-journey.md)

➡️ [Inspect the journey live report](../reports/journey-live-report.md)

➡️ [Configure custom actions](../action/about-custom-action-configuration.md)

➡️ [Define a custom alert threshold](#custom-threshold)

+++

+++ Profile error rate exceeded

This alert warns you if the ratio of profiles-in-error to entered profiles over the last 5 minutes exceeded threshold. The default threshold is set to 20% but you can define a custom threshold.

Click the name of the alert to check the alert details and configuration.

To troubleshoot profile error, you can query the data in step events to understand where and why the profile failed in the journey.

➡️ [Work with journey step events](../reports/journey-step-events-overview.md)

➡️ [Inspect the journey live report](../reports/journey-live-report.md)

➡️ [Define a custom alert threshold](#custom-threshold)

+++

+++ Journey Published

This alert notifies you when a journey has been published by a practitioner in the journey canvas.

This is an informational alert that helps you keep track of journey lifecycle events in your organization. There are no resolution criteria as this is a one-time notification.

➡️ [Publish a journey](../building-journeys/publish-journey.md)

➡️ [Validate in test mode](../building-journeys/testing-the-journey.md)

+++

+++ Journey Finished

This alert notifies you when a journey has finished. The definition of "finished" varies depending on the journey type.

This is an informational alert that helps you keep track of journey completion. There are no resolution criteria as this is a one-time notification.

➡️ [Understand when a journey is finished](../building-journeys/end-journey.md#journey-finished-definition)

+++

+++ Custom action capping triggered

This alert warns you when capping has been triggered on a custom action. Capping is used to limit the number of calls sent to an external endpoint to prevent overwhelming the endpoint.

Click the name of the alert to check the alert details and configuration.

When capping is triggered, it means that the maximum number of API calls has been reached within the defined time period, and further calls are being throttled or queued.

This alert is resolved when the capping is no longer active, or when no profiles reach the custom action during the evaluation period.

To troubleshoot capping issues:

* Review the capping configuration on your custom action to ensure the limits are appropriate for your use case.
* Check if the volume of API calls is higher than expected and consider adjusting your journey design or capping settings.
* Monitor the external endpoint to ensure it can handle the expected load.

➡️ [Configure custom action capping](../action/about-custom-action-configuration.md#custom-action-enhancements-best-practices)

+++

+++ Journey Anomaly Detected

This alert warns you when a live journey's daily traffic deviates from its own historical baseline, or drops to zero unexpectedly. Three metrics are monitored independently for each journey: **[!UICONTROL Journey Entries]**, **[!UICONTROL Journey Exits]**, and **[!UICONTROL Event Sends]**. The check runs once daily, using a 30-day lookback per journey.

**Baseline:** the expected value for each metric combines Customer Journey Analytics' forecast for that day with a 7-day rolling median of the journey's own actual values. If the forecast falls below 50% of the rolling median, the rolling median is used instead, to avoid under-predicting a journey that has been running steadily.

The following reasons can trigger an alert:

* **Zero anomaly**: fires immediately if a metric drops to 0 on a day where the journey has previously produced non-zero traffic. **Read Audience** journeys are exempted on the current day, since that day's run may not have completed yet.
* **Deviation threshold**: fires when the actual value differs from the expected value by 35% or more, once the journey has shown 3 to 4 consecutive non-zero days of history, and only if the expected value is at least 100 (to avoid flagging small-number noise).
* If **Journey Entries** is anomalous on a given day, related anomalies on **Exits** and **Event Sends** are suppressed for that same day and journey, so a single root cause does not raise multiple alerts.

Note that this alert applies only to live journeys of type **unitary event**, **read-audience**, or **audience-qualification** (recurring **Read Audience** journeys only), and requires the organization or sandbox to be subscribed to alerting.

➡️ [Inspect the journey live report to troubleshoot a **Journey Anomaly Detected** alert](../reports/journey-live-report.md)

>[!IMPORTANT]
>
>This alert is currently available in production sandboxes only, and is not available in development or staging sandboxes.

+++

+++ Journey Message Bounce Rate Exceeded

>[!AVAILABILITY]
>
>Available in Limited Availability for a set of customers. Contact your Adobe representative to request access.

This alert notifies you when a journey's message bounce rate exceeds the configured threshold.

Only sandbox-level subscription is supported, covering all journeys in the sandbox. Individual journey subscription is not available.

The default threshold is 5%, which you can override on the **[!UICONTROL Alerts]** screen. For more information, see [Define a custom alert threshold](#custom-threshold).

+++

+++ Journey Message Error Rate Exceeded

>[!AVAILABILITY]
>
>Available in Limited Availability for a set of customers. Contact your Adobe representative to request access.

This alert notifies you when a journey's message delivery error rate exceeds the configured threshold.

Only sandbox-level subscription is supported, covering all journeys in the sandbox. Individual journey subscription is not available.

The default threshold is 1%, which you can override on the **[!UICONTROL Alerts]** screen. For more information, see [Define a custom alert threshold](#custom-threshold).

+++

+++ Read Audience Export Started

>[!AVAILABILITY]
>
>Available in Limited Availability for a set of customers. Contact your Adobe representative to request access.

This alert notifies you when a journey begins processing its **Read Audience** export. It is an event notification: it has no threshold.

You can subscribe at the journey level or at the sandbox level. Learn more in [Subscribe to alerts](#subscribe-alerts).

+++

+++ Read Audience Export Completed

>[!AVAILABILITY]
>
>Available in Limited Availability for a set of customers. Contact your Adobe representative to request access.

This alert notifies you when a journey completes processing its **Read Audience** export. It is an event notification: it has no threshold.

You can subscribe at the journey level or at the sandbox level. Learn more in [Subscribe to alerts](#subscribe-alerts).

>[!NOTE]
>
>The completion of a **Read Audience** export does not mean that message sending or the journey has completed.

+++

+++ Journey Event Throughput Guardrail Exceeded

>[!AVAILABILITY]
>
>Available in Limited Availability for a set of customers. Contact your Adobe representative to request access.

This alert notifies you when the organization-wide journey event throughput guardrail has been exceeded and the resulting event queueing time exceeds the configured threshold, measured in seconds.

It is not tied to a single journey. When the event throughput guardrail is exceeded for the organization as a whole, the events of the affected lane, for all journeys in all sandboxes, are queued and processed at 5,000 events per second for as long as the throughput exceeds the limit. A single alert is sent when the queueing time exceeds the configured alert threshold.

➡️ [Learn more about journey event throughput limits](../event/about-events.md#event-throughput)

The default threshold is 600 seconds of queueing time, which you can override on the **[!UICONTROL Alerts]** screen. For more information, see [Define a custom alert threshold](#custom-threshold).

+++

>[!TAB Action and API-triggered campaign alerts]

System alerts notify you when important lifecycle or delivery events occur on **Action** and **API-triggered** campaigns. Select an alert name below to expand its description.

➡️ [Learn more about alert delivery](#subscribe-alerts) | [Learn how to manage alert subscriptions](#subscribe-alerts) | [Learn how to monitor and resolve campaign issues](../campaigns/manage-campaigns.md)

+++ Campaign Activated

Notifies you when a campaign has been **activated** successfully (publish/activation completed).

➡️ [Review and activate an Action campaign](../campaigns/review-activate-campaign.md)

➡️ [Review and activate an API-triggered campaign](../campaigns/review-activate-api-triggered-campaign.md)

+++

+++ Campaign Activation Failed

Notifies you when **activation** of a campaign **fails**. Use this alert to detect configuration or technical issues early and retry or fix the campaign before customers are impacted.

➡️ [Review and activate an Action campaign](../campaigns/review-activate-campaign.md)

➡️ [Review and activate an API-triggered campaign](../campaigns/review-activate-api-triggered-campaign.md)

➡️ [Review prerequisites and campaign setup](../campaigns/get-started-with-campaigns.md)

+++

+++ Campaign Stopped

Notifies you when a campaign has been **stopped** successfully (for example, after a manual stop or when the run completes according to your workflow).

➡️ [Understand campaign status](../campaigns/manage-campaigns.md#statuses)

➡️ [Stop an Action campaign](../campaigns/manage-campaigns.md#stop)

+++

+++ Campaign Stopping Failed

Notifies you when a **stop** operation **fails**. Investigate the campaign state and any errors shown in the UI before retrying.

➡️ [Understand campaign status](../campaigns/manage-campaigns.md#statuses)

➡️ [Interpret error indicators](../campaigns/manage-campaigns.md#error-indicators)

➡️ [Stop an Action campaign](../campaigns/manage-campaigns.md#stop)

+++

+++ Campaign Delivery Started

Notifies you when **message delivery** for a campaign has **started** (execution has moved into the delivery phase).

➡️ [Review the Campaign report (CJA)](../reports/campaign-global-report-cja.md)

➡️ [Manage campaigns](../campaigns/manage-campaigns.md)

+++

+++ Campaign Delivery Completed

Notifies you when **message delivery** for a campaign has **completed** successfully.

➡️ [Review the Campaign report (CJA)](../reports/campaign-global-report-cja.md)

➡️ [Manage campaigns](../campaigns/manage-campaigns.md)

+++

+++ Campaign Delivery Failed

Notifies you when **message delivery** for a campaign **fails**. Review campaign reports, execution logs, and channel configuration to troubleshoot.

➡️ [Review the Campaign report (CJA)](../reports/campaign-global-report-cja.md)

➡️ [Interpret error indicators](../campaigns/manage-campaigns.md#error-indicators)

➡️ [Configure channel delivery](../configuration/channel-surfaces.md)

+++

>[!TAB Orchestrated campaign alerts]

System alerts notify you about important events in an Orchestrated campaign. Select an alert name below to expand its description.

➡️ [Learn more about alert delivery](#subscribe-alerts) | [Learn how to manage alert subscriptions](#subscribe-alerts) | [Learn how to monitor and resolve Orchestrated campaign issues](../orchestrated/start-monitor-campaigns.md#logs-tasks)

+++ Orchestrated Campaign Error

Notifies you when an Orchestrated campaign encounters an error during execution.

+++

+++ Orchestrated Campaign Activity Alert

Notifies you when execution reaches an **[!UICONTROL Alert]** activity in an Orchestrated campaign. The notification uses the static title and message configured in the activity.

The activity's position in the flow and the upstream orchestration logic determine when the alert fires. To send an alert only when a condition is met, place the Alert activity on the relevant branch of a **[!UICONTROL Test]** activity.

[Learn how to configure the Alert activity](../orchestrated/activities/alert.md).

+++

+++ Orchestrated Campaign Delivery Started

Notifies you when a delivery from an Orchestrated campaign starts.

+++

+++ Orchestrated Campaign Delivery Failed

Notifies you when a delivery from an Orchestrated campaign fails.

+++

+++ Orchestrated Campaign Delivery Completed

Notifies you when a delivery from an Orchestrated campaign completes successfully.

+++

+++ Orchestrated Campaign Start

Notifies you each time an Orchestrated campaign run starts. For recurring Orchestrated campaigns, each recurrence triggers this alert. This alert is distinct from the publication alert: a scheduled Orchestrated campaign can be published without having started yet.

+++

+++ Orchestrated Campaign Stopped

Notifies you when an Orchestrated campaign is stopped.

+++

+++ Orchestrated Campaign Publish

Notifies you when an Orchestrated campaign is published.

+++

+++ Orchestrated Campaign Completed

Notifies you when an Orchestrated campaign completes after all recurrences have finished.

+++

>[!TAB Channel configuration alerts]

Channel configuration monitoring alerts available in the user interface are listed in this tab. Select an alert name to expand remediation steps and notes.

➡️ [Learn more about alert delivery](#subscribe-alerts) | [Learn how to manage alert subscriptions](#subscribe-alerts) | [Learn how to monitor and resolve channel configuration issues](../configuration/channel-surfaces.md)

+++ AJO Domain DNS record missing

This alert notifies you when critical DNS records (NS or CNAME) required for proper deliverability configuration are missing or misconfigured. Without these records, email deliverability may be compromised.

>[!NOTE]
>
>* NS records are essential for full subdomain delegation to Adobe. [Learn more](../configuration/about-subdomain-delegation.md#full-subdomain-delegation)
>
>* CNAME records support CNAME subdomain setup. [Learn more](../configuration/about-subdomain-delegation.md#cname-subdomain-setup)

The **AJO Domain DNS record missing** alert is triggered when the system detects that the required NS or CNAME records are absent or do not match the configuration standards.

1. Click the alert to be directed to the impacted [subdomain](../configuration/delegate-subdomain.md) in the [!DNL Journey Optimizer] interface.

   <!--For guidance on editing delegated subdomains, see [this section](../configuration/delegate-subdomain.md).-->

1. Remediate the DNS configuration by setting the records correctly and [submit the subdomain](../configuration/delegate-subdomain.md#submit-subdomain) delegation again.

   >[!NOTE]
   >
   >Make sure that all the records are properly created on your domain hosting solution before proceeding.

1. If you are unsure of the correct values, you can create a new subdomain in [!DNL Journey Optimizer] with the same name as the impacted subdomain. [Learn how to set up a new subdomain](../configuration/delegate-subdomain.md#set-up-subdomain)

If the changes do not resolve the issue, the same alert will be triggered again the next day.

<!--The I/O event subscription name corresponding to this alert is xx. > Do we need to mention this?-->

+++

+++ AJO channel configuration failure

>[!IMPORTANT]
>
>This alert applies only to **email** channel configurations using the [custom subdomain](../configuration/delegate-custom-subdomain.md) delegation type. <!--Other channel types (such as SMS, push, or in-app) are not covered by this alert.-->

This alert is triggered in case the system audit detects email channel configuration issues. These issues may include misconfigured channel settings, invalid DNS configuration, suppression list issue, IP inconsistency, or any other errors that can impact email delivery.

If you receive such an alert, the resolution steps are listed below.

1. Click the alert to be directed to the impacted [email channel configuration](../email/get-started-email-config.md) in the [!DNL Journey Optimizer] interface.

   For guidance on editing channel configurations, see [this section](../configuration/channel-surfaces.md#edit-channel-surface).

1. Review the configuration details and error messages provided. Common failure reasons include:

   * SPF validation failed
   * DKIM validation failed
   * MX record validation failed
   * Invalid DNS records

   >[!NOTE]
   >
   >The possible configuration failure reasons are listed in [this section](../configuration/channel-surfaces.md).

1. Resolve the issue:

   * Update the channel configuration as needed.
   * You may need to fix specific DNS issues mentioned in the alert.

   >[!NOTE]
   >
   >As a single domain can be associated with multiple channel configurations, resolving DNS issues for one channel configuration may automatically fix related issues across several configurations.

If the change does not resolve the issue, the same alert will be triggered again the next day.

When resolving email configuration issues, keep in mind the best practices listed below:

* Act promptly - Address configuration failures as soon as they are detected to avoid disruptions in email delivery.
* Check all configurations - If the alert indicates multiple impacted email configurations, review and fix each of them.

+++

+++ AJO domain certificates renewal unsuccessful

>[!IMPORTANT]
>
>This alert applies only to channel configurations using the [custom subdomain](../configuration/delegate-custom-subdomain.md) delegation type. 

This alert notifies you when a Resource or Tracking domain certificate on a custom delegation subdomain is expiring within 30 days or has already expired. Without valid certificates, email deliverability and link tracking may be disrupted.

>[!NOTE]
>
>The check runs **weekly**.

If this alert is triggered, follow the steps below to investigate and resolve the issue.

1. Click the alert to open the impacted [subdomain](../configuration/delegate-subdomain.md) in [!DNL Journey Optimizer].

1. Review the details to see whether certificate renewal is needed.

   * If the expiry date is in the future, plan remediation—the alert can provide up to 30 days of warning.
   * If the certificate has already expired, take immediate action.
   * If the issue is not resolved, the same alert is triggered again the following week.

1. In your DNS hosting solution, verify that all records required for the subdomain delegation still match the values shown in [!DNL Journey Optimizer], including records used for SSL validation.

+++

>[!ENDTABS]

>[!NOTE]
>
>For alerts from other Adobe Experience Platform services (data ingestion, identity resolution, segmentation, and more), see the [standard alert rules documentation](https://experienceleague.adobe.com/docs/experience-platform/observability/alerts/rules.html){target="_blank"}.

## Subscribe to alerts {#subscribe-alerts}

Alert subscriptions determine which users receive notifications when specific conditions are met (such as error rate thresholds being exceeded or configuration issues detected). Only subscribed users receive alert notifications for the selected alerts.

You can subscribe to alerts in several ways:

* **[Global (sandbox) subscription](#subscribe-alerts)**: Receive notifications for all matching journeys or campaigns in the **current sandbox**. Use this when you want broad coverage.
* **[Journey-specific subscription](#subscribe-alerts)**: For supported journey alerts, limit notifications to **one journey** at a time from the journey inventory.
* **[Campaign-specific subscription](#subscribe-alerts)**: For supported campaign lifecycle alerts, limit notifications to **one campaign** at a time from the campaign inventory.

>[!BEGINTABS]

>[!TAB Global subscription]

Global subscriptions allow you to receive alerts for all journeys and campaigns in the current sandbox.

**To subscribe to an alert:**

1. Navigate to **[!UICONTROL Administration]** > **[!UICONTROL Alerts]** in the left menu.

1. In the **[!UICONTROL Browse]** tab, locate the alert you want to monitor.

1. Click **[!UICONTROL Subscribe]** for the desired alert.

   ![Subscribing to an alert](assets/alert-subscribe.png){width=80%}

**To unsubscribe:**

Click **[!UICONTROL Unsubscribe]** next to the alert.

>[!IMPORTANT]
>
>Alert subscriptions are sandbox-specific. You must subscribe to alerts separately in each sandbox where you want to receive notifications.

**Alternative subscription method:**

You can also subscribe via [I/O Event notifications](https://experienceleague.adobe.com/docs/experience-platform/observability/alerts/subscribe.html){target="_blank"}, which allows integration with external systems. Journey alert I/O subscription names are noted in the [Journey alerts tab](#available-alerts) under **Available alerts** where applicable. Campaign lifecycle alerts follow the same Platform subscription model; refer to that documentation for programmatic integration.

>[!TAB Journey-specific subscription]

Journey-specific subscriptions allow you to monitor individual high-priority journeys without receiving alerts for all journeys in your organization.

**To subscribe to alerts for a specific journey:**

1. Go to the journey inventory.

1. Click the **⋯** (more actions) menu for the journey you want to monitor.

1. Select **[!UICONTROL Subscribe to alerts]**.

      ![Subscribing to an alert for a specific journey](assets/subscribe-journey-alert.png){width=75%}

1. Select the alert(s) you want to enable from the available options:
   * [Profile Discard Rate Exceeded](#available-alerts)
   * [Custom Action Error Rate Exceeded](#available-alerts)
   * [Profile Error Rate Exceeded](#available-alerts)
   * [Journey Published](#available-alerts)
   * [Journey Finished](#available-alerts)
   * [Custom Action Capping Triggered](#available-alerts)
   * [Read Audience Export Started](#available-alerts) (Limited Availability)
   * [Read Audience Export Completed](#available-alerts) (Limited Availability)

1. Click **[!UICONTROL Save]** to confirm your subscriptions.

**To unsubscribe:**

Open the same dialog, deselect the alert(s), and click **[!UICONTROL Save]**.

>[!NOTE]
>
>The [Read Audience Trigger Unsuccessful](#available-alerts) alert is only available through sandbox-level subscription, not per-journey subscription. The same applies to the [Journey Message Bounce Rate Exceeded](#available-alerts) and [Journey Message Error Rate Exceeded](#available-alerts) alerts, which support sandbox-level subscription only, and to the [Journey Event Throughput Guardrail Exceeded](#available-alerts) alert, which applies to the organization as a whole.

>[!TAB Campaign-specific subscription]

Campaign-specific subscriptions apply to the [campaign lifecycle alerts](#available-alerts). They let you monitor individual high-priority campaigns without receiving the same alert for every campaign in the sandbox.

**To subscribe to campaign lifecycle alerts for a specific campaign:**

1. Go to the **[!UICONTROL Campaigns]** inventory and open the tab for your campaign type (**[!UICONTROL Action]** or **[!UICONTROL API triggered]**).

1. Click the **⋯** (more actions) menu for the campaign you want to monitor.

1. Select **[!UICONTROL Subscribe to alerts]**.

      ![Subscribing to an alert for a specific campaign](assets/subscribe-campaign-alert.png){width=75%}

1. Select the campaign lifecycle alert(s) you want from the available options (see [Campaign alerts](#available-alerts)).

1. Click **[!UICONTROL Save]** to confirm your subscriptions.

**To unsubscribe:**

Open the same dialog, deselect the alert(s), and click **[!UICONTROL Save]**.

>[!ENDTABS]

>[!TIP]
>
>You can combine **sandbox-level** subscription (from the Alerts **[!UICONTROL Browse]** tab) with **campaign-specific** subscriptions. Use sandbox-level coverage for everything in the sandbox, and add per-campaign subscriptions only for campaigns you want to track separately.

<!--To enable email alerting, refer to [Adobe Experience Platform documentation](https://experienceleague.adobe.com/docs/experience-platform/observability/alerts/ui.html#enable-email-alerts){target="_blank"}.-->

## Manage alerts {#manage-alerts}

### Edit an alert

You can check the details of an alert by clicking on its line. The name, status and notification channels are displayed in the left panel.
For Journey alerts, use the **[!UICONTROL More actions]** button to edit them. You can then define a [custom threshold](#custom-threshold) for these alerts.

![More actions menu for an alert in the Alerts list](assets/alert-more-actions.png){width=60%}

### Define a custom threshold {#custom-threshold}

You can set thresholds for the [Journey alerts](#available-alerts). Each alert has its own default threshold, and you can override all of them:

* [Profile discard rate](#available-alerts): 20%
* [Profile error rate](#available-alerts): 20%
* [Custom action error rate](#available-alerts): 1%
* [Journey Message Bounce Rate Exceeded](#available-alerts): 5%
* [Journey Message Error Rate Exceeded](#available-alerts): 1%
* [Journey Event Throughput Guardrail Exceeded](#available-alerts): 600 seconds. For this alert, the threshold is the event queueing time. 

To change the threshold:

1. Browse to the **Alerts** screen
1. Click the **[!UICONTROL More actions]** button of the alert to update
1. Enter the new threshold and confirm. The new threshold applies to **all** journeys

![Customize alert dialog with the Threshold field and Confirm button](assets/alert-threshold.png){width=60%}

>[!CAUTION]
>
>The threshold levels are global across all journeys and cannot be individually modified per journey.

### Disable an alert

By default, all alerts are enabled. To disable an alert, select the **[!UICONTROL Disable alert]** option: all subscribers to this alert will no longer receive the related notifications.

### Alert statuses

The possible alert statuses are listed below:

* **[!UICONTROL Enabled]** - The alert is enabled and is currently monitoring trigger condition.
* **[!UICONTROL Disabled]** - The alert is disabled and is currently not monitoring trigger condition. You will receive no notifications for this alert.
* **[!UICONTROL Triggered]** - The alert's trigger condition is currently being met.

### View and update subscribers {#manage-subscribers}

Select **[!UICONTROL Manage alert subscribers]** to view the list of users who subscribed to the alert. 

![Manage alert subscribers dialog with the list of current subscribers](assets/alert-subscribers.png){width=80%}

To add more subscribers, enter their email separated by a comma, and select **[!UICONTROL Update]**.

To remove subscribers, delete their email address from the current subscribers, and select **[!UICONTROL Update]**.

## Related topics {#additional-resources-alerts}

**Journey and campaign management:**

* [Troubleshoot journeys](../building-journeys/troubleshooting.md) - Identify and resolve common journey issues and errors
* [Test and publish journeys](../building-journeys/publish-journey.md) - Validate journey configuration before publishing
* [Review and activate action campaigns](../campaigns/review-activate-campaign.md) - Pre-publication validation for scheduled and one-time campaigns
* [Review and activate API-triggered campaigns](../campaigns/review-activate-api-triggered-campaign.md) - Validation for API-triggered campaigns
* [Monitor orchestrated campaigns](../orchestrated/start-monitor-campaigns.md) - Track and manage orchestrated campaign execution

**Alert framework:**

* [Adobe Experience Platform Alerts Overview](https://experienceleague.adobe.com/docs/experience-platform/observability/alerts/overview.html){target="_blank"} - Understanding the alert framework
* [Manage alerts in the UI](https://experienceleague.adobe.com/docs/experience-platform/observability/alerts/ui.html){target="_blank"} - View, subscribe, and manage alerts
* [Subscribe to alerts via I/O Events](https://experienceleague.adobe.com/docs/experience-platform/observability/alerts/subscribe.html){target="_blank"} - Advanced integration options
* [Standard alert rules](https://experienceleague.adobe.com/docs/experience-platform/observability/alerts/rules.html){target="_blank"} - Complete list of available Platform alerts

{{$include /help/_includes/do-not-localize/reports/ai-augmented-alerts.md}}
