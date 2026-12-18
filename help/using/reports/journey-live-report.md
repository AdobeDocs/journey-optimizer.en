---
solution: Journey Optimizer
product: journey optimizer
title: Journey live report
description: Learn how to use data from the journey live report
feature: Reporting
topic: Content Management
role: User
level: Intermediate
exl-id: e3781f79-7c8d-4512-b44f-835639b1471f
TQID: 'https://experienceleague.adobe.com/JJg0ivLaYsInM9kABHaPNgpNH6dQwTwOOInDuTQnIZI'
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: b49ca41f-eb7a-4f4b-abeb-a97c06fd0c04
    internal-label: Track and monitor
  - id: a9f73820-6899-47c2-a597-3fec28ab756a
    internal-label: Reporting
subfeature_v2:
  - id: d145add9-d5b9-481b-aa8a-e15e6bb7f813
    internal-label: Performance monitoring
  - id: a7289281-9ae4-47b1-b8cf-4028b98af776
    internal-label: Deliverability
  - id: b5afe8bf-bda6-41b5-ba06-922638872d63
    internal-label: Metrics catalog
role_v2:
  - id: b69b2659-1057-424e-8fc5-ed9e016dc554
    internal-label: User
level_v2:
  - id: b5a62a22-46f7-4f0d-b151-3fc640bef588
    internal-label: Intermediate
topic_v2:
  - id: aa2f3246-cb95-4b30-8899-fdf7d73550cc
    internal-label: Reporting
  - id: cdd65e7e-8839-44a2-bc21-0e03623b5dd1
    internal-label: Optimization
  - id: e1e0219c-f879-479f-8427-888ed2a6e9c2
    internal-label: Insights
---
# Journey live report {#journey-live-report}

>[!BEGINSHADEBOX]

**On this page:** Measure your journey's performance in real time over the last 24 hours with the Adobe Journey Optimizer live report, covering journey, email, push, mobile, and in-app metrics.

>[!ENDSHADEBOX]

>[!CONTEXTUALHELP]
>id="ajo_journey_live_report"
>title="Journey live report"
>abstract="The Journey live report allows you to measure and visualize in real-time the impact and performances of your journeys only over the last 24 hours. Your report is divided into different widgets detailing your journey's success and errors. Each reporting dashboard can be modified by resizing or removing widgets."

Live reports, accessible from the Last 24 hrs tab, display events that took place within the past 24 hours, with a minimum time interval of two minutes from the event occurrence. In comparison, Customer Journey Analytics reports focus on events that occurred at least two hours ago and cover events over a selected time period.

>[!NOTE]
>
>Direct mail channel-level metrics appear only after the scheduled file export, not immediately when profiles enter or exit the Direct mail action. Feedback events are generated after export, so the reporting delay depends on the [export frequency configured for journeys](../direct-mail/direct-mail-configuration.md#file-routing-configuration).

Access the live Journey report from the [!UICONTROL Journeys] menu by opening your journey's [!UICONTROL More actions] menu and selecting [!UICONTROL View last 24hrs report].

![View last 24hrs report option in the More actions menu of a journey](assets/report_journey.png)

The journey **[!UICONTROL Live report]** page will be displayed with the following tabs:

* [Journey](#journey-live)
* [Email](#email-live)
* [Push](#push-live)
* [Mobile](#sms-live)
* [In-app](#in-app-live)

The journey **[!UICONTROL Live report]** is divided into different widgets detailing your journey's success and errors. Each widget can be resized and deleted if needed. For more information on this, refer to this [section](live-report.md#modify-dashboard).

For a detailed list of every metric available in Adobe Journey Optimizer, refer to [this page](live-report.md#live-report).

## Journey tab {#journey-live}

From your journey **[!UICONTROL Live report]**, the **[!UICONTROL Journey]** tab gives you a clear view of the most important tracking data about your journey.

### Journey's performance {#journey-performance}

>[!CONTEXTUALHELP]
>id="ajo_journey_performance_live"
>title="Journey's performance"
>abstract="The Journey Performance widget enables you to visually track the path of your targeted profiles as they progress through your journey over the last 24 hours."

![Journey's performance widget with the path of profiles through the journey](assets/journey_live_performance.png)

**[!UICONTROL Journey Performance]** allows you to see the path of your targeted profiles step-by-step through your journey.

Note the profile count for a node is only updated after the profile completes the node, not upon entering it. For instance, a profile on a **Wait** node is only counted once the specified date is reached and the profile has exited the node.

### Journey's statistics {#journey-statistics}

>[!CONTEXTUALHELP]
>id="ajo_journey_statistics_live"
>title="Journey's statistics"
>abstract="The Journey Statistics Key Performance Indicators (KPIs) serve as a comprehensive dashboard, providing an in-depth analysis of essential metrics from the last 24 hours related to your journey."

![Journey's statistics widget with entry, exit and failure counts](assets/journey_live_statistics.png)

The **[!UICONTROL Journey Statistics]** Key Performance Indicators (KPIs) function as an all-encompassing dashboard, delivering an analysis of essential metrics associated with your journey over the last 24 hours. This encompasses details such as the count of entered profiles and instances of failed individual journeys, offering a comprehensive insight into your journey's effectiveness and level of engagement.

+++ Learn more about Journey's statistics metrics

* **[!UICONTROL Entered profiles]**: Total number of individuals who reached the entry event of the journey.

* **[!UICONTROL Exited profiles]**: Total number of individuals who exited the journey.

* **[!UICONTROL Failed individual journeys]**: Total number of individual journeys that were not successfully executed.
+++

### Action executed over the last 24 hours {#action-executed}

>[!CONTEXTUALHELP]
>id="ajo_journey_actions_executed_live"
>title="Action executed over the last 24 hours"
>abstract="The Action executed over the last 24 hours widget provides a snapshot of recent performance, showcasing the effectiveness of your executed actions within the past 24 hours."

![Action executed over the last 24 hours line chart](assets/journey_live_executed_24hours.png)

The **[!UICONTROL Action executed over the last 24 hours]** widget represents the most successful action which occurred when your actions were triggered.

+++ Learn more about Action executed over the last 24 hours metrics

* **[!UICONTROL Actions executed]**: Total number of actions successfully executed for a journey.

* **[!UICONTROL Error in actions]**: Total number of errors that occurred for actions.

+++

### Actions executed and errors {#actions-errors}

>[!CONTEXTUALHELP]
>id="ajo_journey_actions_executed__errors_live"
>title="Actions executed and errors"
>abstract="The Actions executed and errors widget showcases the most successful actions and any errors that occurred during the triggering of actions in the last 24 hours. This widget offers a comprehensive overview of both successful executions and encountered errors, providing valuable insights into the recent performance of your actions."

![Actions executed and errors bar chart by action](assets/journey_live_actions_errors.png)

The **[!UICONTROL Actions executed and errors]** widget represents the most successful action and errors which occurred when your actions were triggered in the last 24 hours.

+++ Learn more about Actions executed and errors metrics

* **[!UICONTROL Actions executed]**: Total number of actions successfully executed for a journey.

* **[!UICONTROL Error in actions]**: Total number of errors that occurred for actions.

+++

### Actions error reasons {#actions-error-reasons}

>[!CONTEXTUALHELP]
>id="ajo_journey_actions_errors_live"
>title="Actions error reasons"
>abstract="The Actions error reasons table and graph provide a thorough summary of errors encountered during the execution of your actions, offering a comprehensive overview of issues that may have occurred in the last 24 hours."

![Actions error reasons donut chart of errors by reason](assets/journey_live_error_reasons.png)

The **[!UICONTROL Action error reasons]** table and graph offer a comprehensive overview of errors that occurred during the execution of your actions within the last 24 hours.

### Error type by actions {#error-type-actions}

>[!CONTEXTUALHELP]
>id="ajo_journey_actions_error_type_live"
>title="Error type by actions"
>abstract="The Error type by actions table and graph provide a thorough overview of errors that occurred during each execution of your actions within the last 24 hours."

![Error type by actions stacked bar chart](assets/journey_live_error_type.png)

The **[!UICONTROL Error type by actions]** table and graph offer a comprehensive overview of errors that occurred for each execution of your actions within the last 24 hours.

### Event executed over the last 24 hours {#event-executed-24hours}

>[!CONTEXTUALHELP]
>id="ajo_journey_event_24hours_live"
>title="Event executed over the last 24 hours"
>abstract="The Event executed over the last 24 hours widget allows you to identify which of your events was successfully executed within the past 24 hours. "

![Event executed over the last 24 hours line chart](assets/journey_live_event_24hours.png)

The **[!UICONTROL Event executed over the last 24 hours]** widget enables you to identify which of your events was successfully executed within the last 24 hours.

### Events {#events}

>[!CONTEXTUALHELP]
>id="ajo_journey_events_live"
>title="Events"
>abstract="The Events widget provides a comprehensive view of which of your events were successfully executed, offering a summary number, graph, and table for detailed insights from the last 24 hours."

![Events table with the number of events received](assets/journey_live_events.png)

The **[!UICONTROL Events]** widget allows you to see which one of your events was successfully executed through summary number, graph and table.

### Events by origin {#events-origin}

>[!CONTEXTUALHELP]
>id="ajo_journey_events_origin_live"
>title="Events by origin"
>abstract="The Events by Origin table and graphs offer a view of the successful reception of your events in the last 24 hours. These visual representations allow you to precisely identify the events that were effectively received, providing valuable insights into the performance and impact of each event within your journey."

![Events by origin table with the number of events received](assets/journey_events_origin.png)

The **[!UICONTROL Events by origin]** table and graphs provide a detailed perspective on the successful reception of your events in the last 24 hours. Through these visual representations, you can discern precisely which of your events were effectively received, offering valuable insights into the performance and impact of individual events within your journey.

## Email tab {#email-live}

From your journey **[!UICONTROL Live report]**, the **[!UICONTROL Email]** tab details the main information relative to the emails sent in your journey.

### Email - Sending performance {#email-sending-performance}

>[!CONTEXTUALHELP]
>id="ajo_journey_email_sending_performance_live"
>title="Email - Sending performance"
>abstract="The Email - Sending statistics graph summarizes essential data about your email such as Targeted or Delivered from the last 24 hours."

![Email - Sending performance donut chart of delivery outcomes](assets/journey_live_email_performance.png)

The **[!UICONTROL Email - Sending performance]** graph provides a comprehensive view of data related to sent emails in your journey, offering insights into key metrics such as delivered and bounces which happened in the last 24 hours. This enables a detailed analysis of the email sending process, providing valuable information on the efficiency and performance of your journeys.

+++ Learn more about Email - Sending performance metrics

* **[!UICONTROL Delivered]**: Number of emails successfully sent.

* **[!UICONTROL Bounces]**: Total of errors cumulated during the sending process and automatic return processing.

* **[!UICONTROL Errors]**: Total number of errors that occurred during the sending process preventing it from being sent to profiles.

* **[!UICONTROL Retries]**: Number of emails in the queue for retries.

+++

### Email - Statistics {#email-stat}

>[!CONTEXTUALHELP]
>id="ajo_journey_email_statistics_live"
>title="Email - Statistics"
>abstract="The Email - Statistics table provides data on profile activity for your email from the last 24 hours."

![Email - Statistics table of email sending and engagement metrics](assets/journey_live_email_statistics.png)

The **[!UICONTROL Email - Statistics]** table provides a comprehensive summary of essential data regarding emails in your journeys over the last 24 hours. It details key metrics such as the size of the targeted audience and number of emails successfully delivered, offering valuable insights into the effectiveness and reach of your emails and journeys.

+++ Learn more about Email Sending Statistics metrics

* **[!UICONTROL Targeted]**: Number of profiles that qualified for the audience before exclusions, suppressions, or consent removals were applied. In journeys with re-entrance enabled, a profile may be targeted multiple times.

* **[!UICONTROL Excluded]**: Number of profiles which have been excluded by Adobe Journey Optimizer.

* **[!UICONTROL Sent]**: Total number of emails sent.

* **[!UICONTROL Delivered]**: Number of emails successfully sent, in relation to the total number of sent messages.

* **[!UICONTROL Bounces]**: Total of errors cumulated during the sending process and automatic return processing in relation to the total number of sent messages.

* **[!UICONTROL Errors]**: Total number of errors that occurred during the sending process preventing it from being sent to profiles.

* **[!UICONTROL Opens]**: Number of times your emails were opened.

* **[!UICONTROL Clicks]**: Number of times a content was clicked in your emails.

* **[!UICONTROL Unsubscribe]**: Number of clicks on the unsubscription link.

* **[!UICONTROL Spam complaints]**: Number of times a message was declared as spam or junk.

* **[!UICONTROL Retries]**: Number of emails in the queue for retries.

+++

### Email - Performance by date {#email-perf-date}

>[!CONTEXTUALHELP]
>id="ajo_journey_email_performance_bydate_live"
>title="Email - Performance by date"
>abstract="The Email - Performance by date graph presents comprehensive data from the last 24 hours regarding sent emails, offering insights into key metrics like delivered and bounces, allowing for a detailed analysis of the email sending process."

![Email - Performance by date line chart of email metrics over time](assets/journey_live_email_performance_date.png)

The **[!UICONTROL Email - Performance by date]** widget offers a detailed overview of key information related to your emails, presented through a graph, providing insights into the performance trends over the last 24 hours.

+++ Learn more about Email - Performance by date metrics

* **[!UICONTROL Sent]**: Total number of emails sent.

* **[!UICONTROL Delivered]**: Number of emails successfully sent.

* **[!UICONTROL Bounces]**: Total of errors cumulated during the sending process and automatic return processing.

* **[!UICONTROL Errors]**: Total number of errors that occurred during the sending process preventing it from being sent to profiles.

* **[!UICONTROL Opens]**: Number of times your emails were opened.

* **[!UICONTROL Clicks]**: Number of times a content was clicked on in your emails.

* **[!UICONTROL Unsubscribe]**: Number of clicks on the unsubscription link.

* **[!UICONTROL Spam complaints]**: Number of times a message was declared as spam or junk.

+++

### Email - Bounce categories and reasons {#email-bounce-categories}

>[!CONTEXTUALHELP]
>id="ajo_journey_email_bounces_live"
>title="Email - Bounce categories and reasons"
>abstract="XX"

![Email - Bounce categories and Bounces reasons widgets](assets/journey_live_email_bounce.png)

The **[!UICONTROL Bounce Reasons]** and **[!UICONTROL Bounce categories]** widgets compile the available data related to bounced messages, providing detailed insights into the specific reasons and categories behind email bounces over the last 24 hours.

For more information on bounces, refer to the [Suppression list](../reports/suppression-list.md) page.

+++ Learn more about Email - Bounce categories and reasons metrics

* **[!UICONTROL Hard bounce]**: The total number of permanent errors, such as a wrong email address. This involves an error message that explicitly states that the address is invalid, such as Unknown user.

* **[!UICONTROL Soft bounce]**: The total number of temporary errors, such as a full inbox.

* **[!UICONTROL Ignored]**: The total number of temporary, such as Out of office, or a technical error, for example if the sender type is postmaster.

+++

### Email - Error reasons {#email-error-reasons}

>[!CONTEXTUALHELP]
>id="ajo_journey_email_errors_live"
>title="Email - Error reasons"
>abstract="The Email - Error reasons graphs and table enable you to identify the specific errors that occurred during the sending process in the last 24 hours."

![Email - Error reasons table with error counts by reason](assets/journey_live_email_error_reasons.png)

The **[!UICONTROL Error Reasons]** graphs and table offer visibility into the specific errors that occurred during the sending process of the last 24 hours, providing valuable information on the nature and occurrence of errors.

### Email - Excluded reasons {#email-excluded}

>[!CONTEXTUALHELP]
>id="ajo_journey_email_excluded_live"
>title="Email - Excluded reasons"
>abstract="The Excluded Reasons graphs and table illustrate the various factors that led to user profiles, excluded from the targeted audience, not receiving the message in the last 24 hours."

![Email - Excluded reasons bar chart of excluded profiles](assets/journey_live_email_excluded.png)

The **[!UICONTROL Excluded Reasons]** graphs and table present a comprehensive view of the different factors that resulted in the exclusion of user profiles from the targeted audience, resulting in the message not being received in the last 24 hours.

Refer to [this page](exclusion-list.md) for the comprehensive list of exclusion reasons.

### Email - Best recipient domain {#email-best-recipient}

>[!CONTEXTUALHELP]
>id="ajo_journey_email_best_recipient_live"
>title="Email - Best recipient domain"
>abstract="The Email - Best recipient domain graph and table provide a detailed breakdown of the domains that recipients most frequently use to open the email, offering valuable insights into recipient behavior from the last 24 hours."

![Email - Best recipient domain bar chart of delivered and bounced emails](assets/journey_live_email_best_recipient.png)

The **[!UICONTROL Email - Best recipient domain]** graph and table offer a detailed breakdown of the domains that profiles most frequently use to open your emails within the last 24 hours. This provides valuable insights into profile behavior, helping you understand preferred platforms.

### Email - Offers {#email-offers}

>[!CONTEXTUALHELP]
>id="ajo_journey_email_offers_live"
>title="Email - Offers"
>abstract="The Offers statistic and Offers detailed statistic widgets provide comprehensive insights into the performance of your offers in the last 24 hours, offering a detailed analysis of their impact over time and presenting detailed statistics for a more in-depth understanding."

>[!NOTE]
>
>The Offers widgets and metrics are only available if a decision was inserted in an email. For more information on Decision Management, refer to this [page](../offers/get-started/starting-offer-decisioning.md).

The **[!UICONTROL Offers statistic]** and **[!UICONTROL Offers statistics over time]** widgets measure your offer's success and impact on your targeted audience. It details the main information relative to your message with KPIs.

+++ Learn more about Email - Offers metrics

* **[!UICONTROL Offer sent]**: Total number of sends for the offer.

* **[!UICONTROL Offer impression]**: Number of times the offer was opened in your emails.

* **[!UICONTROL Offer clicks]**: Number of times an offer was clicked on in your emails.

+++

### Email - Optimization {#email-sto}

>[!CONTEXTUALHELP]
>id="ajo_journey_email_optimization_live"
>title="Email - Optimization"
>abstract="The Send time optimization and Optimized vs non optimized widgets provide detailed information from the last 24 hours regarding your messages, highlighting whether they have been optimized or not."

![Email - Send time optimization and Optimized vs Normal widgets](assets/journey_email_sto.png)

>[!NOTE]
>
>The **[!UICONTROL Send time optimization]** and **[!UICONTROL Optimized vs non optimized]** widgets are only available if the Send-Time Optimization option is activated for your delivery. For more information on Send-Time Optimization, refer to [this page](../building-journeys/send-time-optimization.md).

The **[!UICONTROL Send time optimization]** and **[!UICONTROL Optimized vs non optimized]** widgets detail the success of your emails depending on the sending method: optimized or normal.

+++ Learn more about Send time optimization and Optimized vs non optimized metrics

* **[!UICONTROL Delivered]**: Number of messages successfully sent, in relation to the total number of sent messages.
* **[!UICONTROL Bounces]**: Total of errors cumulated during the sending process and automatic return processing in relation to the total number of sent messages.

* **[!UICONTROL Sent]**: Total number of emails sent for the journey.

* **[!UICONTROL Opens]**: Number of times your emails were opened in the journey.

* **[!UICONTROL Clicks]**: Number of times a content was clicked in your emails.

+++

## Push notification tab {#push-live}

From your journey **[!UICONTROL Live report]**, the **[!UICONTROL Push notification]** tab details the main information relative to the push notification sent in your journey.

### Push notification - Sending performance {#push-sending-performance}

>[!CONTEXTUALHELP]
>id="ajo_journey_push_sending_performance_live"
>title="Push notification - Sending performance"
>abstract="The Push Notification Sending Performance graph summarizes essential data about your push notification such as Errors or Delivered messages from the last 24 hours."

![Push notifications - Sending performance donut chart of delivery outcomes](assets/campain_push_live_sending_performance.png)

The **[!UICONTROL Push notification sending performance]** graph offers a thorough overview of data related to push notifications sent within the past 24 hours. It provides insights into essential metrics such as delivered and bounces, allowing for a detailed examination of the push notifications sending process. 

+++ Learn more about Push notification - Sending performance metrics

* **[!UICONTROL Delivered]**: Number of messages successfully sent.

* **[!UICONTROL Bounces]**: Total of errors cumulated during the sending process and automatic return processing.

* **[!UICONTROL Errors]**: Total number of errors that occurred during the sending process preventing it from being sent to profiles.

+++

### Push notification - Statistics {#push-statistics}

>[!CONTEXTUALHELP]
>id="ajo_journey_push_statistics_live"
>title="Push notification - Statistics"
>abstract="The Push Statistics table provides data on recipient activity for your push notification from the last 24 hours."

![Push notification - Statistics table of push notification metrics](assets/journey_live_push_statistics.png)

**[!UICONTROL Push notification - Statistics]** table provides a concise summary of essential data related to your push notifications, including key metrics such as the number of targeted messages and number of successfully delivered messages within the last 24 hours.

+++ Learn more about Push notification - Statistics metrics

* **[!UICONTROL Targeted]**: Number of profiles targeted for any action such as send email or SMS.

* **[!UICONTROL Excluded]**: Number of profiles which have been excluded by Adobe Journey Optimizer.

* **[!UICONTROL Sent]**: Total number of push notifications sent.

* **[!UICONTROL Delivered]**: Number of push notifications successfully sent.

* **[!UICONTROL Bounces]**: Total of errors cumulated during the sending process and automatic return processing.

* **[!UICONTROL Errors]**: Total number of errors that occurred during the sending process preventing it from being sent to profiles.

* **[!UICONTROL Opens]**: Number of times your push notification was opened. Opens can be 0 or lower than the actual number if the app does not send the app-open event. Opens appears only in the last 24 hours report.
+++

### Push notification - Breakdown by platform {#push-breakdown}

>[!CONTEXTUALHELP]
>id="ajo_journey_push_breakdown_live"
>title="Push notification - Breakdown by platform"
>abstract="The Breakdown by Platform graphs and table provide a breakdown of the success of your push notifications in the last 24 hours based on the recipient's operating system."

![Push notification - Breakdown by platform bar chart of push results](assets/journey_push_breakdown.png)

The **[!UICONTROL Push notification - Breakdown by platform]** graph and table provide a detailed analysis of the success of your push notifications, offering insights based on your profile's operating system. This breakdown enhances your understanding of how well your push notifications perform across different platforms.

### Push notification - Sending summary {#push-sending-summary}

>[!CONTEXTUALHELP]
>id="ajo_journey_push_sending_summary_live"
>title="Push notification - Sending summary"
>abstract="The Push Notification Sending Summary graph displays the data available for sent push notifications from the last 24 hours."

![Push notification - Sending summary line chart over time](assets/journey_live_push_sending.png)

The **[!UICONTROL Push notification summary]** graph offers a dynamic representation, displaying an analysis of your push notifications activity within the last 24 hours. This graphical representation provides a comprehensive breakdown of sent push notifications.

+++ Learn more about Push notification - Sending summary metrics

* **[!UICONTROL Sent]**: Total number of push notifications sent.

* **[!UICONTROL Delivered]**: Number of push notifications successfully sent.

* **[!UICONTROL Bounces]**: Total of errors cumulated during the sending process and automatic return processing.

* **[!UICONTROL Errors]**: Total number of errors that occurred during the sending process preventing it from being sent to profiles.

* **[!UICONTROL Opens]**: Number of times your push notifications were opened. Opens can be 0 or lower than the actual number if the app does not send the app-open event. Opens appears only in the last 24 hours report.

* **[!UICONTROL Clicks]**: Number of times a content was clicked on in your push notifications.

+++

### Push notification - Error reasons {#push-error}

>[!CONTEXTUALHELP]
>id="ajo_journey_push_error_reasons_live"
>title="Push notification - Error reasons"
>abstract="The Error Reasons graphs and table enable you to identify the specific errors that occurred the last 24 hours during the sending process."

![Push notification - Error reasons donut chart of sending errors](assets/journey_live_push_error.png)

The **[!UICONTROL Error Reasons]** table and graphs provide you with the capability to identify the specific errors that occurred during the sending process of your push notifications, offering detailed insights into any issues encountered in the last 24 hours.

### Push notification - Excluded reasons {#push-excluded}

>[!CONTEXTUALHELP]
>id="ajo_journey_push_excluded_reasons_live"
>title="Push notification - Excluded reasons"
>abstract="The Excluded Reasons graphs and table illustrate the various factors that led to user profiles, excluded from the targeted audience, not receiving the message in the last 24 hours."

![Push notification - Excluded reasons donut chart of excluded profiles](assets/journey_live_push_excluded.png)

The **[!UICONTROL Excluded Reasons]** graphs and table display the different reasons that prevented user profiles, excluded from the targeted profiles, from receiving your push notifications within the last 24 hours.

Refer to [this page](exclusion-list.md) for the comprehensive list of exclusion reasons.

## Mobile tab {#sms-live}

### SMS - Statistics {#sms-statistics}

>[!CONTEXTUALHELP]
>id="ajo_journey_sms_statistics_live"
>title="SMS - Statistics"
>abstract="The SMS Sending Statistics table summarizes essential data about your Mobile messages such as Targeted or Delivered messages from the last 24 hours."

![SMS - Statistics table of SMS sending metrics](assets/journey_live_sms_statistics.png)

The **[!UICONTROL SMS - Statistics]** table provides a concise summary of essential data related to your Mobile messages, encompassing key metrics such as the number of targeted messages and the count of successfully delivered messages from the last 24 hours.

+++ Learn more about SMS - Statistics metrics

* **[!UICONTROL Targeted]**: Number of user profiles who qualify as target profiles.

* **[!UICONTROL Excluded]**: Number of user profiles, excluded from the targeted profiles, who did not receive the message.

* **[!UICONTROL Sent]**: Total number of Mobile messages sent.

* **[!UICONTROL Clicks]**: Number of times a content was clicked on in your Mobile messages.

* **[!UICONTROL Bounces]**: Total of errors cumulated during the sending process and automatic return processing.

* **[!UICONTROL Errors]**: Total number of errors that occurred during the sending process preventing it from being sent to profiles.

+++

### SMS - Performance by date {#sms-performance}

>[!CONTEXTUALHELP]
>id="ajo_journey_sms_performance_live"
>title="SMS - Performance by date"
>abstract="The SMS Performance by Date widget provides key information from the last 24 hours about your messages through a graphical representation."

![SMS - Performance by date line chart of SMS metrics over time](assets/journey_live_sms_performance.png)

The **[!UICONTROL SMS - Performance by date]** widget offers a detailed overview of key information related to your messages, presented through a graph, providing insights into the performance trends over the last 24 hours.

+++ Learn more about SMS - Performance by date metrics

* **[!UICONTROL Sent]**: Total number of Mobile messages sent.

* **[!UICONTROL Bounces]**: Total of errors cumulated during the sending process and automatic return processing.

* **[!UICONTROL Errors]**: Total number of errors that occurred during the sending process preventing it from being sent to profiles.

+++

### SMS - Bounces reasons {#sms-bounces}

>[!CONTEXTUALHELP]
>id="ajo_journey_sms_bounces_live"
>title="SMS - Bounces reasons"
>abstract="The Bounces Reasons graphs and table contain the data available from the last 24 hours related to bounced messages."

![SMS - Bounces reasons donut chart of bounced messages](assets/journey_sms_bounce_reasons.png)

The **[!UICONTROL SMS - Bounces reasons]** graphs and table provide a comprehensive overview of data related to bounced Mobile messages, delivering valuable insights into the specific reasons behind instances of Mobile message bounces in the last 24 hours.

### SMS - Error reasons {#sms-error}

>[!CONTEXTUALHELP]
>id="ajo_journey_sms_error_live"
>title="SMS - Error reasons"
>abstract="The SMS - Error Reasons graphs and table enable you to identify the specific errors that occurred in the last 24 hours during the sending process."

![SMS - Error reasons donut chart of sending errors](assets/journey_sms_error.png)

The **[!UICONTROL SMS - Error Reasons]** graphs and table allow you to identify the specific errors that occurred during the sending process of your Mobile messages, facilitating a thorough analysis of any issues encountered in the last 24 hours.

### SMS - Excluded reasons {#sms-excluded}

>[!CONTEXTUALHELP]
>id="ajo_journey_sms_excluded_live"
>title="SMS - Excluded reasons"
>abstract="The Excluded Reasons graphs and table illustrate the various factors that led to user profiles, excluded from the targeted audience, not receiving the message in the last 24 hours."

![SMS - Excluded reasons donut chart of excluded profiles](assets/journey_live_sms_excluded.png)

The **[!UICONTROL SMS - Excluded Reasons]** graphs and table visually depict the diverse factors that led to the exclusion of user profiles from the targeted audience, preventing them from receiving your Mobile messages.

Refer to [this page](exclusion-list.md) for the comprehensive list of exclusion reasons.

<!--
### SMS - Clicks by links {#sms-clicks}

![](assets/journey_sms_clicks.png)

The **[!UICONTROL SMS - Clicks by links]** widget offers essential insights into your visitors' engagement with the URLs included in your messages, providing valuable information about which links attract the most interaction within the last 24 hours.
-->

## In-app tab {#in-app-live}

### In-app performance {#inapp-performance}

>[!CONTEXTUALHELP]
>id="ajo_journey_inapp_performance_live"
>title="In-app performance"
>abstract="The In-app performance KPIs provide essential insights into your visitors' engagement with In-app messages in the last 24 hours.'"

![In-App performance widget with impression and interaction counts](assets/journey_live_inapp_performance.png)

The **[!UICONTROL In-app performance]** KPIs provide essential insights into your profiles' engagement with In-app messages in the last 24 hours, providing essential metrics to assess the effectiveness and impact of the In-app messages included in your journey.

+++ Learn more about In-app - Performance metrics

* **[!UICONTROL Impressions]**: total number of In-app messages delivered to all users.

    >[!NOTE]
    >
    >To ensure that an Impression is counted, the user must meet two criteria:
    >* Qualification within the In-app experience, achieved by reaching the specific In-app activity in their journey.
    >* Meeting the conditions specified in the Trigger rules.
    > 
    >Due to the second criterion, there may be notable variations between the number of targeted profiles and the count of unique impressions.

* **[!UICONTROL Interactions]**: total number of engagements with your In-app message. This includes any actions taken by the users, such as clicks, dismissals, or any other interactions.

+++

### In-app summary {#inapp-summary}

>[!CONTEXTUALHELP]
>id="ajo_journey_inapp_summary_live"
>title="In-app summary"
>abstract="The In-app summary graph illustrates the progression of your In-app impressions and interactions over the last 24 hours."

![In-App summary line chart of impressions and interactions over time](assets/journey_live_inapp_summary.png)

The **[!UICONTROL In-app summary]** graph illustrates the progression of your In-app impressions and interactions over the last 24 hours, providing a comprehensive overview of your In-app messages performance.

+++ Learn more about In-app summary metrics

* **[!UICONTROL Impressions]**: total number of In-app messages delivered to all users.

    >[!NOTE]
    >
    >To ensure that an Impression is counted, the user must meet two criteria:
    >* Qualification within the In-app experience, achieved by reaching the specific In-app activity in their journey.
    >* Meeting the conditions specified in the Trigger rules.
    > 
    >Due to the second criterion, there may be notable variations between the number of targeted profiles and the count of unique impressions.

* **[!UICONTROL Interactions]**: total number of engagements with your In-app message. This includes any actions taken by the users, such as clicks, dismissals, or any other interactions.

+++

### Interactions by type {#interactions-type}

>[!CONTEXTUALHELP]
>id="ajo_journey_inapp_interactions_live"
>title="Interactions by type"
>abstract="The Interactions by type graphs and table details how users interacted with your in-app message by tracking any click, dismiss, or interaction from the last 24 hours."

![Interactions by type donut chart for in-app messages](assets/journey_live_inapp_interactions.png)

The **[!UICONTROL Interactions by type]** graphs and table detail how users interacted with your In-app message by tracking any click, dismiss, or interaction.

{{$include /help/_includes/do-not-localize/reports/ai-augmented-journey-live-report.md}}
