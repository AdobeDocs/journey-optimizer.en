---
solution: Journey Optimizer
product: journey optimizer
title: Get started with IP warmup plans
description: Learn how to implement an IP warmup plan
feature: IP Warmup Plans
topic: Administration
role: Admin
level: Experienced
keywords: IP, deliverability
exl-id: 393f051d-b86d-4b4f-b564-7a9ae3a5d4b8
TQID: 'https://experienceleague.adobe.com/xjJKrCXUmQY5sZu2w-B09agQh-tb4qkSXM0Vh2-TDnc'
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: bb359667-ec7d-4d4b-8663-5850fc219d32
    internal-label: Administration
  - id: d556b755-390a-43f0-be32-a08cf6236126
    internal-label: Configuration
  - id: fe338112-e2ce-4876-8989-fc4d497613f1
    internal-label: Email
subfeature_v2:
  - id: e30b0a1a-b594-47b8-af94-1e3a2be6df11
    internal-label: Get started
  - id: c343082f-e963-4f57-a96b-b64d27f8118e
    internal-label: IP warmup plans
  - id: b3a93754-a8b8-46eb-9421-7eccaeeb3dff
    internal-label: Best practices
role_v2:
  - id: c66ffd68-0f65-42bb-aa23-b4020f12e0bd
    internal-label: Admin
level_v2:
  - id: d378ca77-2da1-4f39-ad92-1917fe974a38
    internal-label: Experienced
topic_v2:
  - id: b5ce8718-c3af-4fdb-a1a9-fca32f83a87c
    internal-label: Implementation
  - id: c1579802-ddd4-4214-8a91-97b2066abe11
    internal-label: Troubleshooting
  - id: eddd9b14-83bd-4ff4-9072-54a4a484abb7
    internal-label: Administration
---
# Get started with IP warmup plans {#ip-warmup-gs}

>[!BEGINSHADEBOX]

**On this page:** Understand how IP warmup plans help you progressively increase sending volume to build sender reputation, and discover the key steps to implement one in Adobe Journey Optimizer.

>[!ENDSHADEBOX]

With [!DNL Journey Optimizer], you can easily perform IP warmup workflows directly from the user interface in a standardized and efficient way that follows the best practices for optimal deliverability. When emails are sent using a new platform, Internet service providers (ISPs) are suspicious of IP addresses that are not recognized. If large volumes of emails are suddenly sent, the ISPs often mark them as spam.

To avoid being marked as spam, you can progressively increase the volume sent using the IP warmup plan feature. This new option in the **[!UICONTROL Administration]** menu allows you to automate volume management and simplifies the warmup process without requiring complex journey configurations.

>[!NOTE]
>
>Before implementing your IP warmup plan, learn about deliverability fundamentals, reputation building, and best practices in this [IP warmup deliverability guide](ip-warmup-deliverability-guide.md).

➡️ [Learn how to create and execute an IP warmup plan in this video](#video)

>[!AVAILABILITY]
>
>This capability can only be enabled on production-type sandboxes.

<!--
Benefits

* Standardization on Campaign which will be easy for practitioners too > why?

* No more pain of creating queries, audiences and testing those as system will create the audiences. 

* Ease of excluding domains and changing the plan with help of simple toggles to exclude OR by editing numbers inline or create new phases or reupload plan if drastic change. No more pain of editing audience definitions, journey conditions

* There is an expectation that with this, it will ease around 30% of effort and will be much better experience for consultant/partner/practitioner - right from planning to execution to reporting
-->

The key steps to implement an IP warmup plan are as follows:

1. You first need to create one or more campaigns with the IP warmup option enabled. [Learn more](ip-warmup-campaign.md)

1. Create an IP warmup plan in [!DNL Journey Optimizer] and upload the Excel sheet prepared with the help of your deliverability consultant. [Learn more](ip-warmup-plan.md)

1. Select a campaign for each phase of your plan and activate the corresponding runs. [Learn more](ip-warmup-execution.md)

## How-to video {#video}

Learn how to create and execute an IP warmup plan.

>[!VIDEO](https://video.tv.adobe.com/v/3432637/?learn=on)

>[!NOTE]
>
>Learn more about increasing your email reputation with IP warming in the [Deliverability Best Practice Guide](https://experienceleague.adobe.com/docs/deliverability-learn/deliverability-best-practice-guide/additional-resources/generic-resources/increase-reputation-with-ip-warming.html).

## Additional resources {#additional-resources}

Explore these helpful blog posts for more in-depth guidance on IP warmup:

* [Adobe Journey Optimizer Deliverability Guide: From Zero Reputation to Inbox Hero](https://experienceleaguecommunities.adobe.com/t5/journey-optimizer-blogs/adobe-journey-optimizer-deliverability-guide-from-zero/ba-p/761950) - Comprehensive guide covering reputation fundamentals, warmup calendars, monitoring, and troubleshooting best practices.

* [Understanding how to set up the IP warmup schedules](https://experienceleaguecommunities.adobe.com/t5/journey-optimizer-blogs/ajo-ip-warmup-understanding-how-to-set-up-the-ip-warmup/ba-p/761949) - Learn how to schedule the activation and send time of your runs around the daily batch segmentation job to avoid the "no qualified profiles" error.

* [Advanced features in IP warm-up plans](https://experienceleaguecommunities.adobe.com/t5/journey-optimizer-blogs/advanced-features-in-ajo-ip-warm-up-plans-granular-controls-for/ba-p/761958) - Discover advanced capabilities and granular controls for optimizing your IP warmup strategy.

* [IP warm-up troubleshooting](https://experienceleaguecommunities.adobe.com/t5/journey-optimizer-blogs/ajo-ip-warm-up-troubleshooting-audience-delays-and-smart-retry/ba-p/761952) - Find solutions to common issues such as audience delays and learn about smart retry mechanisms.

{{$include /help/_includes/do-not-localize/configuration/ai-augmented-ip-warmup-gs.md}}
