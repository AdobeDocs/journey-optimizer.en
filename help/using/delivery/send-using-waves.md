---
solution: Journey Optimizer
product: journey optimizer
title: Send using waves
description: Schedule outbound messages to be delivered in controlled batches (waves) over time. Wave sending is available in read-audience journeys, action campaigns, and orchestrated campaigns.
feature: Journeys, Campaigns
topic: Content Management
role: User
level: Intermediate
mini-toc-levels: 1
keywords: waves, batches, schedule, journey, campaign, orchestrated, deliverability
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: d0a62d3c-b79e-47e4-929e-40ef3cffa037
    internal-label: Communication channels
  - id: d998adac-2f81-400b-a669-d07bb196e4eb
    internal-label: Journeys
  - id: a653cc2e-bc85-4353-a306-399e5b247978
    internal-label: Journey Optimizer campaigns
role_v2:
  - id: b69b2659-1057-424e-8fc5-ed9e016dc554
    internal-label: User
level_v2:
  - id: b5a62a22-46f7-4f0d-b151-3fc640bef588
    internal-label: Intermediate
---
# Send using waves {#send-using-waves}

>[!BEGINSHADEBOX]

**On this page:** Learn how to split outbound message delivery into scheduled batches, called waves, to balance load, protect sender reputation, and improve deliverability. Wave sending is available in read-audience journeys, action campaigns, and orchestrated campaigns.

>[!ENDSHADEBOX]

Instead of sending all messages at once, you can schedule delivery in controlled batches called **waves**. Wave sending helps you:

* Balance load and protect downstream systems (such as call centers or landing pages) from being overwhelmed
* Support deliverability and sender reputation, especially for high-volume sends
* Progressively ramp up delivery volume when warming a new IP or platform

You define the number of waves, their size (as a percentage of the audience or as absolute numbers), and when each wave runs.

## Limitations and guardrails {#limitations-guardrails}

The following limitations apply to wave sending in any context:

* Wave sending applies to **outbound** channels only (Email, Mobile message, Push).
* **Direct mail is not currently supported** for wave sending. You cannot send direct mail messages in waves.
* You must define at least **2 waves** and you can add up to **10 waves**.
* The minimum interval between the start of two waves is **30 minutes**.
* A wave start cannot be set in the past.

Additional context-specific constraints apply:

>[!BEGINTABS]

>[!TAB Read audience journeys]

* Wave sending is only available for read audience journeys with the **[!DNL As soon as possible]** and **[!UICONTROL Once]** scheduler types. [Learn more about the journey schedule](../building-journeys/read-audience.md#schedule)
* Wave sending is not available for recurring, event-triggered, business-event, test mode, or dry-run journeys.
* A wave start cannot be before the journey start.
* The last wave must be scheduled within **6 days and 18 hours** of the journey start. Scheduling the last wave beyond this window triggers a validation error and prevents the journey from entering test mode or going live.
* Splitting the audience into waves can take up to 1 hour. Profiles may not enter the journey until the split is complete.
* Within a single journey version, two waves never run at the same time. The next wave starts only after the previous wave has finished. For example, if waves are scheduled 1 hour apart but the first wave runs for 2 hours, the second wave starts when the first finishes—not at its originally scheduled time.
* Wave starts can be delayed when the platform applies quota limits or when system capacity is under heavy load.

>[!TAB Action campaigns]

* A wave start cannot be before the campaign start.

>[!TAB Orchestrated campaigns]

* Wave sending is configured at the **channel activity level**, independently for each channel activity in the campaign.
* Wave sending is not available for recurring or signal-triggered Orchestrated campaigns.
* A wave start cannot be before the campaign start.

>[!ENDTABS]

## Configure wave sending {#configure-wave-sending}

>[!CONTEXTUALHELP]
>id="ajo_wave_sending"
>title="Send using waves"
>abstract="Split message delivery into scheduled batches (waves) to control volume over time. You can define up to 10 waves with equal or custom sizes and timing."

>[!CONTEXTUALHELP]
>id="ajo_orchestration_wave_sending"
>title="Send using waves"
>abstract="Split message delivery into scheduled batches (waves) to control volume over time. You can define up to 10 waves with equal or custom sizes and timing."

The steps to enable wave sending depend on your context — read-audience journey or action campaign. Select the relevant tab below, then refer to the [Wave size and timing](#wave-options) section to finish configuration.

>[!BEGINTABS]

>[!TAB Read audience journeys]

To send messages in waves from a Read Audience journey, follow these steps:

1. Start your journey with a [Read Audience](../building-journeys/read-audience.md) activity.

1. Double-click the **[!UICONTROL Read Audience]** activity to open its properties and select the **[!UICONTROL Deliver journey action in waves]** option.

   ![Read Audience activity properties panel showing the Deliver journey action in waves option enabled](assets/journey-wave-option.png){width="100%"}

1. Set the **number of waves** (for example, 4).

   ![Number of waves field in the Read Audience activity set to 4](assets/journey-wave-number.png){width="80%"}

   >[!NOTE]
   >
   >You must define at least 2 waves and can add up to 10 waves.

1. Choose how to define wave size and timing as detailed in the [Wave size and timing](#wave-options) section below.

>[!TAB Action campaigns]

To send messages in waves from an action campaign, follow these steps:

1. Create or open an [Action campaign](../campaigns/create-campaign.md) that contains an outbound action (Email, Mobile message, or Push).

1. In the **[!UICONTROL Schedule]** tab of your campaign, select **[!UICONTROL Deliver campaign actions in waves]**.

   ![Campaign Schedule tab with the Deliver campaign actions in waves option selected](assets/campaign-wave-option.png){width="100%"}

   >[!NOTE]
   >
   >The **[!UICONTROL Deliver campaign actions in waves]** option is only displayed when an outbound action is selected in the campaign's **[!UICONTROL Actions]** tab. [Learn more](../campaigns/campaign-action.md)

1. Set the number of waves (for example, 4).

   >[!NOTE]
   >
   >You must define at least 2 waves and can add up to 10 waves.

1. Choose how to define wave size and timing as detailed in the [Wave size and timing](#wave-options) section below.

>[!TAB Orchestrated campaigns]

To send messages in waves from an Orchestrated campaign, follow these steps:

1. Open a channel activity (Email, Mobile message, or Push) in your orchestrated campaign canvas.

1. Go to the **[!UICONTROL Schedule]** tab of the channel activity.

1. Under **[!UICONTROL Wave schedule]**, enable the **[!UICONTROL Deliver in waves]** toggle.

    ![Channel activity Schedule tab with the Deliver in waves toggle enabled under Wave schedule](assets/oc-wave-option.png){width="90%"}

1. Set the number of waves using the **[!UICONTROL Select number of waves]** dropdown.

   >[!NOTE]
   >
   >You must define at least 2 waves and can add up to 10 waves.

1. Choose how to define wave size and timing as detailed in the [Wave size and timing](#wave-options) section below.

>[!ENDTABS]

## Wave size and timing {#wave-options}

Once you have set the number of waves, define how the audience is distributed across them and when each wave runs. Three options are available:

* [Equal waves](#equal-waves) — Split the audience into equal-sized portions with a fixed interval between wave starts. Best for straightforward, evenly timed sends.
* [Custom distribution](#custom-distribution) — Manually set each wave's size as a percentage or an absolute number of profiles. Best for progressive ramp-ups or uneven audience splits.
* [Custom schedule](#custom-schedule) — Assign a specific start date and time to each wave. Best when you need precise timing that does not follow a regular interval.

### Equal waves {#equal-waves}

By default, the audience is split into waves of equal size. Set a fixed interval between the start of each wave (for example, 2 hours). The system then schedules subsequent waves automatically—for example, first wave at 9:00 AM, second at 11:00 AM, third at 1:00 PM, fourth at 3:00 PM.

![Equal waves configuration showing a fixed interval between wave starts](assets/campaign-equal-waves.png){width="80%"}

>[!NOTE]
>
>The minimum interval between the start of two waves is **30 minutes**.

### Custom distribution {#custom-distribution}

Select the **[!UICONTROL Custom distribution]** option to define the size of each wave as a percentage of the total audience (for example, 15%, 20%, 25%, 40%).

![Custom distribution configuration with wave sizes defined as percentages of the total audience](assets/campaign-wave-percentage.png){width="80%"}

Select **[!UICONTROL Numbers]** to define the size of each wave as an absolute number of profiles (for example, 10,000; 50,000).

![Custom distribution configuration with wave sizes defined as absolute profile numbers](assets/campaign-wave-numbers.png){width="80%"}

>[!NOTE]
>
>* When using percentages, all waves must total 100%. A warning is displayed if this is not the case.
>
>* When using numbers, the system does not validate total coverage. Profiles that your waves do not cover are sent in an extra **default** wave. [Learn more](#faq)

### Custom schedule {#custom-schedule}

Select **[!UICONTROL Schedule each wave]** to define a specific start date and time for each wave. Waves do not need to be evenly spaced (for example, 9:00 AM, 11:00 AM, 5:00 PM, 8:30 PM).

![Custom schedule configuration with a specific start date and time defined for each wave](assets/campaign-wave-custom-schedule.png){width="80%"}

>[!NOTE]
>
>The minimum interval between the start of two waves is **30 minutes**.

## Use cases {#use-cases}

Wave sending helps you control when and how many messages go out, which improves deliverability, protects sender reputation, and aligns sends with your operational capacity. Consider using waves in these scenarios:

* **Call center or response management:** Limit how many messages go out per day or per hour so that downstream teams (for example, customer care) can handle responses at a manageable rate. For example, if your call center handles 200 inbound calls per hour, send five waves of 1,000 mobile messages, one hour apart.

   ![Wave sending example: 20 messages per day configured to match call center response capacity](assets/journey-waves-ex-call-center.png){width="30%"}

* **High volume and deliverability:** Avoid sending a very large audience in one shot. Spreading delivery over time helps maintain sender reputation and reduces the risk of being flagged as spam. For example, split an audience of 2,000,000 profiles into four equal waves of 500,000 profiles, started two hours apart.

* **IP warm-up:** When using a new platform or IP address, progressively increase volume (for example, 10% in the first wave, then 15%, 20%, and so on) to build sending reputation gradually. If you define wave sizes as numbers, make sure they cover the whole audience: the remaining profiles are sent in a final **default** wave, which can exceed the volume you planned.

## Frequently asked questions {#faq}

+++ What happens if the sum of my wave sizes does not equal the total audience?

* If the sum **exceeds** the audience (for example, you schedule 100,000 in the first wave for an audience of 80,000), the first wave sends to the full audience and the remaining waves have no profiles left—they do not execute.
* If the sum **is less** than the audience (for example, you define four waves totaling 40,000 profiles for an audience of 100,000), the system automatically adds a final wave named **default**. This wave sends the message to the remaining profiles (60,000 in this example), 1 minute after the last configured wave.

+++

+++ Can I assign different content or audience segments to individual waves?

No. You can only define the size and timing of each wave. The same audience and message content applies to all waves — you cannot target different segments or use different content per wave.

+++

+++ Is the audience re-evaluated before each wave, or is it fixed at activation?

The audience is **evaluated once** at activation (when the journey is triggered or the campaign/activity is started). A snapshot of qualifying profiles is taken at that point and used across all waves — audience membership is not re-evaluated before each subsequent wave.

However, **profile attributes are read at the time each wave processes**, not at activation. This means that for waves spread across multiple days:

* Personalization attributes (for example, a profile's first name or loyalty tier) reflect the profile's state at the time that wave runs.
* **Consent and suppression checks are re-applied at send time for each wave.** If a profile opts out between two waves, they will not receive messages in subsequent waves.

In summary: *who* is included is fixed upfront, but *the data used to personalize and send to those profiles* reflects their current state when their wave is processed.

+++

+++ Does wave sending work with inbound channels?

No. Wave sending applies to **outbound** channel actions only: Email, Mobile message, and Push notifications. Inbound channels (such as Web, In-app, or Code-based experiences) are not affected by wave sending configuration.

+++

+++ Does wave sending work with direct mail?

No. Wave sending is not currently supported for the **Direct mail** channel. Direct mail messages cannot be sent in waves.

+++

## See also {#see-also}

* [Use an audience in a journey](../building-journeys/read-audience.md) — configure the Read Audience activity
* [Schedule an Action campaign](../campaigns/campaign-schedule.md) — set start date, end date, and frequency
* [Channel activities in Orchestrated campaigns](../orchestrated/activities/channels.md) — configure channel activities in the orchestrated canvas

{{$include /help/_includes/do-not-localize/delivery/ai-augmented-send-using-waves.md}}