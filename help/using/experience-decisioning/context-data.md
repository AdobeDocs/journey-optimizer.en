---
title: Leverage context data in Decisioning
description: Learn how to leverage context data in Decisioning
feature: Decisioning
topic: Integrations
role: User
level: Intermediate
exl-id: ddc4b681-020b-4433-b4b3-3791c41907c9
version: Journey Orchestration
TQID: 'https://experienceleague.adobe.com/tL3mwS9sDtSkSVljry1EeqPnYn4U34TvXCg5jX2ej3M'
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: a4cb03e1-327e-499d-9de8-e0c0db8a63a2
    internal-label: Decision capabilities
  - id: a984631b-2bae-4860-9b15-69c41a799dcb
    internal-label: APIs and SDKs
subfeature_v2:
  - id: a7a194a0-75e2-4913-8a83-14714fbf68e6
    internal-label: Decisioning API
  - id: eb547372-2a95-4d13-b0fd-f720c9895880
    internal-label: Edge Decisioning
role_v2:
  - id: b69b2659-1057-424e-8fc5-ed9e016dc554
    internal-label: User
level_v2:
  - id: b5a62a22-46f7-4f0d-b151-3fc640bef588
    internal-label: Intermediate
---
# Leverage context data in Decisioning {#context}

>[!BEGINSHADEBOX]

**On this page:** Define and feed context data from Adobe Experience Platform into Decisioning so you can use real-time information sent at the time of the decision request in your decision rules and ranking formulas.

>[!ENDSHADEBOX]

With Decisioning, you can leverage any information available in Adobe Experience Platform to perform various actions such as creating [decision rules](rules.md) or [ranking formulas](ranking/ranking.md).

For example, you can design a decision rule that requires the current weather to be ≥80 degrees at the time the decision request is made.

>[!NOTE]
>
>Context data is defined in Adobe Experience Platform and is sent in at the time of a decision request. It does not include historical data.
>
>Decisioning based on context attributes is not supported in [API triggered campaigns](../campaigns/api-triggered-campaigns.md#guardrails). This capability is available in Limited Availability. Contact your Adobe representative to gain access.

To use context data, you first need to define the data you want to make available in Decisioning. Once done, this data seamlessly integrates into Decisioning in the **[!UICONTROL Context Data]** tab available when creating a decision rule. You can also leverage the data when editing a ranking formula.

![Create rule screen with the Context Data tab selected in the Fields panel, listing folders of an experience event schema such as Device, Environment, Experience and Identity Map.](assets/decision-rules-context.png)

The steps to feed Decisioning with Adobe Experience Platform data are as follows: 

1. Create an **Experience Event schema**  in Adobe Experience Platform and its associated **dataset**. [Learn how to create schemas](https://experienceleague.adobe.com/en/docs/experience-platform/xdm/ui/resources/schemas){target="_blank"}

1. Create a new Adobe Experience Platform datastream:

    1. Navigate to the **[!UICONTROL Datastreams]** menu and select **[!UICONTROL New Datastream]**.

    1. In the **[!UICONTROL Event Schema]** drop-down list, select the Experience Event schema created earlier then click **[!UICONTROL Save]**.

        ![New Datastream configuration step with Name and Description fields and an Event Schema drop-down, plus Cancel, Save and Save and Add Mapping buttons at the top right.](assets/decision-rule-context-datastream.png)

    1. Click **[!UICONTROL Add service]** and select "Adobe Experience Platform" as the service. In the **[!UICONTROL Event Dataset]** drop-down list, select the event dataset created earlier and enable the **[!UICONTROL Adobe Journey Optimizer]** option.

        ![Add Service screen with Adobe Experience Platform as the service, an event dataset selected, and the Edge Segmentation and Adobe Journey Optimizer options checked, with Offer Decisioning left unchecked.](assets/decision-rules-context-datastream-service.png)

Once the datastream is saved, the selected dataset's information is automatically fetched and integrated into Decisioning, typically becoming available within approximately 24 hours.

For further guidance on how to work with Adobe Experience Platform, explore the following resources:

* [Experience Data Model (XDM) schemas](https://experienceleague.adobe.com/en/docs/experience-platform/xdm/schema/composition){target="_blank"}
* [Datasets](https://experienceleague.adobe.com/en/docs/experience-platform/catalog/datasets/overview){target="_blank"}
* [Datastreams](https://experienceleague.adobe.com/en/docs/experience-platform/datastreams/overview){target="_blank"}

{{$include /help/_includes/do-not-localize/experience-decisioning/ai-augmented-context-data.md}}
