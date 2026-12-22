---
solution: Journey Optimizer
product: journey optimizer
title: Use Adobe Experience Platform data for personalization
description: Learn how to use Adobe Experience Platform data for personalization.
badge: label="Limited Availability" type="Informative"
feature: Personalization, Rules
topic: Personalization
role: Developer
level: Intermediate
keywords: expression, editor
exl-id: 2fc10fdd-ca9e-46f0-94ed-2d7ea4de5baf
TQID: 'https://experienceleague.adobe.com/DRnUwE5hO6ysGY9D9NeqgAHESjd8HHsCpiHDeqHLiJo'
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: fda7be7c-b81e-42c0-95a9-616e5b893c03
    internal-label: Build expressions
  - id: e27fbada-1278-56f5-ac8f-e77b392cb15b
    internal-label: Personalization
  - id: 736fce34-6237-51e6-acd3-371abb174feb
    internal-label: Rules
subfeature_v2:
  - id: cb09dcb7-3367-4b63-b02c-8a1356eb876e
    internal-label: Main functions
  - id: f0577040-fadd-46a1-b0ae-9c7f828bb2da
    internal-label: Collection management functions
role_v2:
  - id: ff6a42d2-313e-452e-93a6-792e4fad9ff8
    internal-label: Developer
level_v2:
  - id: b5a62a22-46f7-4f0d-b151-3fc640bef588
    internal-label: Intermediate
topic_v2:
  - id: e0eb8757-182f-49f3-94a4-1587d16f5094
    internal-label: Personalization
---
# Use Adobe Experience Platform data for personalization {#aep-data}

>[!BEGINSHADEBOX]

**On this page:** Learn how to use the datasetLookup helper function in the personalization editor to retrieve fields from Adobe Experience Platform record datasets and personalize your content.

>[!ENDSHADEBOX]

>[!AVAILABILITY]
>
>This feature is currently available to all customers as a limited availability release.

Journey Optimizer allows you to leverage data from Adobe Experience Platform record datasets in the personalization editor to [personalize your content](../personalization/personalize.md). Before starting, datasets needed for lookup personalization must first be enabled for lookup. Detailed information is available in this section: [Use Adobe Experience Platform data](../data/lookup-aep-data.md).

Once a dataset has been enabled for lookup personalization, you can use its data to personalize your content into [!DNL Journey Optimizer].

1. Open the personalization editor, which is available in every context where you can define personalization such as messages. [Learn how to work with the personalization editor](../personalization/personalization-build-expressions.md)

1. Navigate to the helper functions list and add the **datasetLookup** helper function to the code pane.

    ![datasetLookup helper function added to the code pane of the personalization editor](assets/aep-data-helper.png)

1. This function provides a predefined syntax to allow you to call fields from your Adobe Experience Platform datasets. The syntax is as follows:

    ```

    {{datasetLookup datasetId="datasetId" id="key" result="store" required=false}}

    ```

    * **datasetId** is the ID of the dataset you are working with.
    * **id** is the ID of the source column that should be joined with the primary identity of the lookup dataset. 

        >[!NOTE]
        >
        >The value entered for this field can be either a field ID (`profile.packages.packageSKU`), a field passed in a journey event (`context.journey.events.event_ID.productSKU`), or a static value (`sku007653`). In any case, the system will use the value and lookup into the dataset to check if it matches a key.
        >
        >If using a literal string value for the key, keep the text in quotes. Eg: `{{datasetLookup datasetId="datasetId" id="SKU1234" result="store" required=false}}`. If using an attribute value as a dynamic key, remove the quotes. Eg: `{{datasetLookup datasetId="datasetId" id=category.product.SKU result="SKU" required=false}}`

    * **result** is an arbitrary name that you need to provide to reference all the field values you are going to retrieve from the dataset. This value will be used in your code to call each field.

    * **required=false**: If required is set to TRUE, the message will only be delivered if a matching key is found. If set to false, a matching key is not required and the message can still be delivered. Note that, if set to false, it is recommended that you account for fallback or default values in your message content.

    +++Where to retrieve a dataset ID?

    Dataset IDs can be retrieved in Adobe Experience Platform user interface. Learn how to work with datasets in the [Adobe Experience Platform documentation](https://experienceleague.adobe.com/en/docs/experience-platform/catalog/datasets/user-guide#view-datasets){target="_blank"}.

    ![Dataset ID in the details pane of a dataset in Adobe Experience Platform](assets/aep-data-dataset.png)

    +++

1. Adapt the syntax to suit your needs. In this example, we want to retrieve data related to passengers' flights. The syntax is as follows:

    ```

    {{datasetLookup datasetId="1234567890abcdtId" id=profile.upcomingFlightId result="flight"}}

    ```
    
    * We are working in the dataset whose ID is "1234567890abcdtId",
    * The field we want to use to make a join with the lookup dataset is *profile.upcomingFlightId*,
    * We want to include all the field values under the "flight" reference.

1. Once the syntax to call in the Adobe Experience Platform dataset has been configured, you can specify which fields you want to retrieve. The syntax is as follows:

    ```

    {{result.fieldId}}

    ```

    >[!NOTE]
    >
    >When referencing a dataset field, make sure that you match the full field path as defined within the schema.
    >
    >There are no hard limits on the number of fields that can be pulled using the helper function. However, for best performance, it is recommended to keep the number of fields under 50 to avoid impacting throughput.

    * **result** is the value that you have assigned to the **result** parameter in the **datasetLookup** helper function. In this example, "flight".
    * **fieldID** is the ID of the field you want to retrieve. This ID is visible in [!DNL Adobe Experience Platform] user interface when browsing the record schema related to your dataset:

        +++Where to retrieve a field ID?

        Field IDs can be retrieved when previewing a dataset in Adobe Experience Platform user interface. Learn how to preview datasets in the [Adobe Experience Platform documentation](https://experienceleague.adobe.com/en/docs/experience-platform/catalog/datasets/user-guide#preview){target="_blank"}.

        ![Schema field Path in the Field properties pane of Adobe Experience Platform](assets/aep-data-field.png)

        +++

    In this example, we want to use information related to the passengers' boarding time and gate. We therefore add these two lines:

    * `{{flight._myorg.booking.boardingTime}}`
    * `{{flight._myorg.booking.gate}}`

1. Now that your code is ready, you can complete your content as usual, and test it using either simulation method: click **[!UICONTROL Simulate content]** to test content variations with sample input data or AI auto-generation, or click **[!UICONTROL Simulate content]**, then select **[!UICONTROL Simulate content (AEP profiles)]** from the dropdown to preview with test profiles. [Learn how to preview and test content](../content-management/preview-test.md)


    ![Personalization editor with a datasetLookup example for boarding time and gate](assets/aep-data-sample.png)

{{$include /help/_includes/do-not-localize/personalization/ai-augmented-aep-data-perso.md}}
