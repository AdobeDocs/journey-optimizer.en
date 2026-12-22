---
solution: Journey Optimizer
product: journey optimizer
title: Start and monitor Orchestrated campaigns with Adobe Journey Optimizer
description: Learn how to start and monitor Orchestrated campaigns with Adobe Journey Optimizer.
feature: Monitoring
exl-id: 3c1cad30-3ed7-4df1-a46a-60394a834e79
version: Campaign Orchestration
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: b423a773-0a58-4a77-b65d-3dd4ae6ef841
    internal-label: Campaign Orchestration
  - id: b3538224-471e-4c63-a444-9b19d89ae29c
    internal-label: Activities
  - id: d998adac-2f81-400b-a669-d07bb196e4eb
    internal-label: Journeys
subfeature_v2:
  - id: b5e335a9-0e5f-4dda-8845-c4ac5dca2be4
    internal-label: Orchestration activities
  - id: 9bb4b199-a2fd-5580-9021-eafbab678ff5
    internal-label: Monitoring
---

# Building retargeting queries {#retarget}

>[!BEGINSHADEBOX]

**On this page:** Learn how to build feedback-based and tracking-based retargeting rules that follow up with recipients according to how they responded to a previous Orchestrated campaign.

>[!ENDSHADEBOX]

Retargeting allows you to follow up with recipients based on how they responded to a previous Orchestrated campaign. For example, you can send a second email to recipients who received but did not click the first one.

**[!UICONTROL Orchestrated campaign]** provides two main schemas for this:

* **[!UICONTROL Message Feedback]**: captures delivery-related events, e.g. message sent, opened, bounced, etc. It also stores the execution metadata added to your messages, which you can [use to target recipients](#feedback-metadata) (Limited Availability).
* **[!UICONTROL Email Tracking]**: captures user actions, e.g. clicks and opens.

![Retargeting cycle from initial campaign to monitoring, analysis and follow-up campaign](assets/do-not-localize/retarget-schema.png){zoomable="yes"}


## Create a feedback-based retargeting rule {#feedback-retarget}

Feedback-based Retargeting Rule allows you to retarget recipients based on message delivery events captured in the **[!UICONTROL Message Feedback]** schema. These events include outcomes such as messages being sent, opened, bounced, or marked as spam.

Using this data, you can define rules to identify recipients who received a previous message enabling follow-up communication based on specific delivery statuses.

1. Create a new **[!UICONTROL Orchestrated campaign]**.

1. Add a **[!UICONTROL Build Audience]** activity and set the targeting dimension to **[!UICONTROL Recipient (caas)]**. Click **[!UICONTROL Continue]**.

1. To quickly get started, you can use a built-in **[!UICONTROL Campaign Feedback]** filter to target recipients based on message delivery events.

   +++ Detailed step-by-step

   To select a campaign feedback filter and target a delivery status, follow these steps:

   1. In the **[!UICONTROL Rule Builder]**, click **[!UICONTROL Select or save a filter]** and choose **[!UICONTROL Campaign feedback]** from the list.

   1. Select the filter rule and choose the **[!UICONTROL Behavior]** you want to target, such as **[!UICONTROL Message sent]**.

   1. Click ![folder icon ](assets/do-not-localize/folder-search.svg) to select the specific campaign you want to retarget. You have two options:
   
      * **[!UICONTROL Select a specific campaign]**: Choose a particular campaign from your list to retarget recipients who interacted with that campaign.
      
      * **[!UICONTROL Campaign from transition]**: Reference a campaign from a previous activity in your Orchestrated campaign. 
   
   +++

1. Alternatively, you can manually build custom rules. In the **[!UICONTROL Rule Builder]**, click **[!UICONTROL Add Condition]** and select **[!UICONTROL Message Feedback]** from the **[!UICONTROL Attributes Picker]**. Click **[!UICONTROL Confirm]** to create a **Message Feedback Exists such as** condition.

    ![Select attribute dialog with Message Feedback selected under Recipients](assets/retarget_1.png){zoomable="yes"}

Once the **Message Feedback Exists such as** condition is created, add conditions linked to the **[!UICONTROL Message feedback]** attribute to define which messages to target. Choose among the following options, and combine them as needed.

### Target a delivery status {#feedback-status}

Use the **[!UICONTROL Feedback Status]** attribute to target message delivery events.

1. Add another condition linked to the **[!UICONTROL Message feedback]** attribute.

1. Search for the **[!UICONTROL Feedback Status]** attribute and click **[!UICONTROL Confirm]**.

   ![Select attribute dialog with Feedback Status found under Message Feedback](assets/retarget_3.png){zoomable="yes"}

1. In the **[!UICONTROL Custom condition]** menu, choose which delivery status to track in the **[!UICONTROL Value]** drop-down. 

   ![Value drop-down of delivery statuses in the Custom condition pane](assets/retarget_4.png){zoomable="yes"}

### Target a specific Orchestrated campaign {#feedback-campaign-name}

Use the **[!UICONTROL Orchestrated Campaign Name]** attribute to target a specific Orchestrated campaign.

1. Add another condition linked to the **[!UICONTROL Message feedback]** attribute, search for **[!UICONTROL entity]**, and navigate to:

   `_experience > CustomerJourneyManagement > Entities > AJO Orchestrated Campaign entity`.

1. Select **[!UICONTROL Orchestrated Campaign Name]**.

   ![Select attribute dialog with Orchestrated Campaign Name selected](assets/retarget_5.png){zoomable="yes"}

1. In the **[!UICONTROL Custom condition]** menu, specify the campaign name in the **[!UICONTROL Value]** field.

### Target a specific message or activity {#feedback-action-name}

Use the **[!UICONTROL Orchestrated Campaign Action Name]** attribute to target a specific message or activity within an Orchestrated campaign.

1. Add another condition linked to the **[!UICONTROL Message feedback]** attribute, search for **[!UICONTROL entity]**, and navigate to:

   `_experience > CustomerJourneyManagement > Entities > AJO Orchestrated Campaign entity`.

1. Select **[!UICONTROL Orchestrated Campaign Action Name]**.

   ![Select attribute dialog with Orchestrated Campaign Action Name selected](assets/retarget_6.png){zoomable="yes"}

1. In the **[!UICONTROL Custom condition]** menu, specify the campaign action name in the **[!UICONTROL Value]** field.

   Action names can be found by clicking the ![Information icon](assets/do-not-localize/info-icon.svg) next to the Label field of your activity.

### Target a campaign ID {#feedback-campaign-id}

You can also filter by the **[!UICONTROL Campaign ID]** (UUID), which can be found in your Campaign properties.

### Target execution metadata {#feedback-metadata}

>[!AVAILABILITY]
>
>This capability is only available for a set of organizations (Limited Availability). To gain access, contact your Adobe representative.

If your messages carry execution metadata, you can target them by the key-value pairs that you added with the [`executionMetadata` helper function](../personalization/functions/helpers.md#execution-metadata).

1. Add another condition linked to the **[!UICONTROL Message feedback]** attribute and navigate to:

   `Recipients > message_feedback > _experience > customerJourneyManagement > messageExecution > metadata`.

   ![Select attribute dialog with the metadata attribute under Message Execution](assets/retarget_metadata.png){zoomable="yes"}

1. Click **[!UICONTROL Confirm]**. This attribute is a map, a list of key-value pairs, so your condition is based on a key.

1. In the **[!UICONTROL Custom condition]** menu, enter the metadata key, as it is written in the helper function, for example `campaign_type`.

1. Select an operator, then enter the value to compare, if needed. [Learn more about the operators for map attributes](edit-expressions.md#map-operators)

   ![Custom condition pane for a metadata key and value](assets/retarget_metadata_condition.png){zoomable="yes"}

### Next steps {#feedback-next-steps}

You have now configured a Feedback-based retargeting rule to identify recipients based on the delivery status or the execution metadata of a previous message, such as sent, opened, bounced, or marked as spam. With this audience defined, you can either add a follow-up email or further refine your targeting by [configuring a Tracking-based retargeting rule](#tracking-based), which uses user interaction data.

![Completed feedback-based retargeting rule in the rule builder](assets/retarget_9.png){zoomable="yes"}

## Create a Tracking-based retargeting rule {#tracking-based}

Tracking-based retargeting rule targets recipients based on their interactions with a message, using data from the **[!UICONTROL Email Tracking]** schema. It captures user actions such as email opens and link clicks.

To retarget recipients based on message interactions (e.g., open or click), use the **[!UICONTROL Email Tracking]** entity as follows:

1. Create a new **[!UICONTROL Orchestrated campaign]**.

1. Add a **[!UICONTROL Build Audience]** activity and set the targeting dimension to **[!UICONTROL Recipient (caas)]** to focus on previous Orchestrated campaign recipients.

1. To quickly get started, you can use a built-in **[!UICONTROL Campaign Feedback]** filter to target recipients based on message delivery events.

   +++ Detailed step-by-step

   To select a campaign feedback filter and target message interactions, follow these steps:

   1. In the **[!UICONTROL Rule Builder]**, click **[!UICONTROL Select or save a filter]** and choose **[!UICONTROL Campaign feedback]** from the list.

      ![Campaign feedback option in the Select or save filter menu](assets/retarget_11.png){zoomable="yes"}

   1. Select the filter rule and choose the **[!UICONTROL Behavior]** you want to target, such as **[!UICONTROL Message opened]**, or **[!UICONTROL Message clicked]**.

      ![Behavior drop-down in the Campaign feedback pane of the rule builder](assets/retarget_13.png){zoomable="yes"}

   1. Click ![folder icon ](assets/do-not-localize/folder-search.svg) to select the specific campaign you want to retarget. You have two options:
   
      * **[!UICONTROL Select a specific campaign]**: Choose a particular campaign from your list to retarget recipients who interacted with that campaign.
      
      * **[!UICONTROL Campaign from transition]**: Reference a campaign from a previous activity in your Orchestrated campaign. 
   
   +++

1. Alternatively, you can manually build custom rules. In the **[!UICONTROL Rule Builder]**, click **[!UICONTROL Add Condition]** and select **[!UICONTROL Email Tracking]** from the **[!UICONTROL Attributes Picker]**. 

   Click **[!UICONTROL Confirm]** to create a **Email Tracking Exists such as** condition.

    ![Select attribute dialog with Email Tracking selected under Recipients](assets/retarget_2.png){zoomable="yes"}

1. To target recipients' interactions with a message, add another condition linked to the **[!UICONTROL Email tracking]** attribute and search for the **[!UICONTROL Interaction Type]** attribute.

   ![Select attribute dialog with Interaction Type found under Email Tracking](assets/retarget_7.png){zoomable="yes"}

1. From the custom condition options, use **[!UICONTROL Included in]** as the operator and select one or more values depending on your use case, e.g. **[!UICONTROL Message Opened]** or **[!UICONTROL Message Link Clicked]**.

   ![Value drop-down of interaction types in the Custom condition pane](assets/retarget_8.png){zoomable="yes"}

You have now configured a Tracking-based retargeting rule to target recipients based on their interactions with a previous message, such as email opens or link clicks, using data from the **[!UICONTROL Email Tracking]** attribute. With this audience defined, you can either add a follow-up action or further refine your targeting by combining it with a [Feedback-Based retargeting rule](#feedback-retarget) to include message outcomes such as sent, bounced, or marked as spam.


![Tracking-based retargeting rule combining Message Feedback and Email Tracking conditions](assets/retarget_10.png){zoomable="yes"}

{{$include /help/_includes/do-not-localize/orchestrated/ai-augmented-retarget.md}}
