---
solution: Journey Optimizer
product: journey optimizer
title: Send one message per recipient from one-to-many data
description: Learn how to build an Orchestrated campaign that sends one message per recipient using data from multiple linked records (1:n)
feature: Use Cases
version: Campaign Orchestration
exl-id: 0c5967f1-7e3d-42b7-892d-61991dc763c8
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: b423a773-0a58-4a77-b65d-3dd4ae6ef841
    internal-label: Campaign Orchestration
  - id: df64005d-8f9a-422e-ba4d-c6f6dc3454b4
    internal-label: Use cases
  - id: b3538224-471e-4c63-a444-9b19d89ae29c
    internal-label: Activities
subfeature_v2:
  - id: b5e335a9-0e5f-4dda-8845-c4ac5dca2be4
    internal-label: Orchestration activities
---
# Send one message per recipient from one-to-many data {#one-to-many-uc}

>[!BEGINSHADEBOX]

**On this page:** Follow this use case to build an Orchestrated campaign in which each recipient is linked to several related records, such as plans, purchases, or subscriptions, and receives a single message personalized with data from those records.

>[!ENDSHADEBOX]

In a standard Orchestrated campaign, each recipient maps to exactly **one record** (one profile, one email). In a 1:n use case, a recipient maps to **multiple records** in a related table:

* One customer has many purchases.
* One member is enrolled in many insurance plans.
* One subscriber holds many subscriptions.

In this use case, you want to send one email per person, using data from all their related records. Linking a recipient to several records naturally produces **several rows per recipient** in the campaign's working table. To send **one message per person**, and therefore avoid sending duplicate emails, the campaign must bring those rows back to one row per recipient before the delivery.

Schemas needed for this use case:

* **Recipients**: used as the targeting dimension
* A **linked schema** containing the related records (for example Plans, Purchases or Subscriptions), with a field that identifies the recipient, such as `recipientId`

➡️ [Learn how to configure relational schemas](gs-schemas.md)

The activity chain for this use case is as follows:

1. **[!UICONTROL Build audience]**: select the recipients.
1. **[!UICONTROL Enrichment]**: link the recipients to the related records and collect the data.
1. **[!UICONTROL Reconciliation]**: match the records on a defined join key.
1. **[!UICONTROL Deduplication]**: keep one row per recipient.
1. **[!UICONTROL Combine]**: merge several branches, if your campaign has more than one.
1. **[!UICONTROL Email]** (or any other channel): send the personalized message.

## Build the audience {#audience}

To build the audience for this one-to-many personalization use case, follow these steps:

1. Create an Orchestrated campaign and add a **[!UICONTROL Build audience]** activity.

1. Set a descriptive **[!UICONTROL Label]** and choose **[!UICONTROL Recipients]** (or your custom profile schema) as **[!UICONTROL Targeting dimension]**.

1. Click **[!UICONTROL Edit audience]** and define the conditions that identify your audience.

    ![Build audience activity configured on the Recipients targeting dimension](assets/one-to-many-build-audience.png){zoomable="yes"}

➡️ [Learn more on the Build audience activity](activities/build-audience.md)

## Link and collect the related records {#enrichment}

The **[!UICONTROL Enrichment]** activity defines the relationship between the recipients and the linked table, and collects the data to use in your message.

Create the link:

1. Add an **[!UICONTROL Enrichment]** activity after the **[!UICONTROL Build audience]** activity.

1. In the **[!UICONTROL Link definition]** section, click **[!UICONTROL Add link]**.

1. From the **[!UICONTROL Relation type]** drop-down, select **[!UICONTROL N cardinality collection link]**.

1. In the **[!UICONTROL Relation target]** section, select **[!UICONTROL Database schema]**, then select the table that holds the related records (for example, Plans, Purchases, Subscriptions) in the **[!UICONTROL Target schema]** field.

1. Define the join condition. In the **[!UICONTROL Reconciliation criteria]** section, select **[!UICONTROL Simple join]**, click **[!UICONTROL Add join]**, then select the **[!UICONTROL Source]** and **[!UICONTROL Destination]** attributes that match the recipient identifier of the working table with the corresponding attribute of the linked table (for example, `recipient.id` and `linkedTable.recipientId`).

    ![Enrichment activity link definition: N cardinality collection link to the Purchases schema](assets/one-to-many-enrichment-link.png){zoomable="yes"}

Collect the data:

1. Click **[!UICONTROL Add enrichment data]** and select the fields to retrieve from the linked table (for example, `planName`, `effectiveDate`, `amount`).

1. In the **[!UICONTROL Select how the data is collected]** drop-down, choose **[!UICONTROL Collect data]**.

1. In the **[!UICONTROL Lines to retrieve (Columns to create)]** field, enter the number of records to collect per recipient, for example `3` for the top 3 records.

1. Use the **[!UICONTROL Label]** and **[!UICONTROL Alias]** fields to identify the collected attributes in the following activities.

    ![Enrichment data settings for the Purchases collection with the Price attribute](assets/one-to-many-enrichment-data.png){zoomable="yes"}

1. Optionally, click **[!UICONTROL Create filters]** to limit the records collected (for example, only active plans, only purchases below $100).

    >[!TIP]
    >
    >Filter the collected records to retrieve only what your message needs. Collecting every record increases the data volume without improving the message.

1. Optionally, to aggregate the data instead of collecting lines (for example, the average purchase amount), select **[!UICONTROL Aggregated data]** in the **[!UICONTROL Select how the data is collected]** drop-down, then choose a function in the **[!UICONTROL Aggregate function]** drop-down.

After this step, your working table will have multiple rows per recipient: one per linked record. This is expected, the next activities resolve this.

➡️ [Learn more on the Enrichment activity](activities/enrichment.md)

## Reconcile the records {#reconciliation}

The **[!UICONTROL Reconciliation]** activity matches the enriched records back to a reference schema, using the join conditions you define.

1. Add a **[!UICONTROL Reconciliation]** activity after the **[!UICONTROL Enrichment]** activity.

1. Select the **[!UICONTROL New targeting dimension]** to reconcile with, for example **[!UICONTROL Recipients]**.

1. Select **[!UICONTROL Simple attributes]** for straightforward joins, then choose the **[!UICONTROL Source]** and **[!UICONTROL Destination]** fields (for example, the member identifier and the recipient identifier).

    ![Reconciliation activity configured with the Recipients targeting dimension and a simple attributes rule](assets/one-to-many-reconciliation.png){zoomable="yes"}

1. Optionally, click **[!UICONTROL Create filter]** to narrow the records to reconcile.

After you add or change a **[!UICONTROL Reconciliation]** activity, check the number of records in the outbound transition. It must be consistent with your expected audience. A much higher count may indicate a join condition that is too permissive and multiplies the rows.

+++Avoid common issues with the Reconciliation activity

* If you switch a **[!UICONTROL Reconciliation]** activity from **[!UICONTROL Simple attributes]** to **[!UICONTROL Advanced reconciliation condition]**, or if you duplicate a campaign that contains one, the join can generate an unexpected cartesian product. After a switch, recheck the number of records. After duplicating a campaign, open the **[!UICONTROL Reconciliation]** activity to refresh its schema, then recheck the number of records.
* Do not disable an activity that produces a schema (such as **[!UICONTROL Reconciliation]** or **[!UICONTROL Change dimension]**) when it has an outbound transition. Downstream activities would be validated against the wrong schema, and publication of a campaign in this state is blocked. Pause the activity instead.

+++

➡️ [Learn more on the Reconciliation activity](activities/reconciliation.md)

## Keep one row per recipient {#deduplication}

Add a **[!UICONTROL Deduplication]** activity so that each recipient is kept only once. Without it, the delivery sends one message for each row, so a recipient with three linked records receives three messages.

1. Add a **[!UICONTROL Deduplication]** activity after the **[!UICONTROL Enrichment]** and **[!UICONTROL Reconciliation]** activities.

1. In the **[!UICONTROL Fields to identify duplicates]** section, click **[!UICONTROL Add attribute]** and select an attribute that identifies a recipient uniquely, such as the recipient identifier or the email address.

    ![Deduplication activity with the Email attribute in the Fields to identify duplicates section](assets/one-to-many-deduplication.png){zoomable="yes"}

1. In the **[!UICONTROL Deduplication settings]** section, keep the default value of `1` for **[!UICONTROL Duplicates to keep]**.

1. Choose a **[!UICONTROL Deduplication Method]** to decide which record is kept for each recipient. For example, select **[!UICONTROL Using an expression]** to keep the record with the highest or lowest value of an expression, such as the latest effective date.

    If you need to deduplicate at two levels, for example by individual and then by household, you can chain two **[!UICONTROL Deduplication]** activities.

>[!NOTE]
>
>If you plan to use both a **[!UICONTROL Split]** (or **[!UICONTROL Fork]**) and a **[!UICONTROL Deduplication]** activity, add the **[!UICONTROL Deduplication]** activity before the **[!UICONTROL Split]** or **[!UICONTROL Fork]** activity on the canvas.

➡️ [Learn more on the Deduplication activity](activities/deduplication.md)

## Combine branches {#combine}

If your campaign has several branches, for example different segments or different enrichment paths, merge them with a **[!UICONTROL Combine]** activity before the delivery.

1. Add a **[!UICONTROL Combine]** activity and select **[!UICONTROL Union]**.

1. In the **[!UICONTROL Sets to join]** section, check all the branches to merge.

1. Select the **[!UICONTROL Reconciliation type]** to define how duplicates are handled when the same recipient can come out of more than one branch:

    * **[!UICONTROL Keys only]** (default): retains a single record when several branches share the same key.
    * **[!UICONTROL A selection of columns]**: lets you choose, with **[!UICONTROL Add attribute]**, the columns used to identify duplicates.

➡️ [Learn more on the Combine activity](activities/combine.md)

## Personalize and send the message {#delivery}

To personalize your campaign message with the associated records and send it, follow these steps:

1. Add an email activity (or any other channel activity) and click **[!UICONTROL Edit content]**.

1. In the message editor, access **[!UICONTROL Target attributes] > [!UICONTROL Enrichment]** and insert the collected fields in your content. The collected data is available as numbered lines, one per retrieved record, or as a collection array.

    ![Mobile message content with enrichment attributes inserted in the message](assets/one-to-many-personalization.png){zoomable="yes"}

    ➡️ [Learn how to work with enrichment collection data](add-personalization.md#enrichment-collections)

    Learn more on personalization for each channel:

    * Email: insert personalization fields in the Email Designer. [Learn more on email personalization](../email/content-from-scratch.md)
    * Mobile message: use the personalization editor to define your SMS, RCS, or MMS content. [Learn more on mobile message personalization](../mobile/design-mobile.md)
    * Push notification: personalize the title and body of your notification. [Learn more on push notification personalization](../push/design-push.md#push-title-body)
    * Direct mail: define the extraction file fields with the personalization editor. [Learn more on direct mail personalization](../direct-mail/create-direct-mail.md#extraction-file)

1. Add a **fallback value** for each field, so recipients who have no linked record do not receive empty content.

    ➡️ [Learn how to add fallback text in the personalization editor](../personalization/personalization-build-expressions.md#add)

    ➡️ [Learn about the default fallback value helper](../personalization/functions/helpers.md#default-value)

1. Click **[!UICONTROL Start]** to run the campaign flow test. When the workflow reaches the channel activity, preview your content with test profiles and send a proof to validate that the personalization renders as expected.

    ➡️ [Learn how to check and test your content](activities/channels.md#simulate-content-test-profiles)

## Validate your campaign {#validate}

Before sending to your full audience, check the number of records at each step. To do this, select a transition and click **[!UICONTROL Preview results]** in the properties pane. [Learn more](start-monitor-campaigns.md#flow)

| Check | Expected result |
|---|---|
| After **[!UICONTROL Enrichment]** | More records than your audience size, because each recipient has one row per collected record |
| After **[!UICONTROL Deduplication]** | The same number of records as your audience size: one row per recipient |
| Execution | No error in the [campaign logs](start-monitor-campaigns.md#logs-tasks) |
| Proof | Enriched values are displayed, none are empty |
| Delivery | The number of messages sent equals the number of records after deduplication |

➡️ [Learn more on Orchestrated campaign guardrails](guardrails.md)
