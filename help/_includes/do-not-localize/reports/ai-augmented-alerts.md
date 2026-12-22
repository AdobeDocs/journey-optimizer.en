---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to access, subscribe to and manage the system alerts of Adobe Journey Optimizer for journeys, campaigns and channel configurations.

**Intents:**

* Review the pre-configured alerts available for Journey Optimizer, which the Browse tab of Administration > Alerts displays.
* Subscribe to an alert with Subscribe in the Browse tab of Administration > Alerts (global subscription), and unsubscribe with Unsubscribe next to the alert.
* Subscribe to alerts for a specific journey with Subscribe to alerts in the ⋯ (more actions) menu of the journey in the journey inventory.
* Subscribe to campaign lifecycle alerts for a specific campaign with Subscribe to alerts in the ⋯ (more actions) menu of the campaign, in the Action or API triggered tab of the Campaigns inventory.
* View the users who subscribed to an alert with Manage alert subscribers, and add or remove subscribers by email address with Update.

**Glossary:**

* **In-canvas validation alerts** *(product-specific)*: alerts available through the Alerts button in the canvas when building journeys and campaigns, used to identify and resolve configuration errors before publishing.
* **System monitoring alerts** *(product-specific)*: proactive notifications sent when operational thresholds are exceeded or issues are detected in live journeys and channel configurations, and when important campaign lifecycle events occur (activation, delivery, stop, and related failures). They monitor metrics such as error rates, profile discards, anomalous journey traffic, and email deliverability issues.
* **Pre-configured alert rules** *(product-specific)*: alert rules provided by Journey Optimizer that monitor specific aspects of your journeys, campaigns, and channel configurations. You do not need to create them: they are available out-of-the-box.
* **One-time alert**: an alert for an informational event, such as "journey published".
* **Repeating alert**: an alert on a monitoring threshold. A repeating alert continues evaluating and notifying until the condition is resolved.
* **Alert lifecycle**: Triggering (the alert triggers when its specific condition is met, for example when an error rate exceeds 20%), Notification (all subscribed users receive notifications via their configured channels), Monitoring (the alert continues to monitor the condition at regular intervals) and Resolution (when the condition is resolved, subscribers receive a "Resolved" notification).
* **Alert statuses**: Enabled (the alert is enabled and is currently monitoring trigger condition), Disabled (the alert is disabled and is currently not monitoring trigger condition; you receive no notifications for this alert) and Triggered (the alert's trigger condition is currently being met).
* **Alert subscription**: determines which users receive notifications when specific conditions are met. Only subscribed users receive alert notifications for the selected alerts.
* **Global (sandbox) subscription**: a subscription that sends notifications for all matching journeys or campaigns in the current sandbox. Use it when you want broad coverage.
* **Journey-specific subscription**: for supported journey alerts, limits notifications to one journey at a time, to monitor individual high-priority journeys without receiving alerts for all journeys in your organization. Available options: Profile Discard Rate Exceeded, Custom Action Error Rate Exceeded, Profile Error Rate Exceeded, Journey Published, Journey Finished, Custom Action Capping Triggered, Read Audience Export Started (Limited Availability) and Read Audience Export Completed (Limited Availability).
* **Campaign-specific subscription**: for supported campaign lifecycle alerts, limits notifications to one campaign at a time, to monitor individual high-priority campaigns without receiving the same alert for every campaign in the sandbox.
* **I/O Event notifications**: an alternative subscription method that allows integration with external systems. Campaign lifecycle alerts follow the same Platform subscription model.
* **Capping** *(product-specific)*: used on a custom action to limit the number of calls sent to an external endpoint to prevent overwhelming the endpoint.
* **Read Audience trigger unsuccessful** *(product-specific)*: journey alert that warns you if a Read Audience activity has not processed any profile 10 mins after scheduled time of execution. It is resolved when a profile enters the Read Audience node, or after 1 hour. Its I/O event subscription name is Journey read audience Delays, Failures and Errors.
* **Profile discard rate exceeded** *(product-specific)*: journey alert that warns you if the ratio of profile discards to entered profiles over the last 5 minutes exceeded the threshold. The default threshold is 20%, and you can define a custom threshold. On a journey with few entries in a 5-minute window, a single discard can exceed the threshold.
* **Custom action error rate exceeded** *(product-specific)*: journey alert that warns you if the ratio of custom action errors to successful HTTP calls over the last 5 minutes exceeded the threshold. The default threshold is 1%, and you can define a custom threshold. This alert replaces the previous Journey Custom Action Failure alert.
* **Profile error rate exceeded** *(product-specific)*: journey alert that warns you if the ratio of profiles-in-error to entered profiles over the last 5 minutes exceeded the threshold. The default threshold is 20%, and you can define a custom threshold.
* **Journey Published** *(product-specific)*: informational journey alert that notifies you when a journey has been published by a practitioner in the journey canvas. It is a one-time notification with no resolution criteria.
* **Journey Finished** *(product-specific)*: informational journey alert that notifies you when a journey has finished; the definition of "finished" varies depending on the journey type. It is a one-time notification with no resolution criteria.
* **Custom action capping triggered** *(product-specific)*: journey alert that warns you when capping has been triggered on a custom action, which means that the maximum number of API calls has been reached within the defined time period, and further calls are being throttled or queued. It is resolved when the capping is no longer active, or when no profiles reach the custom action during the evaluation period.
* **Journey Anomaly Detected** *(product-specific)*: journey alert that warns you when a live journey's daily traffic deviates from its own historical baseline, or drops to zero unexpectedly. Three metrics are monitored independently for each journey: Journey Entries, Journey Exits, and Event Sends. The check runs once daily, using a 30-day lookback per journey. If Journey Entries is anomalous on a given day, related anomalies on Exits and Event Sends are suppressed for that same day and journey, so a single root cause does not raise multiple alerts.
* **Baseline (Journey Anomaly Detected)**: the expected value for each metric combines Customer Journey Analytics' forecast for that day with a 7-day rolling median of the journey's own actual values. If the forecast falls below 50% of the rolling median, the rolling median is used instead, to avoid under-predicting a journey that has been running steadily.
* **Zero anomaly (Journey Anomaly Detected)**: fires immediately if a metric drops to 0 on a day where the journey has previously produced non-zero traffic. Read Audience journeys are exempted on the current day, since that day's run may not have completed yet.
* **Deviation threshold (Journey Anomaly Detected)**: fires when the actual value differs from the expected value by 35% or more, once the journey has shown 3 to 4 consecutive non-zero days of history, and only if the expected value is at least 100 (to avoid flagging small-number noise).
* **Journey Message Bounce Rate Exceeded** *(product-specific)*: journey alert that notifies you when a journey's message bounce rate exceeds the configured threshold. The default threshold is 5%, which you can override on the Alerts screen.
* **Journey Message Error Rate Exceeded** *(product-specific)*: journey alert that notifies you when a journey's message delivery error rate exceeds the configured threshold. The default threshold is 1%, which you can override on the Alerts screen.
* **Read Audience Export Started** *(product-specific)*: journey alert that notifies you when a journey begins processing its Read Audience export. It is an event notification: it has no threshold. You can subscribe at the journey level or at the sandbox level.
* **Read Audience Export Completed** *(product-specific)*: journey alert that notifies you when a journey completes processing its Read Audience export. It is an event notification: it has no threshold. You can subscribe at the journey level or at the sandbox level.
* **Journey Event Throughput Guardrail Exceeded** *(product-specific)*: journey alert that notifies you when the organization-wide journey event throughput guardrail has been exceeded and the resulting event queueing time exceeds the configured threshold, measured in seconds. It is not tied to a single journey. A single alert is sent when the queueing time exceeds the configured alert threshold. The default threshold is 600 seconds of queueing time, which you can override on the Alerts screen.
* **Campaign Activated** *(product-specific)*: Action and API-triggered campaign alert that notifies you when a campaign has been activated successfully (publish/activation completed).
* **Campaign Activation Failed** *(product-specific)*: Action and API-triggered campaign alert that notifies you when activation of a campaign fails.
* **Campaign Stopped** *(product-specific)*: Action and API-triggered campaign alert that notifies you when a campaign has been stopped successfully (for example, after a manual stop or when the run completes according to your workflow).
* **Campaign Stopping Failed** *(product-specific)*: Action and API-triggered campaign alert that notifies you when a stop operation fails.
* **Campaign Delivery Started** *(product-specific)*: Action and API-triggered campaign alert that notifies you when message delivery for a campaign has started (execution has moved into the delivery phase).
* **Campaign Delivery Completed** *(product-specific)*: Action and API-triggered campaign alert that notifies you when message delivery for a campaign has completed successfully.
* **Campaign Delivery Failed** *(product-specific)*: Action and API-triggered campaign alert that notifies you when message delivery for a campaign fails.
* **Orchestrated Campaign Error** *(product-specific)*: Orchestrated campaign alert that notifies you when an Orchestrated campaign encounters an error during execution.
* **Orchestrated Campaign Activity Alert** *(product-specific)*: Orchestrated campaign alert that notifies you when execution reaches an Alert activity in an Orchestrated campaign. The notification uses the static title and message configured in the activity, and the activity's position in the flow and the upstream orchestration logic determine when the alert fires.
* **Orchestrated Campaign Delivery Started** *(product-specific)*: Orchestrated campaign alert that notifies you when a delivery from an Orchestrated campaign starts.
* **Orchestrated Campaign Delivery Failed** *(product-specific)*: Orchestrated campaign alert that notifies you when a delivery from an Orchestrated campaign fails.
* **Orchestrated Campaign Delivery Completed** *(product-specific)*: Orchestrated campaign alert that notifies you when a delivery from an Orchestrated campaign completes successfully.
* **Orchestrated Campaign Start** *(product-specific)*: Orchestrated campaign alert that notifies you each time an Orchestrated campaign run starts. For recurring Orchestrated campaigns, each recurrence triggers this alert.
* **Orchestrated Campaign Stopped** *(product-specific)*: Orchestrated campaign alert that notifies you when an Orchestrated campaign is stopped.
* **Orchestrated Campaign Publish** *(product-specific)*: Orchestrated campaign alert that notifies you when an Orchestrated campaign is published.
* **Orchestrated Campaign Completed** *(product-specific)*: Orchestrated campaign alert that notifies you when an Orchestrated campaign completes after all recurrences have finished.
* **AJO Domain DNS record missing** *(product-specific)*: channel configuration alert that notifies you when critical DNS records (NS or CNAME) required for proper deliverability configuration are missing or misconfigured. Without these records, email deliverability may be compromised. NS records are essential for full subdomain delegation to Adobe, and CNAME records support CNAME subdomain setup.
* **AJO channel configuration failure** *(product-specific)*: channel configuration alert triggered in case the system audit detects email channel configuration issues. These issues may include misconfigured channel settings, invalid DNS configuration, suppression list issue, IP inconsistency, or any other errors that can impact email delivery.
* **AJO domain certificates renewal unsuccessful** *(product-specific)*: channel configuration alert that notifies you when a Resource or Tracking domain certificate on a custom delegation subdomain is expiring within 30 days or has already expired. Without valid certificates, email deliverability and link tracking may be disrupted. The check runs weekly.

**Guardrails:**

* Alerts automatically resolve after 1 hour even if the condition persists, to prevent notification fatigue from fluctuating values.
* Alert subscriptions are sandbox-specific: a subscription applies only to the current sandbox, and you must subscribe to alerts separately in each sandbox where you want to receive notifications.
* When a sandbox is reset, all alert subscriptions are also reset.
* The threshold levels are global across all journeys and cannot be individually modified per journey: a new threshold applies to all journeys.
* The Read Audience Trigger Unsuccessful alert is only available through sandbox-level subscription, not per-journey subscription. The same applies to the Journey Event Throughput Guardrail Exceeded alert, which applies to the organization as a whole.
* Journey Message Bounce Rate Exceeded and Journey Message Error Rate Exceeded: only sandbox-level subscription is supported, covering all journeys in the sandbox. Individual journey subscription is not available.
* When the journey event throughput guardrail is exceeded for the organization as a whole, the events of the affected lane, for all journeys in all sandboxes, are queued and processed at 5,000 events per second for as long as the throughput exceeds the limit.
* Journey Message Bounce Rate Exceeded, Journey Message Error Rate Exceeded, Read Audience Export Started, Read Audience Export Completed and Journey Event Throughput Guardrail Exceeded are available in Limited Availability for a set of customers. Contact your Adobe representative to request access.

**Prerequisites and permissions:**

* You need specific permissions to view and manage alerts, described in the required permissions in Adobe Experience Platform.
* Configure how you receive alerts (email and/or in-app) in your Adobe Experience Cloud Preferences.
* The Journey Anomaly Detected alert requires the organization or sandbox to be subscribed to alerting.

**Applicability:**

* Journey alerts (Journey alerts tab): Adobe Journey Optimizer specific alerts apply only to live journeys. Alerts are not triggered for journeys in test mode.
* The Read Audience trigger unsuccessful alert only applies to recurring journeys: Read Audience activities in live journeys that have a schedule to run Once or As soon as possible are ignored.
* The Journey Anomaly Detected alert applies only to live journeys of type unitary event, read-audience, or audience-qualification (recurring Read Audience journeys only).
* The Journey Anomaly Detected alert is currently available in production sandboxes only, and is not available in development or staging sandboxes.
* The AJO channel configuration failure alert applies only to email channel configurations using the custom subdomain delegation type.
* The AJO domain certificates renewal unsuccessful alert applies only to channel configurations using the custom subdomain delegation type.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Customer Journey Analytics — Acronym: CJA
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Experience Platform, Platform
* Synonyms: "System monitoring alerts" = "system alerts"
* Synonyms: "Global (sandbox) subscription" = "Global subscription" = "sandbox-level subscription"
* Synonyms: "Journey-specific subscription" = "per-journey subscription" = "individual journey subscription"
* Synonyms: "Campaign-specific subscription" = "per-campaign subscription"
* Synonyms: "Read Audience activity" = "Read Audience node"
* Synonyms: "Read Audience trigger unsuccessful" = "Read Audience Trigger Unsuccessful"
* Synonyms: "Profile discard rate exceeded" = "Profile Discard Rate Exceeded"
* Synonyms: "Custom action error rate exceeded" = "Custom Action Error Rate Exceeded"
* Synonyms: "Profile error rate exceeded" = "Profile Error Rate Exceeded"
* Synonyms: "Custom action capping triggered" = "Custom Action Capping Triggered"
* Do not confuse: "Read Audience Export Completed" ≠ the completion of message sending or of the journey: the completion of a Read Audience export does not mean that message sending or the journey has completed.
* Do not confuse: "Orchestrated Campaign Start" ≠ the publication alert: a scheduled Orchestrated campaign can be published without having started yet.

**FAQ:**

* **How are system alerts delivered?** Via email and/or in-app notifications in the Journey Optimizer notification center (bell icon in the top-right corner). You configure your preferred delivery channels in your Adobe Experience Cloud Preferences.
* **Can a threshold be modified for one journey only?** No. The threshold levels are global across all journeys and cannot be individually modified per journey.
* **How do you check the details of an alert?** Select its line: the name, status and notification channels are displayed in the left panel.
* **How do you disable an alert?** Select the Disable alert option. All subscribers to this alert no longer receive the related notifications.
* **Which alerts can also surface an AI Recommendations card?** For the Journey Anomaly Detected and Custom action error rate exceeded alerts, AI Recommendations can also surface a card on the Journey Optimizer home page, with the analysis already prepared in Coworker (Limited Availability).

**Troubleshooting:**

* **Read Audience trigger unsuccessful:** the failure can be caused by technical issues, or because the audience is empty. If the failure is caused by technical issues, retries can still happen, depending on the type of issue (for example, if the export job creation has failed, retries happen every 10mn for 1h max). To troubleshoot, check your audience count in the Experience Platform interface.
* **Profile discard rate exceeded (profile already live in the journey):** a profile is discarded at entry because it is already live in that unitary journey. Ensure that the profile has enough time to exit the journey before the next event arrives for that profile.
* **Profile discard rate exceeded (identity or namespace):** identity is not set for the profile, or the namespace used by the read audience journey is not utilized in that profile. Ensure that the namespace in the journey matches the identity namespace used by the profiles.
* **Profile discard rate exceeded (event throughput):** the event throughput rate is exceeded. Ensure that events coming into the system are not exceeding the event throughput limits.
* **Custom action error rate exceeded:** custom action errors can happen for a variety of reasons. To troubleshoot, you can check your custom action using test mode on another journey, check your journey report to see error reasons on action, check your journey stepEvents for more information around the "failureReason", check that the custom action is configured correctly and that the authentication is still valid (for instance with a manual check in Postman), check that the endpoint is reachable and that the custom action can reach it via the custom action connectivity checker, and verify the authentication credentials, internet connectivity, etc.
* **Profile error rate exceeded:** to troubleshoot, you can query the data in step events to understand where and why the profile failed in the journey.
* **Custom action capping triggered:** review the capping configuration on your custom action to ensure the limits are appropriate for your use case, check if the volume of API calls is higher than expected and consider adjusting your journey design or capping settings, and monitor the external endpoint to ensure it can handle the expected load.
* **Campaign Activation Failed:** use this alert to detect configuration or technical issues early and retry or fix the campaign before customers are impacted.
* **Campaign Stopping Failed:** investigate the campaign state and any errors shown in the UI before retrying.
* **Campaign Delivery Failed:** review campaign reports, execution logs, and channel configuration to troubleshoot.
* **AJO Domain DNS record missing:** the alert is triggered when the system detects that the required NS or CNAME records are absent or do not match the configuration standards. Selecting the alert directs you to the impacted subdomain in the Journey Optimizer interface. Remediate the DNS configuration by setting the records correctly and submit the subdomain delegation again; make sure that all the records are properly created on your domain hosting solution before proceeding. If you are unsure of the correct values, you can create a new subdomain in Journey Optimizer with the same name as the impacted subdomain. If the changes do not resolve the issue, the same alert will be triggered again the next day.
* **AJO channel configuration failure:** selecting the alert directs you to the impacted email channel configuration in the Journey Optimizer interface. Common failure reasons include SPF validation failed, DKIM validation failed, MX record validation failed and Invalid DNS records. To resolve the issue, update the channel configuration as needed; you may need to fix specific DNS issues mentioned in the alert. As a single domain can be associated with multiple channel configurations, resolving DNS issues for one channel configuration may automatically fix related issues across several configurations. If the change does not resolve the issue, the same alert will be triggered again the next day.
* **AJO domain certificates renewal unsuccessful:** selecting the alert opens the impacted subdomain in Journey Optimizer, where you review the details to see whether certificate renewal is needed. If the expiry date is in the future, plan remediation: the alert can provide up to 30 days of warning. If the certificate has already expired, take immediate action. If the issue is not resolved, the same alert is triggered again the following week. In your DNS hosting solution, verify that all records required for the subdomain delegation still match the values shown in Journey Optimizer, including records used for SSL validation.

**Examples:**

* Orchestrated Campaign Activity Alert: to send an alert only when a condition is met, place the Alert activity on the relevant branch of a Test activity.

**Best practices:**

* AJO channel configuration failure: act promptly, and address configuration failures as soon as they are detected to avoid disruptions in email delivery.
* AJO channel configuration failure: check all configurations; if the alert indicates multiple impacted email configurations, review and fix each of them.
* You can combine sandbox-level subscription (from the Alerts Browse tab) with campaign-specific subscriptions: use sandbox-level coverage for everything in the sandbox, and add per-campaign subscriptions only for campaigns you want to track separately.

**Related pages:**

* To identify and resolve journey configuration errors before publishing: [troubleshoot your journeys](/help/using/building-journeys/troubleshooting.md)
* To review and activate an Action campaign: [Review and activate an Action campaign](/help/using/campaigns/review-activate-campaign.md)
* To review and activate an API-triggered campaign: [Review and activate an API-triggered campaign](/help/using/campaigns/review-activate-api-triggered-campaign.md)
* To track and manage Orchestrated campaign execution: [Monitor orchestrated campaigns](/help/using/orchestrated/start-monitor-campaigns.md)
* To configure the delivery channels of alerts: [Adobe Experience Cloud Preferences](/help/using/start/user-interface.md)
* To monitor and resolve journey issues: [Learn how to monitor and resolve journey issues](/help/using/building-journeys/troubleshooting-execution.md)
* To configure a Read Audience activity: [Configure Read Audience](/help/using/building-journeys/read-audience.md)
* To define and use audiences: [Define and use audiences](/help/using/audience/about-audiences.md)
* To check a custom action using test mode: [Validate in test mode](/help/using/building-journeys/testing-the-journey.md)
* To troubleshoot a Journey Anomaly Detected alert: [Inspect the journey live report](/help/using/reports/journey-live-report.md)
* To configure custom actions: [Configure custom actions](/help/using/action/about-custom-action-configuration.md)
* To query step events for profile errors: [Work with journey step events](/help/using/reports/journey-step-events-overview.md)
* To publish a journey: [Publish a journey](/help/using/building-journeys/publish-journey.md)
* To understand when a journey is finished: [Understand when a journey is finished](/help/using/building-journeys/end-journey.md)
* For journey event throughput limits: [Learn more about journey event throughput limits](/help/using/event/about-events.md)
* To configure the Alert activity of an Orchestrated campaign: [Learn how to configure the Alert activity](/help/using/orchestrated/activities/alert.md)
* For NS records in full subdomain delegation and CNAME records in CNAME subdomain setup: [Subdomain delegation in Journey Optimizer](/help/using/configuration/about-subdomain-delegation.md)
* To submit a subdomain delegation again: [submit the subdomain](/help/using/configuration/delegate-subdomain.md)
* For the custom subdomain delegation type: [custom subdomain](/help/using/configuration/delegate-custom-subdomain.md)
* For the impacted email channel configuration of an AJO channel configuration failure alert: [email channel configuration](/help/using/email/get-started-email-config.md)
* To monitor and resolve channel configuration issues: [Learn how to monitor and resolve channel configuration issues](/help/using/configuration/channel-surfaces.md)
* To get the analysis of journey alerts prepared in Coworker with the Journey Analyze skill: [Coworker for journeys](/help/using/building-journeys/journeys-coworker-skills.md)

**Personas:**

* **marketer:** Can subscribe to an alert for the current sandbox with Subscribe in the Browse tab of Administration > Alerts, and unsubscribe with Unsubscribe. Can subscribe to supported journey alerts for one journey with Subscribe to alerts in its ⋯ (more actions) menu in the journey inventory. Can subscribe to supported campaign lifecycle alerts for one Action or API triggered campaign with Subscribe to alerts in its ⋯ (more actions) menu. Can view the subscribers of an alert with Manage alert subscribers, then add or remove subscriber email addresses and select Update. Can set a custom threshold for Journey alerts with the More actions button of the alert on the Alerts screen. Can disable an alert with the Disable alert option, so that all subscribers to this alert no longer receive the related notifications. The page states that alert subscriptions are sandbox-specific and apply only to the current sandbox. Where: "Intents".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** In the Browse tab of Administration > Alerts, select Subscribe for the desired alert.
* **Success check:** Manage alert subscribers displays the list of users who subscribed to the alert.
* **Previous:** Before working with alerts, to configure how you receive alerts (email and/or in-app): [Adobe Experience Cloud Preferences](/help/using/start/user-interface.md)
* **Next:** To troubleshoot a Journey Anomaly Detected alert: [Inspect the journey live report to troubleshoot a Journey Anomaly Detected alert](/help/using/reports/journey-live-report.md); To configure the Alert activity for the Orchestrated Campaign Activity Alert: [Learn how to configure the Alert activity](/help/using/orchestrated/activities/alert.md)

+++

<!-- ai-section-version: 1 | source-hash: 7409bef1 -->
