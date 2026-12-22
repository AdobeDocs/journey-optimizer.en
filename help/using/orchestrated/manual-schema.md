---
solution: Journey Optimizer
product: journey optimizer
title: Configuration steps
description: Learn how to create relational schemas directly through the user interface.
exl-id: 8c785431-9a00-46b8-ba54-54a10e288141
version: Campaign Orchestration
TQID: https://experienceleague.adobe.com/vSXJMXYZECaVuB8PkrEB4Y9AXgJBHMq0bGd8Nb-BGh4
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: b423a773-0a58-4a77-b65d-3dd4ae6ef841
    internal-label: Campaign Orchestration
  - id: b3538224-471e-4c63-a444-9b19d89ae29c
    internal-label: Activities
topic_v2:
  - id: c7d04a2c-412a-4c9d-9d7a-4456eaa5adeb
    internal-label: Governance
  - id: e0eb8757-182f-49f3-94a4-1587d16f5094
    internal-label: Personalization
  - id: ebde5b41-29c9-4f5e-9ef6-1197e85409e3
    internal-label: Data management
subfeature_v2:
  - id: b5e335a9-0e5f-4dda-8845-c4ac5dca2be4
    internal-label: Orchestration activities
---
# Set up a manual relational schema {#manual-schema}

>[!BEGINSHADEBOX]

**On this page:** Learn how to manually create a relational schema in the user interface, add attributes, link schemas, and create and enable a dataset for Orchestrated campaigns.

>[!ENDSHADEBOX]

Relational schemas can be created directly through the user interface, enabling detailed configuration of attributes, primary keys, versioning fields, and relationships.  

The following example manually defines the **Loyalty Memberships** schema to illustrate the required structure for Orchestrated campaigns.

1. [Create a relational schema manually](#schema) using the Adobe Experience Platform interface.

1. [Add attributes](#schema-attributes) such as customer ID, membership level, and status fields.

1. [Link your schema](#link-schema) to built-in schemas such as Recipients for campaign targeting.

1. [Create a dataset](#dataset) based on your schema and enable it for use in Orchestrated campaigns.

1. [Ingest data](ingest-data.md) into your dataset from supported sources.

➡️ [Learn more about manual relational schemas in Adobe Experience Platform documentation](https://experienceleague.adobe.com/en/docs/experience-platform/xdm/ui/resources/schemas#create-manually)

## Create your schema {#schema}

>[!NOTE]
>
> The **[!UICONTROL View relationships diagram]** from the **[!UICONTROL Relationship]** tab is read-only. To create or edit a relationship, open the schema from the **[!UICONTROL Browse]** tab instead.

Start by creating a new relational schema manually in Adobe Experience Platform. This process allows you to define the schema structure from scratch, including its name and behavior.

1. Log in to Adobe Experience Platform.

1. Navigate to the **[!UICONTROL Data Management]** > **[!UICONTROL Schema]** menu.

1. Click **[!UICONTROL Create Schema]**.

1. Select **[!UICONTROL Relational]** as your **Schema type**.

    ![Select schema type menu with the Relational option on the Schemas page](assets/admin_schema_1.png){zoomable="yes"}

1. Choose **[!UICONTROL Create manually]** to build schema by manually adding fields.

1. Enter your **[!UICONTROL Schema display name]**.

    ![Create relational schema page with the Schema display name entered](assets/schema_manual_8.png){zoomable="yes"}

1. Click **Finish** to proceed to your schema creation.

You can now start adding attributes to your schema to define its structure.

## Add attributes to your schema {#schema-attributes}

Next, add attributes to define the structure of your schema. These fields represent the key data points used in Orchestrated campaigns, such as customer identifiers, membership details, and activity dates. Defining them accurately ensures reliable personalization, segmentation, and tracking. 

Any schema used for targeting must include at least one identity field of type `String` with an associated identity namespace. This ensures compatibility with Adobe Journey Optimizer's targeting and identity resolution capabilities.

+++The following features are supported when creating relational schemas in Adobe Experience Platform

* **ENUM**  
  ENUM fields are supported in both DDL-based and manual schema creation, allowing you to define attributes with a fixed set of allowed values.

* **Schema Label for Data Governance**  
  Labeling is supported at the schema field level to enforce data governance policies such as access control and usage restrictions. For more details, refer to [Adobe Experience Platform documentation](https://experienceleague.adobe.com/docs/experience-platform/xdm/home.html).

* **Composite Key**  
  Composite primary keys spanning multiple fields are supported in relational schema definitions, enabling the use of multiple fields together to uniquely identify records.

+++

1. In the canvas, click ![Add](assets/do-not-localize/Smock_AddCircle_18_N.svg) next to your **Schema name** to start adding attributes.

    ![Add button next to the schema name in the schema editor canvas](assets/schema_manual_1.png){zoomable="yes"}

1. Enter your attribute **[!UICONTROL Field name]**, **[!UICONTROL Display name]** and **[!UICONTROL Type]**.

    In this example, we added the attributes detailed in the table below to the **Loyalty memberships** schema.

    +++ Attributes examples

    | Attribute Name       | Data Type | Additional Attributes  |
    |-|-|-|
    | customer             | STRING    | Primary Key             |
    | membership_level     | STRING    | Required                |
    | points_balance       | INTEGER   | Required                |
    | enrollment_date      | DATE      | Required                |
    | last_status_change   | DATE      | Required                |
    | expiration_date      | DATE      | -                       |
    | is_active            | BOOLEAN   | Required                |
    | lastmodified         | DATETIME  | Required                |

    +++ 

1. Assign the appropriate fields as the **[!UICONTROL Primary Key]** and **[!UICONTROL Version Descriptor]**.

    When creating a manual schema, ensure the following essential fields are included:

    * At least one primary key
    * A version identifier, such as a `lastmodified` field of type `datetime` or `number`.
    * For Change Data Capture (CDC) ingestion, a special column named `_change_request_type` of type `String`, which indicates the type of data change (e.g., insert, update, delete) and enables incremental processing. Note that `_change_request_type` should not be part of the table schema, it should only be added to the data file during ingestion.

    ![Keys panel in the schema editor showing the primary key and version identifier](assets/schema_manual_2.png){zoomable="yes"}

1. Click **[!UICONTROL Save]**.

After creating and saving attributes, you can link the schema with other relational schemas by defining relationships.

➡️ [Learn more about relational schemas in Adobe Experience Platform documentation](https://experienceleague.adobe.com/en/docs/experience-platform/xdm/schema/relational#how-relational-schemas-differ-from-standard-xdm-schemas)

## Link schemas {#link-schema}

Creating a relationship between two schemas lets you enhance Orchestrated campaigns with data beyond the primary profile schema.

1. From your newly created schema, select the attribute you want to use as the link and click **[!UICONTROL Add relationship]**.

    ![Add relationship action in the Field properties pane of the schema editor](assets/schema_manual_3.png){zoomable="yes"}

1. Choose the **[!UICONTROL Reference schema]** and **[!UICONTROL Reference field]** to establish the relationship with.

    In this example, the `customer` attribute is linked to the `recipients` schema.

    ![Add relationship dialog linking the customer attribute to the Recipients schema](assets/schema_manual_4.png){zoomable="yes"}

1. Enter a Relationship name from current schema and from reference schema.

1. Click **[!UICONTROL Apply]** once configured.

## Create a dataset for the schema {#dataset}

After defining your schema, you can now create a dataset based on it. The dataset stores your ingested data and must be enabled for Orchestrated campaigns to be accessible.

1. Navigate to the **[!UICONTROL Data Management]** > **[!UICONTROL Datasets]** menu and click **[!UICONTROL Create dataset]**.

    ![Create dataset button on the Datasets overview page](assets/schema_manual_5.png){zoomable="yes"}

1. Select **[!UICONTROL Create dataset from schema]**.

1. Choose your previously created schema, here **Loyalty memberships**, and click **[!UICONTROL Next]**.

    ![Select schema step of Create dataset from schema with a schema selected](assets/schema_manual_6.png){zoomable="yes"}

1. Enter a **[!UICONTROL Name]** for your **[!UICONTROL Dataset]** and click **[!UICONTROL Finish]**.

You now need to enable your Dataset for Orchestrated campaigns.

## Enable dataset for orchestrated campaigns {#enable}

>[!CONTEXTUALHELP]
>id="ajo_oc_enable_dataset_for_oc"
>title="Orchestrated campaigns"
>abstract="After creating your dataset, you need to explicitly enable it for Orchestrated campaigns. This step ensures your dataset is available for real-time orchestration and personalization within Adobe Journey Optimizer." 


After creating your dataset, you need to explicitly enable it for Orchestrated campaigns. This step ensures your dataset is available for real-time orchestration and personalization within Adobe Journey Optimizer.

Refer to [Adobe Developer documentation](https://developer.adobe.com/journey-optimizer-apis/references/orchestrated-campaign-dataset#tag/DatasetEnablement) to validate or enable Orchestrated Campaign Extension on Dataset.

1. Locate your dataset in the **[!UICONTROL Datasets]** list.

1. From the **[!UICONTROL Datasets]** settings, enable the **Orchestrated campaigns** option to mark the dataset available for use in your Orchestrated campaigns.

    ![Orchestrated Campaigns toggle in the dataset properties pane](assets/schema_manual_7.png){zoomable="yes"}

1. Wait a few minutes for the enablement process to complete. Note that data ingestion and campaign use will only be possible once this setting is fully activated.

You can now start ingesting data into your schema using the source of your choice. 

➡️ [Learn how to ingest data](ingest-data.md)

If a schema or dataset returns an error code, see [Relational schema and dataset errors](relational-schema-errors.md).

{{$include /help/_includes/do-not-localize/orchestrated/ai-augmented-manual-schema.md}}
