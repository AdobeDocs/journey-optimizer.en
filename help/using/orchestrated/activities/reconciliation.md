---
solution: Journey Optimizer
product: journey optimizer
title: Use the Reconciliation activity
description: Learn how to use the Reconciliation activity in an Orchestrated campaign
exl-id: 0d5cfffe-bc6c-40bc-b3e1-5b44368ac76f
version: Campaign Orchestration
TQID: https://experienceleague.adobe.com/lWFTptRrn3B5r0sHSaN5qCWDLBZC74H3N-7eo8rRgdU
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
# Reconciliation {#reconciliation}

>[!BEGINSHADEBOX]

**On this page:** Learn how to use the Reconciliation targeting activity to match external or unidentified data with existing records in the database during an Orchestrated campaign.

>[!ENDSHADEBOX]

>[!CONTEXTUALHELP]
>id="ajo_orchestration_reconciliation"
>title="Reconciliation activity"
>abstract="The **Reconciliation** activity is a **Targeting** activity which allows you to define the link between Adobe Journey Optimizer and the data in a work table." 

>[!CONTEXTUALHELP]
>id="ajo_orchestration_reconciliation_field"
>title="Reconciliation select field"
>abstract="Reconciliation select field" 

>[!CONTEXTUALHELP]
>id="ajo_orchestration_reconciliation_condition"
>title="Reconciliation create condition"
>abstract="Reconciliation create condition" 

>[!CONTEXTUALHELP]
>id="ajo_orchestration_reconciliation_complement"
>title="Reconciliation generate complement"
>abstract="Reconciliation generate complement" 

The **[!UICONTROL Reconciliation]** activity is a **[!UICONTROL Targeting]** activity which allows you to define the link between the data in Adobe Journey Optimizer and the data in a work table, for example data loaded from an external file.

The **[!UICONTROL Enrichment]** activity lets you add additional data to your Orchestrated campaign, for example, by combining data from multiple sources or linking to a temporary resource. In contrast, the **[!UICONTROL Reconciliation]** activity is used to match unidentified or external data with existing resources in the database.

**[!UICONTROL Reconciliation]** requires that the related records already exist in the system. For instance, if you import a purchase file listing products, timestamps, and customer information, both the products and customers must already be present in the database to establish the link.

## Configure the Reconciliation activity {#reconciliation-configuration}

>[!CONTEXTUALHELP]
>id="ajo_orchestration_reconciliation_targeting"
>title="Targeting dimension"
>abstract="Select the new targeting dimension. A dimension lets you define the targeted population: recipients, app subscribers, operators, subscribers, etc. By default, the current targeting dimension is selected." 

>[!CONTEXTUALHELP]
>id="ajo_orchestration_reconciliation_rules"
>title="Reconciliation rules"
>abstract="Select reconciliation rules to use for the deduplication. To use attributes, select the **Simple attributes** option and choose the source and destination fields. To create your own reconciliation condition using the rule builder, select the **Advanced reconciliation conditions** option."

>[!CONTEXTUALHELP]
>id="ajo_orchestration_reconciliation_targeting_selection"
>title="Select the targeting dimension"
>abstract="Select the targeting dimension for your inbound data to reconcile with." 
>additional-url="https://experienceleague.adobe.com/docs/campaign-web/v8/audiences/gs-audiences-recipients.html#targeting-dimensions" text="Targeting dimensions"

>[!CONTEXTUALHELP]
>id="ajo_orchestration_keep_unreconciled_data"
>title="Keep unreconciled data"
>abstract="By default, non reconciled data are kept in the outbound transition and available in the worktable for future use. To remove unreconciled data, desactivate the **Keep unreconciled data** option." 

>[!CONTEXTUALHELP]
>id="ajo_orchestration_reconciliation_attribute"
>title="Reconciliation attribute"
>abstract="Select the attribute to use to reconciliate data, and click Confirm." 

Follow these steps to configure the **[!UICONTROL Reconciliation]** activity:

1. Add a **[!UICONTROL Reconciliation]** activity to the canvas.

1. Choose a new targeting dimension to define who you are targeting such as recipients or subscribers.

1. Set the field(s) to use for matching your incoming data with existing profiles.

1. To match data using basic fields, select **[!UICONTROL Simple attributes]**.

1. Set the matching fields:

    * **[!UICONTROL Source]**: lists the incoming data fields.

    * **[!UICONTROL Destination]**: refers to fields in the selected targeting dimension.

    A match occurs when both values are equal, for example, matching by **[!UICONTROL Email]** to identify profiles.

    ![Reconciliation rules section of the Reconciliation activity pane](../assets/workflow-reconciliation-criteria.png)

1. To add more matching rules, click **[!UICONTROL Add rule]**. All conditions must be met for a match to occur.

1. For more complex conditions, choose **[!UICONTROL Advanced reconciliation conditions]**. Use the [rule builder](../orchestrated-rule-builder.md) to define custom logic.

1. To filter which data to reconcile, click **[!UICONTROL Create filter]** and define your condition in the rule builder.

1. By default, unmatched records are kept in the outbound transition and stored in the worktable. To remove these, enable the **[!UICONTROL Keep unreconciled data]** option.

## Example {#example-reconciliation}

This example uses the **[!UICONTROL Reconciliation]** activity in Adobe Journey Optimizer to ensure that emails are sent only to recognized customers. The data flows in through a **[!UICONTROL Build audience]** activity that targets users with previous orders. The **[!UICONTROL Reconciliation]** activity then matches this incoming data to existing profiles in the database using the email field.

![Orchestrated campaign flow from Build audience to Reconciliation to Email](../assets/workflow-reconciliation-sample-1.0.png)

{{$include /help/_includes/do-not-localize/orchestrated/ai-augmented-activities-reconciliation.md}}
