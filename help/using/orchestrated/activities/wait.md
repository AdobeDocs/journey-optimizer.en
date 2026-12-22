---
solution: Journey Optimizer
product: journey optimizer
title: Use the Wait activity in Orchestrated campaigns
description: Learn how to use the Wait activity in Orchestrated campaigns
exl-id: 11ef095b-77ec-4e2e-ab4d-49a248354f08
version: Campaign Orchestration
TQID: https://experienceleague.adobe.com/-AI0PuvH2o43jG3d6cpP9-IwD6LxL37nzFv19R-wkcQ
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
# Wait {#wait}

>[!BEGINSHADEBOX]

**On this page:** Learn how to use the Wait flow control activity to introduce a timed delay between two activities in an Orchestrated campaign for better-timed follow-ups, or to pause the campaign until data meets a condition (Limited Availability).

>[!ENDSHADEBOX]

>[!CONTEXTUALHELP]
>id="ajo_orchestration_wait"
>title="Wait activity"
>abstract="The **Wait** activity is used to delay the transition from an activity to another."

The **[!UICONTROL Wait]** activity is a **[!UICONTROL Flow control]** component used to introduce a delay between two activities in an Orchestrated campaign. This helps ensure your follow-up activities are better timed and more relevant to user engagement.

For example, you can wait a few days after an email delivery to track opens and clicks before sending a follow-up message. You can also pause the campaign until data in a table meets a condition (Limited Availability), for example until data loaded by an external process is available. [Learn how to wait until data meets a condition](#query)

## Configuration{#wait-configuration}

>[!IMPORTANT]
>
>Data in temporary tables does not persist beyond **5 days**. When you use **[!UICONTROL Duration]** or **[!UICONTROL Fixed time]** waits, ensure the elapsed time until the next activity completes within that limit so intermediate data remains available.

Follow these steps to configure the **[!UICONTROL Wait]** activity:

1. Add a **[!UICONTROL Wait]** activity into your Orchestrated campaign.

1. Select the Wait type that best fits your needs:

    * **[!UICONTROL Duration]**: Specify a delay in seconds, minutes, hours, or days before proceeding to the next activity.

    * **[!UICONTROL Fixed time]**: Set a specific date and time after which the next activity starts.

    * **[!UICONTROL Query]** (Limited Availability): Wait until the result of a query meets a condition, within a timeout. [Learn how to configure a Query wait](#query)

    ![Type dropdown in the Wait activity configuration pane](../assets/wait_activity.png)

## Example{#wait-example}

The following example illustrates the **[!UICONTROL Wait]** activity in a typical use case.  An email with a promo code is sent to profiles celebrating their birthdays. After 2 days, a mobile message is sent to the same group as a reminder that their birthday promo code is about to expire.

![Campaign flow with a Fork to Email and a Wait of 2 days before SMS](../assets/wait-example.png)

## Wait until data meets a condition {#query}

>[!IMPORTANT]
>
>This capability is only available for a set of organizations (Limited Availability). To gain access, contact your Adobe representative.

With the **[!UICONTROL Query]** type, the **[!UICONTROL Wait]** activity pauses the campaign until data in a table meets a condition, for example until a table contains a minimum number of records. The activity queries the selected schema, stores the result in an output variable, and checks this variable against a success condition.

To configure a Query wait, follow these steps:

1. In the **[!UICONTROL Type]** drop-down list, select **[!UICONTROL Query]**. A **[!UICONTROL Timeout]** outbound transition is added to the activity.

    ![Query wait on the canvas with its Transition and Timeout outbound transitions](../assets/wait-query.png)

1. Select the **[!UICONTROL Schema]** to query. If you change the schema later, the expression and the filter are cleared.

1. In the **[!UICONTROL Output expression]** section, define the value to retrieve:

    * In the **[!UICONTROL Expression]** field, select the attribute to retrieve, or build an expression. [Learn how to edit expressions](../edit-expressions.md)

    * If several records can match, select an **[!UICONTROL Aggregate function]**, for example **[!UICONTROL Count]**, **[!UICONTROL Sum]**, or **[!UICONTROL Maximum]**. With **[!UICONTROL None]**, the default, the query returns the value of a single record.

    * To query only some of the records, click **[!UICONTROL Create filter]** and define filtering rules using the rule builder.

    * In the **[!UICONTROL Output variable]** field, enter a name for the variable that stores the query result. The name must not be reserved or already used in the campaign.

1. In the **[!UICONTROL Result]** section, define the **[!UICONTROL Success condition]** that the output variable must meet for the campaign to continue. Reference the variable as `$(vars/@<variable name>)`, without quotes when the result is a number.

1. In the **[!UICONTROL Timeout]** and **[!UICONTROL Periods]** fields, set how long the activity waits for the condition to be met. The default timeout is 2 hours.

1. Connect the activities to run if the condition isn't met in time to the **[!UICONTROL Timeout]** transition, for example an [Alert](alert.md) activity.

The query runs as soon as the activity starts, then again at regular intervals while the success condition is false.
* When the condition is true, the campaign continues through the main outbound transition.
* If the condition is still false when the timeout is reached, the campaign continues through the **[!UICONTROL Timeout]** transition.
* If the query or the condition can't be evaluated, the activity stops with an error, described in the [campaign logs](../start-monitor-campaigns.md#logs-tasks).

+++Query wait example

The following example uses the **[!UICONTROL Query]** type (Limited Availability). To continue the campaign once the total price of the purchases exceeds 1,000, configure the **[!UICONTROL Wait]** activity as follows:

* **[!UICONTROL Schema]**: **Purchases**
* **[!UICONTROL Expression]**: **Price**, with the **[!UICONTROL Sum]** aggregate function
* **Filter**: **Price** is not empty
* **[!UICONTROL Output variable]**: `totalPrice`
* **[!UICONTROL Success condition]**: `$(vars/@totalPrice) > 1000`
* **[!UICONTROL Timeout]**: 2 hours

+++

>[!NOTE]
>
>Once an activity is connected to the **[!UICONTROL Timeout]** transition, you can't change the Wait type. To change it, first remove the activities connected to this transition.

{{$include /help/_includes/do-not-localize/orchestrated/ai-augmented-activities-wait.md}}

