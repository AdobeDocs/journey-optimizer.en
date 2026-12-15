---
solution: Journey Optimizer
product: Journey Optimizer
title: Create a dataset to collect events
description: Learn how to create a dataset to collect events
feature: Ranking, Datasets, Decisioning
role: Developer
level: Experienced
hide: true
exl-id: 96c1326f-be40-4738-8997-a67dc14872bb
version: Journey Orchestration
TQID: 'https://experienceleague.adobe.com/U-4AWTYWPOzBhtT3gxE6ORtMI8jNKOZGns-0P3t7-lE'
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: a4cb03e1-327e-499d-9de8-e0c0db8a63a2
    internal-label: Decision capabilities
  - id: a984631b-2bae-4860-9b15-69c41a799dcb
    internal-label: APIs and SDKs
  - id: 69102627-e6ba-56f5-ae85-9cc5357f529e
    internal-label: Offers
  - id: aeebb91a-f216-4d5f-8da1-3a7e6f696ed0
    internal-label: Data management activity
subfeature_v2:
  - id: a7a194a0-75e2-4913-8a83-14714fbf68e6
    internal-label: Decisioning API
  - id: eb547372-2a95-4d13-b0fd-f720c9895880
    internal-label: Edge Decisioning
  - id: 687cafea-8a14-5656-a74f-20be1c58b419
    internal-label: Ranking
  - id: d6e5c7fd-c1d6-4137-98cd-138ccde6752f
    internal-label: Datasets
role_v2:
  - id: ff6a42d2-313e-452e-93a6-792e4fad9ff8
    internal-label: Developer
level_v2:
  - id: d378ca77-2da1-4f39-ad92-1917fe974a38
    internal-label: Experienced
topic_v2:
  - id: ebde5b41-29c9-4f5e-9ef6-1197e85409e3
    internal-label: Data management
---
# Create a dataset to collect events {#create-dataset}

>[!BEGINSHADEBOX]

**On this page:** Build the Experience Event schema and dataset needed to capture proposition interactions, so you can feed decisioning feedback into your AI ranking models.

>[!ENDSHADEBOX]

To collect experience events, you first need to create a dataset where these events will be sent.

Start by creating the schema that will be used in your dataset:

1. From the **[!UICONTROL Data Management]** menu, select **[!UICONTROL Schema]**.

1. Click **[!UICONTROL Create schema]**, in the top right, select **[!UICONTROL Experience Event]** and click **Next**.

    ![Create schema screen at the Select a class step with the Experience Event base class selected next to Individual Profile and Other, and Cancel and Next buttons at the top right.](../../offers/assets/ai-ranking-xdm-event.png)

    >[!NOTE]
    >
    >Learn more about XDM schemas and fields groups in the [XDM System overview documentation](https://experienceleague.adobe.com/docs/experience-platform/xdm/home.html){target="_blank"}.

1. Enter a name and description for your schema and click **Finish**.
    ![Create schema screen at the Name and review step with empty Schema display name and Description fields, and Cancel, Back and Finish buttons at the top right.](../../offers/assets/ai-ranking-xdm-event-2.png)

1. From the **[!UICONTROL Field groups]** section on the left, select **[!UICONTROL Add]**.

    ![Untitled schema composition screen with the XDM ExperienceEvent class and the Add button of the Field groups section highlighted in the left panel.](../../offers/assets/ai-ranking-fields-groups.png)

1. In the **[!UICONTROL Search]** field, type "proposition interaction".

1. Select the **[!UICONTROL Experience Event - Proposition Interactions]** field group and click **[!UICONTROL Add field groups]**.

    ![Add field groups dialog with proposition interaction typed in the search field and the Experience Event - Proposition Interactions field group selected, the cursor on the Add field groups button.](../../offers/assets/ai-ranking-add-field-group.png)

    >[!CAUTION]
    >
    >The schema that will be used in your dataset must have the **[!UICONTROL Experience Event - Proposition Interactions]** field group associated with it. Otherwise you will not be able to use it in your AI model.

1. Save the schema.

>[!NOTE]
>
>Learn more about building schemas in [Basics of schema composition](https://experienceleague.adobe.com/docs/experience-platform/xdm/schema/composition.html#understanding-schemas){target="_blank"}.

You are now ready to create a dataset using this schema. To do this, follow the steps below:

1. From the **[!UICONTROL Data Management]** menu, select **[!UICONTROL Datasets]** and go to the **[!UICONTROL Browse]** tab.

1. Click **[!UICONTROL Create dataset]** and select **[!UICONTROL Create dataset from schema]**.

    ![Create dataset screen with the Create dataset from schema card highlighted next to the Create dataset from CSV file card.](../../offers/assets/ai-ranking-create-dataset-from-schema.png)
    
1. Select the schema you just created from the list and click **[!UICONTROL Next]**.

1. Provide a unique name for the dataset in the **[!UICONTROL Name]** field and click **[!UICONTROL Finish]**.

    ![Create dataset from schema screen at the Configure dataset step with a dataset name entered in the Name field, an empty Description field, and Cancel, Back and Finish buttons.](../../offers/assets/ai-ranking-dataset-name.png)

>[!NOTE]
>
>This dataset can now be selected to collect event data when creating an [AI model](../ranking/create-ai-models.md).
