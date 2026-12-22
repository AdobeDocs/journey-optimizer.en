---
title: Data collection
description: Learn more about Decision Management feedback data collection
feature: Datasets, Decisioning
topic: Integrations
role: User, Developer
level: Experienced
hide: true
exl-id: 32e3a5b9-0633-48df-95b5-c03536be23a1
version: Journey Orchestration
TQID: 'https://experienceleague.adobe.com/T3eWw-5YmUrxJ4-QpRcLMV-OhTIwjPECR1kJZA0kuvA'
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: a4cb03e1-327e-499d-9de8-e0c0db8a63a2
    internal-label: Decision capabilities
  - id: a984631b-2bae-4860-9b15-69c41a799dcb
    internal-label: APIs and SDKs
  - id: aeebb91a-f216-4d5f-8da1-3a7e6f696ed0
    internal-label: Data management activity
subfeature_v2:
  - id: a7a194a0-75e2-4913-8a83-14714fbf68e6
    internal-label: Decisioning API
  - id: eb547372-2a95-4d13-b0fd-f720c9895880
    internal-label: Edge Decisioning
  - id: d6e5c7fd-c1d6-4137-98cd-138ccde6752f
    internal-label: Datasets
role_v2:
  - id: b69b2659-1057-424e-8fc5-ed9e016dc554
    internal-label: User
  - id: ff6a42d2-313e-452e-93a6-792e4fad9ff8
    internal-label: Developer
level_v2:
  - id: d378ca77-2da1-4f39-ad92-1917fe974a38
    internal-label: Experienced
topic_v2:
  - id: aa2f3246-cb95-4b30-8899-fdf7d73550cc
    internal-label: Reporting
  - id: d3cdead0-685a-4489-9250-4bb709942f66
    internal-label: Data collection
---
# Decision management data collection {#data-collection}

>[!BEGINSHADEBOX]

**On this page:** Understand how decisioning feedback on impressions, clicks, and custom events is collected in Adobe Experience Platform, so you can power decisioning reports, capping rules, and AI ranking models.

>[!ENDSHADEBOX]

## Understanding data collection

You can collect offer decisioning feedback in Adobe Experience Platform, including which offers are displayed and how users interact with them. This data can be used for:

* Composing [Decisioning reports](../cja-reporting.md);
* Using [capping](../items.md#capping) rules;
* Building [AI models](../ranking/ai-models.md) that can be used as a ranking method.

## Types of events

The way data is collected varies according to the event type you want to capture.

### Decision events

Each time Decisioning makes a decision, information related to that decision event is **automatically** sent to Adobe Experience Platform. <!--TBC + link-->

### Impression and click events

Decision management impressions and clicks are defined as follows:

* An **impression** event is when an offer is displayed to a user.

* A **click** event is when a user clicks or interacts with an offer.

Feedback on impressions and clicks is captured depending on the [!DNL Journey Optimizer] channel that is used.

**Emails** authored by [!DNL Journey Optimizer] **automatically** track impressions and clicks.

However, **most channels** require impressions and clicks data to be sent into Adobe Experience Platform as an **experience event**. This includes:

* Web pages using the [Adobe Experience Platform Web SDK](https://experienceleague.adobe.com/docs/experience-platform/edge/home.html){target="_blank"} to render offers

* Mobile apps using the [Adobe Experience Platform Mobile SDK](https://experienceleague.adobe.com/docs/platform-learn/data-collection/mobile-sdk/overview.html){target="_blank"} to render offers - [Learn more](https://developer.adobe.com/client-sdks/documentation/adobe-journey-optimizer-decisioning/#ab-sj-tracking-servers){target="_blank"}
* Kiosks
* Messages sent through third-party applications

<!--Mobile push notifications authored by [!DNL Journey Optimizer] - [Learn more](https://developer.adobe.com/client-sdks/documentation/adobe-journey-optimizer/api-reference/#handlenotificationresponse){target="_blank"}-->

>[!NOTE]
>
>Channels that use a decisioning API request to receive offers need feedback sent in as an experience event. In other words, if the offer needs instructions on how to render, you can assume that you should send in feedback as experience events.

### Custom events

Feedback on custom events tied to an offer can be sent into Adobe Experience Platform according to your own preferences. For example, if an offer has multiple buttons such as *Interested*, *Not interested*, etc., you may want to send in those events separately, but these can also be sent in as experience events.

## Sending in feedback data

To send in feedback data, you need to create a dataset to collect events and, for each event type, define an experience event that will be sent into Adobe Experience Platform.

* Learn how to create a dataset where the experience events will be collected in [this section](create-dataset.md).

* Learn how to define experience events to send in feedback data in [this section](schema-requirement.md).

{{$include /help/_includes/do-not-localize/experience-decisioning/ai-augmented-data-collection-data-collection.md}}
