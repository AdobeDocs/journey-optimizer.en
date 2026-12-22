---
solution: Journey Optimizer
product: journey optimizer
title: Use the Deduplication activity
description: Learn how to use the Deduplication activity
exl-id: 4aa79448-f75a-48d5-8819-f4cb4baad5c7
version: Campaign Orchestration
TQID: https://experienceleague.adobe.com/JyOhHRf04YYgLLtThIu6oK68UGmztfgiKhXME-cYJ6c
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
# Deduplication {#deduplication}

>[!BEGINSHADEBOX]

**On this page:** Learn how to use the Deduplication targeting activity in an Orchestrated campaign to remove duplicate records from the results of inbound activities before using the targeted data.

>[!ENDSHADEBOX]

>[!CONTEXTUALHELP]
>id="ajo_orchestration_deduplication_fields"
>title="Fields to identify duplicates"
>abstract="In the **Fields to identify duplicates** section, click the **Add attribute** button to specify the fields for which the identical values allow the duplicates to be identified, such as: email address, first name, last name, etc. The order of the fields allows you to specify those to process first."

>[!CONTEXTUALHELP]
>id="ajo_orchestration_deduplication"
>title="Deduplication activity"
>abstract="The **Deduplication** activity allows you to delete duplicates in the results of the inbound activities. It is mostly used following targeting activities, and before activities that allow the use of targeted data."

>[!CONTEXTUALHELP]
>id="ajo_orchestration_deduplication_complement"
>title="Generate a complement"
>abstract="You can generate an additional outbound transition with the remaining population, which was excluded as a duplicate. To do this, toggle on the **Generate complement** option"

>[!CONTEXTUALHELP]
>id="ajo_orchestration_deduplication_settings"
>title="Deduplication settings"
>abstract="To delete duplicates in the incoming data, define the deduplication method in the fields below. By default, only one record is kept. You should also select the deduplication mode based on an expression or an attribute. By default, the record to keep out of the duplicates is randomly selected."

The **[!UICONTROL Deduplication]** activity is a **[!UICONTROL Targeting]** activity. This activity allows you to delete duplicates in the result(s) of the inbound activities, for example duplicated profiles in the recipient list. The **[!UICONTROL Deduplication]** activity is generally used following targeting activities, and before activities that allow the use of targeted data.

## Configure the Deduplication activity{#deduplication-configuration}

Follow these steps to configure the **[!UICONTROL Deduplication]** activity:


1. Add a **[!UICONTROL Deduplication]** activity to your Orchestrated campaign.

1. In the **[!UICONTROL Fields to identify duplicates]** section, click the **[!UICONTROL Add attribute]** button to specify the fields for which the identical values allow the duplicates to be identified, such as: email address, first name, last name, etc. The order of the fields allows you to specify those to process first. 

    ![Add attribute button in the Fields to identify duplicates section](../assets/deduplication-1.png)

1. In the **[!UICONTROL Deduplication settings]** section, choose how many unique records to keep using the Duplicates to keep field. The default is 1, which keeps one record per duplicate group. Set it to 0 to keep all duplicates.

    For example, if records A and B are duplicates of Y and record C is a duplicate of Z:

    * **If the value of the field is 1**: Only the Y and Z records are kept.
    * **If the value of the field is 0**: All records (A, B, C, Y, Z) are kept.
    * **If the value of the field is 2**: C and Z are kept, plus two values from A, B, and Y, randomly or based on your deduplication method.    

1. Choose a **[!UICONTROL Deduplication Method]**, this defines how the system decides which records to keep from each group of duplicates:

    * **[!UICONTROL Random selection]**: Randomly selects the record to be kept out of the duplicates.
    * **[!UICONTROL Using an expression]**: Keeps records with the highest or lowest value based on an expression you define.
    * **[!UICONTROL Non-empty values]**: Keeps records where the selected field is not empty, e.g. keep only profiles with a phone number.
    * **[!UICONTROL Following a list of values]**: Allows you to prioritize specific values for one or more fields, e.g. you can give priority to records with "Country" set to France. Click **[!UICONTROL Attribute]** to choose a field or create a custom expression. Use the **[!UICONTROL Add button]** to enter preferred values in the priority order.

    ![Deduplication method drop-down in the Deduplication settings section](../assets/deduplication-2.png)

1. Check the **[!UICONTROL Generate complement]** option if you wish to exploit the remaining population. The complement consists of all the duplicates. An additional transition will then be added to the activity.

## Example{#deduplication-example}

In the following example, a **[!UICONTROL Deduplication]** activity is used to remove duplicate records from the target audience before sending a delivery. The audience is first filtered to include only profiles with a non-empty Email field. Then, the **[!UICONTROL Deduplication]** activity uses the Email address to identify and exclude duplicates.

![Campaign flow with Build audience, Deduplication and Email activities](../assets/deduplication-3.png)

{{$include /help/_includes/do-not-localize/orchestrated/ai-augmented-activities-deduplication.md}}
