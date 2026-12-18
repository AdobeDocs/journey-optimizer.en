---
solution: Journey Optimizer
product: journey optimizer
title: Work with rule sets
description: Learn how to create and apply rule sets
feature: Rules
topic: Content Management
role: User
level: Intermediate
keywords: message, frequency, rules, pressure
exl-id: 80bd5a61-1368-435c-9a9a-dd84b9e4c208
TQID: 'https://experienceleague.adobe.com/sWjIVlyPh0ySD1s-TLxJu9zmItbncoxKO0u3DVjVt-8'
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: fd59660e-de8a-4bfb-85dc-7fa546030c49
    internal-label: Conflict & prioritization
  - id: d556b755-390a-43f0-be32-a08cf6236126
    internal-label: Configuration
  - id: 736fce34-6237-51e6-acd3-371abb174feb
    internal-label: Rules
subfeature_v2:
  - id: f3fe4813-f254-4f8f-99cc-24bd67f119e1
    internal-label: Rules set configuration
role_v2:
  - id: b69b2659-1057-424e-8fc5-ed9e016dc554
    internal-label: User
level_v2:
  - id: b5a62a22-46f7-4f0d-b151-3fc640bef588
    internal-label: Intermediate
topic_v2:
  - id: aa2f3246-cb95-4b30-8899-fdf7d73550cc
    internal-label: Reporting
---
# Frequency capping by channel and communication type {#rule-sets}

>[!BEGINSHADEBOX]

**On this page:** Set frequency caps by channel and communication type so you can limit how many messages a profile receives and avoid overwhelming customers with similar communications.

>[!ENDSHADEBOX]

**Channel** rule sets apply capping rules to communication channels. For example, do not send more than 1 email or mobile communication per day.

Leveraging channel rule sets allows you to set frequency capping by communication type to prevent overloading customers with similar messages. For example, you can create a rule set to limit the number of **promotional communications** sent to your customers and another rule set to limit the number of **newsletters** sent to them. Depending on the type of campaign that you are creating, you can then choose to apply either the promotional communication or the newsletters rule set.

>[!NOTE]
>
>Channel capping works for all identity namespaces selected while authoring a campaign or journey. Capping is applied independently per namespace: profile counters are tracked separately for each namespace, so capping on one namespace does not affect capping on any other namespace.

## Create a channel capping rule

>[!CONTEXTUALHELP]
>id="ajo_rule_sets_channel"
>title="Define the channel(s) the rule applies to"
>abstract="Select at least one channel. Capping applies across channels as a total count."

To create a channel rule set, follow these steps:

>[!NOTE]
>
>You can create up to 10 active local rule sets for each channel domain and for the journey domain.

1. Access the **[!UICONTROL Rules sets]** list, then click **[!UICONTROL Create rule set]**.

    ![Rule Sets list with the Create rule set button](assets/rule-sets-create-button.png)

1. Select the rule set where you want to add the capping rule, or create a new rule set:

    * To use an existing rule set, select it from the list. Channel capping rules can only be added to rule sets with the "channel" domain. You can check this information in the rule sets lists, in the **[!UICONTROL Domain]** column.

        ![Rule Sets list with the Domain column](assets/journey-capping-list.png)

    * To create the capping rule inside a new rule set, click **[!UICONTROL Create rule set]**, specify a unique name for the rule set and select "Channel" from the **[!UICONTROL Rule Set Domain]** drop-down, then click **[!UICONTROL Save]**.

      ![Create rule set dialog with the Rule Set Domain drop-down](assets/rule-sets-create.png)

1. In the rule set screen, click the **[!UICONTROL Add Rule]** button and define a unique name for the rule.

1. The **Category** field specifies the category of message the rule applies to. For now, this field is read-only as only the **[!UICONTROL Marketing]** category is available.

   ![Add Rule dialog for a channel capping rule with Marketing as the Category](assets/rule-set-channels.png)

1. In the **[!UICONTROL Capping count]** field, set the capping for your rule, meaning the maximum number of messages that can be sent to an individual user profile each month, week or day or hour - according to your selection in the following fields.

1. From the **[!UICONTROL Reset capping frequency]** drop-down list, select if you want the capping to be applied hourly, daily, weekly or monthly. Frequency cap is based on the selected calendar period. It is reset at the beginning of the corresponding time frame.

   The expiry of the counter for each period is as follows:

   * **[!UICONTROL Hourly]** - The frequency cap is valid for the selected number of hours. The counter automatically resets at the beginning of each time window. For a 1-hour frequency cap, it resets every hour, coinciding with the end of a UTC hour. For caps of several hours, the time windows are fixed and start at the hour (UTC) when the rule was created. For example, with a 6-hour cap on a rule created at 22:21 UTC, the windows are 22:00-04:00, 04:00-10:00, 10:00-16:00 and 16:00-22:00 UTC, so two emails sent at 14:25 and 16:45 UTC can both be delivered.
   * **[!UICONTROL Daily]** - The daily frequency cap is valid for the day until 23:59:59 UTC and resets to 0 at the start of the next day.
   * **[!UICONTROL Weekly]** - The frequency cap is valid until Saturday 23:59:59 UTC of that week. The expiry date applies regardless of when the rule was created. For example, if the rule is created on Thursday, this rule is valid until Saturday at 23:59:59.
   * **[!UICONTROL Monthly]** - The frequency cap is valid until the last day of the month at 23:59:59 UTC. For example, the monthly expiration for January is 01-31 23:59:59 UTC.

   >[!IMPORTANT]
   >
   >The profile counter value updates once the communication is delivered. Please be cognizant of this when you are sending large volumes of communications as the throughput could result in the recipient getting the email minutes or even hours after the initiation of the communication (in the case that you are sending millions of communications simultaneously). This matters in the case that a recipient receives two communications close together. We suggest spacing communications apart by at least two hours where possible to give sufficient time for the recipient to receive the communication and the counter value to update accordingly.

1. The **[!UICONTROL Every]** field allows you to repeat the frequency capping rules over multiple hours, days, weeks, or months, depending on the specified duration. Example: apply the frequency capping rule for 2 weeks.

   Make sure you enter a value that matches the selected duration type: 1-23 for Hourly, 1-30 for Daily, 1-4 for Weekly, and 1-3 for Monthly.

   The counter automatically resets to 0 when a new time window begins. For a 2-day frequency cap, this reset occurs every two days at midnight UTC.

1. Select the channel(s) you want to use for this rule: **[!UICONTROL Email]**, **[!UICONTROL Mobile message]**, **[!UICONTROL Push notification]**, **[!UICONTROL Direct mail]**, **[!UICONTROL WhatsApp]**, or any [custom channel](../custom-channel/get-started-custom-channel.md) you have created.

   ![Channel field of a capping rule with Push notification and WhatsApp selected](assets/rule-sets-channels.png)

   Select several channels if you want to apply capping across all selected channels as a total count.

   For example, set capping to 5, and select both the Email and Mobile message channels. If a profile has already received 3 marketing emails and 2 marketing mobile messages for the selected period, this profile will be excluded from the very next delivery of any marketing email or mobile message.

1. Click **[!UICONTROL Save]** to confirm the rule creation. Your message is added to the rule set, with the **[!UICONTROL Draft]** status.

   ![Rule set screen with the new capping rule in Draft status](assets/rule-set-rule-created.png)

1. Repeat the steps above to add as many rules as needed to the rule set.

1. When the capping rule is ready to be applied to messages, activate the rule set and the rule where it has been added. [Learn how to activate rule sets](../conflict-prioritization/rule-sets.md#Create)

## Apply rule sets to a message {#apply-frequency-rule}

To apply a rule set to a message, follow these steps:

1. When creating a journey or campaign message, select one of the channels you defined for your rule set and edit the content of your message.

1. In the content edition screen, click the **[!UICONTROL Add Business Rule]** button.

1. Select the rule set you created.

   ![Add Business Rule button and Rule Set selector in the content edition screen](assets/rule-set-campaign-add-rule-button.png)

   >[!NOTE]
   >
   >Only [activated](#activate-rule) rule sets display in the list.

   <!--Messages where the category selected is **[!UICONTROL Transactional]** will not be evaluated against business rules.-->

1. Before activating your journey or campaign, make sure you schedule its execution at least 10 minutes into the future.

   This allows for sufficient time to populate the counter values on the profile for the business rule you selected. If you activate the campaign immediately, the rule set counter values will not populate on the profiles of the recipients, and the message will not be counted toward their frequency capping rules for the custom rule sets. In addition, the capping may not work correctly for journeys and campaigns activated immediately and API triggered campaigns.

   ![Campaign start options in the Schedule section of a campaign](assets/rule-set-schedule-campaign.png)

1. You can view the number of profiles excluded from delivery in the [Customer Journey Analytics report](../reports/report-gs-cja.md), and in the [Live report](../reports/live-report.md), where frequency rules will be listed as a possible reason for users excluded from delivery.

>[!NOTE]
>
>Several rules can apply to the same channel, but once the lower cap is reached, the profile will be excluded from the next deliveries.

When testing frequency rules, it is recommended to use a newly created [test profile](../audience/creating-test-profiles.md), because once a profile's frequency cap is reached, there is no way to reset the counter until the next period. Deactivating a rule will allow capped profiles to receive messages, but it will not remove or delete any counter increments.

>[!CAUTION]
>
>Frequency capping rules also apply when sending [proofs](../content-management/proofs.md). If a test profile has already reached the frequency cap limit, proofs will show as finished but no email will be delivered.

<!--add a new section for default priority namespace.-->

<!--
## Example: combine several rules {#frequency-rule-example}

You can combine several message frequency rules, such as described in the example below.

1. [Create a rule](#create-new-rule) called *Overall Marketing Capping*:

   * Select all channels.
   * Set capping to 12 monthly.

   ![](assets/message-rules-ex-overall-cap.png)

1. To further restrict the number of marketing-based push notifications that a user is sent, create a second rule called *Push Marketing Cap*:

   * Select Push channel.
   * Set capping to 4 monthly.

   ![](assets/message-rules-ex-push-cap.png)

1. Save and [activate](#activate-rule) the rule.

1. [Create a message](../building-journeys/journey-action.md) for every channel you want to communicate through and select the **[!UICONTROL Marketing]** category for each message. [Learn how to apply a frequency rule](#apply-frequency-rule)

   ![](assets/journey-message-category.png)

In this scenario, an individual profile:
* can receive up to 12 marketing messages per month;
* but will be excluded from marketing push notifications after they have received 4 push notifications.
-->

## How-to video {#video}

>[!VIDEO](https://video.tv.adobe.com/v/3435531?quality=12)

➡️ **See it in practice:** Learn how to implement [daily frequency capping in Adobe Journey Optimizer](https://experienceleaguecommunities.adobe.com/t5/journey-optimizer-blogs/elevate-customer-experience-with-daily-frequency-capping-in-ajo/ba-p/761510){target="_blank"} in this community use case.

{{$include /help/_includes/do-not-localize/conflict-prioritization/ai-augmented-channel-capping.md}}
