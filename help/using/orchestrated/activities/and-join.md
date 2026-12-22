---
solution: Journey Optimizer
product: journey optimizer
title: Use the AND-join activity
description: Learn how to use the AND-join activity in an Orchestrated campaign
exl-id: 1b99313e-f131-44f7-a129-f85e1977fb05
version: Campaign Orchestration
TQID: https://experienceleague.adobe.com/6mTYgjWPoUUos8rWCE5qWwPWBl4387c9SRq1U4QgreQ
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: b3538224-471e-4c63-a444-9b19d89ae29c
    internal-label: Activities
  - id: b423a773-0a58-4a77-b65d-3dd4ae6ef841
    internal-label: Campaign Orchestration
subfeature_v2:
  - id: b5e335a9-0e5f-4dda-8845-c4ac5dca2be4
    internal-label: Orchestration activities
---
# AND-join {#join}

>[!BEGINSHADEBOX]

**On this page:** Learn how to use the And-join flow control activity in an Orchestrated campaign to synchronize multiple execution branches so the campaign continues only after all preceding activities have finished.

>[!ENDSHADEBOX]

>[!CONTEXTUALHELP]
>id="ajo_orchestration_and-join"
>title="AND-join activity"
>abstract="The **And-join** activity allows you to synchronize multiple execution branches of an Orchestrated campaign. It is triggered once all of the preceding activities have finished. This allows you to make sure that certain activities are finished before continuing to execute the Orchestrated campaign."

>[!CONTEXTUALHELP]
>id="ajo_orchestration_join"
>title="Join activity"
>abstract="Placeholder for Join activity."

The **[!UICONTROL And-join]** activity is a **[!UICONTROL Flow control]** activity. It allows you to synchronize multiple execution branches of an Orchestrated campaign.

This activity only triggers its outbound transition once all the inbound transitions are activated, in other words, once all of the preceding activities have finished. This allows you to make sure that certain activities have finished before continuing to execute the Orchestrated campaign.

## Configure the And-join activity{#and-join-configuration}

>[!CONTEXTUALHELP]
>id="ajo_orchestration_and-join_merging"
>title="Merging options"
>abstract="Select which activities you want to join. In the **Primary set** drop-down, choose which inbound transition population you want to keep."

Follow these steps to configure the **[!UICONTROL AND-join]** activity:

![Merging options section in the AND-join activity properties](../assets/workflow-andjoin.png)

1. Add multiple activities, such as channel activities, to create at least two distinct execution branches.

1. Insert an **[!UICONTROL AND-join]** activity into one of the branches.

1. Under the **[!UICONTROL Merging options]** section, select all preceding activities you want to join.
 
1. From the **[!UICONTROL Primary set]** drop-down, choose the inbound transition population you want to retain.

## Example{#and-join-example}

This example illustrates two coordinated campaign branches, each featuring an email delivery, one targeting gold members and the other silver. The **[!UICONTROL AND-join]** activates once both incoming transitions are triggered, and the SMS will be sent only after both email deliveries are completed, following a 7-day delay.

![Two email branches from a Split joined by AND-join before an SMS](../assets/workflow-andjoin-example.png){zoomable="yes"}

{{$include /help/_includes/do-not-localize/orchestrated/ai-augmented-activities-and-join.md}}
