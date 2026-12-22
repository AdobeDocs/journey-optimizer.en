---
solution: Journey Optimizer
product: journey optimizer
title: Configuration steps
description: Learn how to create a relational schema within Adobe Experience Platform by uploading a DDL
exl-id: 88eb1438-0fe5-4a19-bfb6-2968a427e9e8
version: Campaign Orchestration
TQID: https://experienceleague.adobe.com/0ffs03Mz3RCUtHmd66tQxonSm-P7tB5WMmKjVXsAi0g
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
  - id: ebde5b41-29c9-4f5e-9ef6-1197e85409e3
    internal-label: Data management
subfeature_v2:
  - id: b5e335a9-0e5f-4dda-8845-c4ac5dca2be4
    internal-label: Orchestration activities
---
# Create relational schemas using a DDL file {#file-upload-schema}

>[!BEGINSHADEBOX]

**On this page:** Learn how to create relational schemas in Adobe Experience Platform by uploading a DDL file, defining relationships between tables, and linking schemas to existing entities for use in Orchestrated campaigns.

>[!ENDSHADEBOX]

Define the relational data model required for Orchestrated campaigns by creating schemas such as **Loyalty Memberships**, **Loyalty Transactions**, and **Loyalty Rewards**. Each schema must include a primary key, a versioning attribute, and appropriate relationships to reference entities such as **Recipients** or **Brands**. 

Schemas can be created manually through the interface or imported in bulk using a DDL file.

This section provides step-by-step guidance on how to create a relational schema within Adobe Experience Platform by uploading a DDL (Data Definition Language) file. Using a DDL file allows you to define the structure of your data model in advance, including tables, attributes, keys, and relationships. 

1. [Upload a DDL file](#ddl-upload) to create relational schemas and define their structure.

1. [Define relationships](#relationships) between tables in your data model.

1. [Link schemas](#link-schema) to connect your relational data with existing profile entities such as Recipients or Brands.

1. [Ingest data](ingest-data.md) into your dataset from supported sources.

➡️ [Learn more about relational schemas in Adobe Experience Platform documentation](https://experienceleague.adobe.com/en/docs/experience-platform/xdm/schema/relational)

## Upload a DDL file{#ddl-upload}

>[!NOTE]
>
> The **[!UICONTROL View relationships diagram]** from the **[!UICONTROL Relationship]** tab is read-only. To create or edit a relationship, open the schema from the **[!UICONTROL Browse]** tab instead.

By uploading a DDL file, you can define the structure of your data model in advance, including tables, attributes, keys, and relationships. 

Excel-based schema file uploads are supported. Download the [provided template](assets/template.zip) to easily prepare your schema definitions.

+++The following features are supported when creating relational schemas in Adobe Experience Platform

* **ENUM**  
  ENUM fields are supported in both DDL-based and manual schema creation. When loading a schema from a DDL file, enumerations defined in the file are automatically imported, allowing you to define attributes with a fixed set of allowed values.

    Here is an example: 

    ```
    CREATE TABLE orders (
    order_id     INT NOT NULL,
    product_id   INT NOT NULL,
    order_date   DATE NOT NULL,
    customer_id  INT NOT NULL,
    quantity     INT NOT NULL,
    order_status enum ('PENDING', 'SHIPPED', 'DELIVERED', 'CANCELLED'),
    PRIMARY KEY (order_id, product_id)
    );
    ```

* **Composite Key** and **Composite Relationships**  

  Composite primary keys spanning multiple fields are supported in relational schema definitions, enabling the use of multiple fields together to uniquely identify records.

  When loading a schema from a DDL or Excel file, composite relationships between tables are created automatically. In the entity relationship view, each composite link displays the full set of field pairings between the linked tables.

* **Schema Label for Data Governance**  
  Labeling is supported at the schema field level to enforce data governance policies such as access control and usage restrictions. For more details, refer to [Adobe Experience Platform documentation](https://experienceleague.adobe.com/docs/experience-platform/xdm/home.html).

+++

1. Log in to Adobe Experience Platform.

1. Navigate to the **Data Management** > **Schema** menu.

1. Click **Create Schema**.

1. Select **[!UICONTROL Relational]** as your **Schema type**.

    ![Select schema type menu with the Relational option on the Schemas page](assets/admin_schema_1.png)

1. Select **[!UICONTROL Upload DDL file]** to define an entity relationship diagram and create schemas.

    The table structure must contain:
    * At least one primary key.
    * A version identifier, such as a `lastmodified` field of type `datetime` or `number`.
    * For Change Data Capture (CDC) ingestion, a special column named `_change_request_type` of type `String`, which indicates the type of data change (e.g., insert, update, delete) and enables incremental processing.  
    * DDL file must not define more than 200 tables.
    * A table cannot reference itself: self-referential relationships are not allowed in the DDL file.


    >[!IMPORTANT]
    >
    > Any schema used for targeting must include at least one identity field of type `String` with an associated **identity namespace**.  
    >This ensures compatibility with Adobe Journey Optimizer's targeting and identity resolution capabilities.

1. Drag and drop your DDL file and click **[!UICONTROL Next]**.

    Note that the maximum supported size for a DDL file is 10MB. The file name must contain only letters, numbers, underscores (_), hyphens (-), or spaces, and include a single extension.

1. Type-in your **[!UICONTROL Schema name]**.

1. Set up each schema and its columns, ensuring that a primary key and a version descriptor are specified. 

    One attribute, such as `lastmodified`, must be designated as the version descriptor (type  `datetime`, `long`, or `int`) to ensure datasets are updated with the latest data. Users can change the version descriptor, which becomes mandatory once set. An attribute cannot be both a primary key (PK) and a version descriptor.

    ![Select entities and fields to import dialog with lastmodified as the version identifier](assets/admin_schema_2.png)

1. Mark an attribute as `identity` and map it to a defined identity namespace.

1. Rename, delete, or add a description to each table.

1. Click **[!UICONTROL Done]** once done.

You can now verify the table and field definitions within the canvas. [Learn more in the section below](#entities)

## Define relationships {#relationships}

You can specify relationships directly within the DDL file when creating your schema. If you prefer to define relationships outside of the file, you can do so in the interface by following the steps below.

1. Access the canvas view of your data model and choose the two tables you want to link

1. Click the ![Add](assets/do-not-localize/Smock_AddCircle_18_N.svg) button next to the Source Join, then drag and guide the arrow towards the Target Join to establish the connection.

    >[!NOTE]
    >
    >Composite keys spanning multiple fields are supported when defined in the DDL file. When loading from a DDL or Excel file, composite relationships between tables are created automatically. In the entity relationship view, composite links display the full set of field pairings between the linked tables.

    ![Link dragged from a source join to a target join between two tables](assets/admin_schema_5.png)

1. Fill in the given form to define the link and click **Apply** once configured.

    ![Form to define the link between two tables in the relational schema canvas](assets/admin_schema_3.png)

    **Cardinality**:

    * **1-N**: one occurrence of the source table can have several corresponding occurrences of the target table, but one occurrence of the target table can have at most one corresponding occurrence of the source table.

    * **N-1**: one occurrence of the target table can have several corresponding occurrences of the source table, but one occurrence of the source table can have at most one corresponding occurrence of the target table.

    * **1-1**: one occurrence of the source table can have at most one corresponding occurrence of the target table.

1. All links defined in your data model are represented as arrows in the canvas view. Click on an arrow between two tables to view details, make edits, or remove the link as needed.

    ![Relationship pane to view, edit or remove a link between two tables](assets/admin_schema_6.png)

1. Use the toolbar to customize and adjust your canvas.

    ![Toolbar of the relational schema canvas](assets/toolbar.png)

    * **Zoom in**: Magnify the canvas to see details of your data model more clearly.

    * **Zoom out**: Reduce the canvas size for a broader view of your data model.

    * **Fit view**: Adjust the zoom to fit all schemas within the visible area.

    * **Filter**: Choose which schema to display within the canvas.

    * **Force auto layout**: Automatically arrange schemas for better organization.

    * **Display map**: Toggle a minimap overlay to help navigate large or complex schema layouts more easily.

    * **Expand all/collapse all**: Quickly expand or collapse all schema nodes to show or hide their attributes.

    * **Download**: Download the ER diagram as a .png file.

1. Click **Save** once done. This action creates the schemas and associated data sets and enables the data set for use in Orchestrated campaigns.

1. Click **[!UICONTROL Open Jobs]** to monitor the progress of the creation job. This process may take couple minutes, depending on the number of tables defined in the DDL file. 

    You can also access your DDL import jobs by opening the **[!UICONTROL Upload DDL file]** window and select **[!UICONTROL View all DDL import jobs]**.

    ![View all DDL import jobs link in the Create a relational schema dialog](assets/admin_schema_4.png)

## Link schemas {#link-schema}

>[!IMPORTANT]
>
> Only relationships explicitly defined within the DDL file are recognized by the system. Any entity relationships that exist outside of the DDL file will be ignored and not processed.

Establish a relationship between the **loyalty transactions** schema and the **Recipients** schema to associate each transaction with the correct customer record.

1. Navigate to **[!UICONTROL Schemas]** and open your previously create **loyalty transactions**.

1. Click **[!UICONTROL Add Relationship]** from the Customer **[!UICONTROL Field properties]**.

    ![Add relationship action in Field properties of the loyalty transactions schema](assets/schema_1.png)

1. Select **[!UICONTROL Many-to-One]** as the relationship **[!UICONTROL Type]**.

1. Link to the existing **Recipients** schema.

    ![Add relationship dialog with Many-to-one type and the Recipients reference schema](assets/schema_2.png)

1. Enter a **[!UICONTROL Relationship name from current schema]** and **[!UICONTROL Relationship name from reference schema]**.

1. Click **[!UICONTROL Apply]** to save your changes.

Continue by creating a relationship between the **loyalty rewards** schema and the **Brands** schema to associate each reward entry with the appropriate brand.

![Add relationship dialog linking the loyalty rewards schema to the Brands schema](assets/schema_3.png)

If a schema or dataset returns an error code, see [Relational schema and dataset errors](relational-schema-errors.md).

{{$include /help/_includes/do-not-localize/orchestrated/ai-augmented-file-upload-schema.md}}
