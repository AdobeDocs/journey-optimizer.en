---
solution: Journey Optimizer
product: journey optimizer
title: Set quiet hours
description: Learn how to create and apply quiet hours
feature: Rules
topic: Content Management
role: User
level: Intermediate
keywords: message, frequency, rules, pressure
exl-id: defebd53-fa80-4720-acdc-0f41ceb00214
TQID: 'https://experienceleague.adobe.com/I-zCSU3tp4n-i-EEkx118svN7R9bfUh0phCB-B5ZZ5Q'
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
  - id: e23d48b5-7858-4d45-9c56-9e2b4be8500e
    internal-label: Business rules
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
  - id: bce87dde-a4ab-44c9-8a18-ad66e4ddb377
    internal-label: Customer experience
---
# Set quiet hours {#quiet-hours}

>[!BEGINSHADEBOX]

**On this page:** Define time-based exclusions for email, mobile, push, WhatsApp, and custom channels so you can avoid messaging customers at the wrong times and respect their preferences and compliance requirements.

>[!ENDSHADEBOX]

## What are quiet hours 

**Quiet hours** let you define time-based exclusions for **Email**, **Mobile message**, **Push**, **WhatsApp**, and [custom channels](../custom-channel/get-started-custom-channel.md). They ensure that no messages are sent during specific periods of time, helping you respect customer preferences and compliance requirements.

You can apply quiet hours through **rule sets**, which can be assigned to individual actions in campaigns or journeys for precise control.

By streamlining these processes, you can enhance customer experience, save time, and ensure compliance with communication rules:

* **Do not wake up your customer** - *The right customer, right channel, right time* is the mantra of many marketers, so it makes sense that timing is a critical part of the customer journey. By setting a Quiet hours rule, brands have better control over when contacts are receiving messages, ensuring they are getting them when they are more likely to take action on your message.
* **Convenience** - Easily intercept communications across campaigns & journeys when you need to prevent an audience from receiving a message without needing to stop the entire journey or campaign. 
* **Time Saving** - Manage exclusions in one place by creating a **time-based rule**, instead of adding multiple condition nodes with custom expressions.  
<!--* **Extra Safeguard** - Benefit from an extra safeguard in case audience criteria or time-window configurations were incorrectly set, ensuring individuals are still excluded when they should be.--> 

➡️ [Discover this feature in video](#video)

## Guardrails & limitations

* **Supported channels** - Email, Mobile message, Push, WhatsApp, and custom channels.
* **Propagation delay** – Updates to a quiet hours rule may take up to 12 hours to be applied to channel actions that already use that rule.
* **High-volume latency** – In cases of high-volume communications, the system may take additional time to begin successfully enforcing quiet hour suppressions.

<!--* **Custom actions** – For custom actions, only quiet hours rules are enforced. If a rule set also includes other rules (e.g., frequency capping), those rules are ignored.-->
<!--* **Pre-suppression window** – The system begins suppressing communications 30 minutes before quiet hours start, ensuring that no messages are delivered once the quiet period begins.-->

## Create Quiet hours rules

To set quiet hours, create a rule inside a custom rule set. [Learn how to create rule sets](../conflict-prioritization/rule-sets.md#Create). Follow these steps:

1. Navigate to **[!UICONTROL Business rules]** to access the rule sets inventory.

1. Choose an existing custom rule set or create a new one:

   +++Create a Quiet hours rule in an existing rule set

   Select the rule set from the inventory. Quiet hours rules can only be added to rule sets with the "channel" domain. You can check this information in the **[!UICONTROL Domain]** column.

      ![](assets/journey-capping-list.png)

   +++

   +++Create a Quiet hours rule in a new rule set

   Click **[!UICONTROL Create rule set]**, enter a unique name, and select "Channel" from the **[!UICONTROL Rule Set Domain]** drop-down.

      ![](assets/rule-sets-create.png)

   +++

   >[!NOTE]
   >
   >Quiet hours can only be defined in **custom rule sets**. The global rule set does not support quiet hours configuration.

1. In the rule set screen, click **[!UICONTROL Add Rule]** and provide a unique name for the rule.

1. The **Category** field specifies the category of message the rule applies to. For now, this field is read-only and defaults to **[!UICONTROL Marketing]**.

1. In the **[!UICONTROL Rule type]** drop-down, select **[!UICONTROL Quiet hours]**.

   ![](assets/quiet-hours-type.png)

1. In the **[!UICONTROL Dates & times]** section, define when to apply quiet hours:

   1. In the **[!UICONTROL Time zone]** drop-down, apply a standard time zone to all recipients in the audience, regardless of their individual time zones.

      To use the time zone field from each profile, select **[!UICONTROL Use recipients local time zone]**. [Learn more on time zone management in journeys](../building-journeys/timezone-management.md#timezone-from-profiles)

      >[!IMPORTANT]
      >
      >If a profile has no time zone value, quiet hours are not enforced for that profile, and there is no fallback to a default time zone. Missing time zone data on profiles is the most common reason recipient-based quiet hours do not apply as expected.

   1. Specify the time period at which quiet hours should apply.

      * **[!UICONTROL Weekly]** - Choose specific days of the week and a timeslot. You can also enforce the rule **[!UICONTROL All day]**.

         ![](assets/quiet-hours-weekly.png)

         When a weekly period crosses midnight, the selected day is the day the period starts. For example, a Monday 9:00 PM–9:00 AM period covers Monday 9:00 PM through Tuesday 9:00 AM; it does not cover Monday 12:00 AM–9:00 AM.

         Review weekly periods together to make sure they cover the intended days continuously, especially at midnight and at the start or end of the week. For example, a Saturday and Sunday all-day period combined with Monday–Friday 9:00 PM–9:00 AM periods leaves Monday 12:00 AM–9:00 AM uncovered. To extend quiet hours through Monday 9:00 AM, include Sunday in the 9:00 PM–9:00 AM period.

      * **[!UICONTROL Custom date]** - Choose specific dates in the calendar and a timeslot. You can also enforce the rule **[!UICONTROL All day]**.

         ![](assets/quiet-hours-custom.png)

   1. Click the **[!UICONTROL Add more dates]** button to add up to 5 separate periods.

      ![](assets/quiet-hours-date.png)

1. In the **[!UICONTROL Handling actions during quiet hours]** section, choose how messages are treated during the selected period of time:

   ![](assets/quiet-hours-queue.png)

   * **[!UICONTROL Queue message]** - Messages are sent at the completion of the quiet hours period unless in Paused state.
  
     >[!NOTE]
     >
     >If a message remains in a queued state for a profile for more than 7 days, the message will be discarded.

   * **[!UICONTROL Discard message]** - Messages are never sent.

     >[!NOTE]
     >
     >If you select **[!UICONTROL Discard]** and apply this rule to a journey action, the profile is removed from the message delivery and exited from the journey.

The rule now displays in the rule set. You can select it to display its details in the properties pane.

![](assets/quiet-hours-preview.png)

If your rule is ready, activate it and complete the configuration of your rule set. [Learn how to create and activate rule sets](../conflict-prioritization/rule-sets.md#Create)

## Best practices {#best-practices}

Use the following guidance to decide how to configure a quiet hours rule for a given set of journeys or campaigns.

### Choose a time zone mode {#choose-time-zone}

* Apply a **standard time zone** when your audience is concentrated in a single region and shares the same business hours. The same window then applies uniformly to every recipient.
* Select **[!UICONTROL Use recipients local time zone]** when your audience spans several regions, so that a window such as 10:00 PM to 7:00 AM uses each recipient's local time rather than a single reference time. When you use this mode, make sure profiles include a time zone value, as quiet hours are not enforced for profiles that do not.

### Choose a handling action {#choose-handling-action}

The right handling action depends on whether a message still makes sense once the quiet window ends:

* Use **[!UICONTROL Queue message]** for messages that stay relevant later, such as loyalty updates, reward summaries, or offers that are still valid the next morning. The message is held and delivered when the quiet hours period ends. A message that remains queued for a profile for more than 7 days is discarded.
* Use **[!UICONTROL Discard message]** for time-sensitive messages that lose their value during the quiet window, such as a flash sale that ends overnight or an abandoned cart reminder that is no longer timely. The message is never sent. When the rule applies to a journey action, the profile also exits the journey.

>[!TIP]
>
>Combine quiet hours with [frequency capping by channel](channel-capping.md) to prevent queued messages from clustering when a quiet window ends and several messages could otherwise be released at once.

For end-to-end examples that apply this guidance to real journeys — a single-region healthcare provider using a fixed time zone with queueing, and a global e-commerce brand using recipient time zones with both queue and discard — see the community article [Quiet Hours in Adobe Journey Optimizer: Timing Is the Last Mile of Personalization](https://experienceleaguecommunities.adobe.com/adobe-journey-optimizer-15/quiet-hours-in-adobe-journey-optimizer-timing-is-the-last-mile-of-personalization-249785){target="_blank"}.

## Apply Quiet hours to journeys and campaigns {#apply}

Once your rule is saved and the rule set is activated, you can apply it to actions in journeys and campaigns. Supported channels: **Email, Mobile message, Push, WhatsApp, custom channels**. Browse the tabs below for more details.

>[!BEGINTABS]

>[!TAB Apply Quiet hours to channel actions in journeys]

1. Open your journey, select a [channel action](../building-journeys/journey-action.md) and edit the content of your message.
1. Click the **[!UICONTROL Add Business Rule]** button and select the rule set containing the Quiet hours rule.

   ![](assets/quiet-hours-apply.png)

   >[!NOTE]
   >
   >Only [activated](#activate-rule) rule sets display in the list.

1. Activate your journey.

>[!TAB Apply Quiet hours to campaign actions]

1. Edit your campaign and access the **[!UICONTROL Actions]** tab.
1. In the **[!UICONTROL Business rules]** section, select the rule set containing the Quiet hours rule.

   ![](assets/quiet-hours-campaign.png)

   >[!NOTE]
   >
   >Only [activated](#activate-rule) rule sets display in the list.

1. Activate your campaign.

>[!ENDTABS]

## Next steps

Once your journey or campaign has been activated and executed, you can view the number of profiles excluded from the communication in the [Customer Journey Analytics report](../reports/report-gs-cja.md), and in the [Live report](../reports/live-report.md), where Quiet hours rules will be listed as a possible reason for users excluded from delivery.

   ![](assets/quiet-hours-report.png)





<!--
>[!TAB Apply Quiet hours to custom actions]

1. Open your journey and add or select a custom action in the canvas.

1. In the **[!UICONTROL Business rules]** section, select the rule set containing the Quiet hours rule.

   ![](assets/quiet-hours-custom-action.png)

   >[!NOTE]
   >
   >Only [activated](#activate-rule) rule sets display in the list.

1. Activate your journey.
-->


## How-to video {#video}

Learn how to use the quiet hours feature in Adobe Journey Optimizer.

>[!VIDEO](https://video.tv.adobe.com/v/3475851?quality=12)

{{$include /help/_includes/do-not-localize/conflict-prioritization/ai-augmented-quiet-hours.md}}
