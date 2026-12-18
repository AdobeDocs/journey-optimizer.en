---
solution: Journey Optimizer
product: journey optimizer
title: Configure a data source
description: Learn how to configure a data source
feature: Journeys, Data Sources
topic: Administration
role: Developer, Admin
level: Intermediate, Experienced
keywords: data, source, configuration, field
exl-id: 9b0dcffb-f543-4066-850c-67ec33f74a31
TQID: 'https://experienceleague.adobe.com/08xTqpZZAtzgbnCOlRs-o6txtyn4c5gfs08fsojI-yM'
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: bb359667-ec7d-4d4b-8663-5850fc219d32
    internal-label: Administration
  - id: d556b755-390a-43f0-be32-a08cf6236126
    internal-label: Configuration
  - id: d998adac-2f81-400b-a669-d07bb196e4eb
    internal-label: Journeys
  - id: aeebb91a-f216-4d5f-8da1-3a7e6f696ed0
    internal-label: Data management activity
subfeature_v2:
  - id: dd51b532-b93f-4bcf-8dbf-0d007f593aca
    internal-label: Data source configuration
  - id: e30b0a1a-b594-47b8-af94-1e3a2be6df11
    internal-label: Get started
  - id: f43195fa-e773-486f-8a0f-4693554689fd
    internal-label: Data sources
role_v2:
  - id: c66ffd68-0f65-42bb-aa23-b4020f12e0bd
    internal-label: Admin
  - id: ff6a42d2-313e-452e-93a6-792e4fad9ff8
    internal-label: Developer
level_v2:
  - id: b5a62a22-46f7-4f0d-b151-3fc640bef588
    internal-label: Intermediate
  - id: d378ca77-2da1-4f39-ad92-1917fe974a38
    internal-label: Experienced
topic_v2:
  - id: eddd9b14-83bd-4ff4-9072-54a4a484abb7
    internal-label: Administration
---
# Configure a data source {#configure-data-source}

>[!BEGINSHADEBOX]

**On this page:** Configure a data source and define field groups so you can retrieve only the specific data your journeys need.

>[!ENDSHADEBOX]

>[!NOTE]
>
>The data source configuration is always performed by a **technical user**.

To configure a data source, follow the steps below:

1. In the ADMINISTRATION menu section, select **[!UICONTROL Configurations]**. In the **[!UICONTROL Data Sources]** section, click **[!UICONTROL Manage]**. The list of data sources is displayed. See [this page](../start/user-interface.md) for more information on the interface. 

    ![Data Sources list with the Create Data Source button](assets/journey18.png)

1. Then you can either add field groups to the built-in data source (see [this page](../datasource/adobe-experience-platform-data-source.md)) or create a new external data source (see [this page](../datasource/external-data-sources.md)) and associated field groups (see [this section](#define-field-groups)).

    ![Edit Data Source pane for the built-in Adobe Experience Platform data source](assets/journey23.png)

1. Click **[!UICONTROL Save]**.

    The data source is now configured and ready to be used in your journeys.

## Define field groups {#define-field-groups}

Field groups are sets of fields that you can retrieve from a data source and use in a journey.

For each data source, you can define several field groups.

For example, you can create a field group with the telephone number, the email, the first name and the address of the profile. You will then be able to use this data in your journey to create conditions. For example, you can decide to send a push notification only if the customer has installed the mobile application. If it is empty, you can send an email.

Even though a default name is automatically added, we recommend that you give a name to your field group. Indeed, the field group name will be visible to other users in [!DNL Journey Optimizer]. Giving a relevant name to field groups is a best practice.

When a data source field is used in a journey, the system will retrieve all the fields defined for that field group. Therefore, selecting only the fields that you need for your journeys is a best practice. This will reduce the request latency in your journeys thus increasing performance. Note that you can easily add more fields in field groups later.

The number of journeys that use a field group is displayed in the **[!UICONTROL Used in]** field. You can click the **[!UICONTROL View journeys]** button to display the list of journeys using this field group.

>[!NOTE]
>
>Note that if a field group has no field, it is not displayed in the expression editor.

 ![View journeys button next to the Used in field of a field group](assets/journey3bis.png)

## Field group lifecycle {#field-group-lifecycle}

You can add or remove fields from a field group that is not used in any draft or live journey.

If the field group is used in one or more draft or live journeys, you can incrementally add new fields from the selected schema, but cannot deselect/remove/modify fields that have already been selected. Updates to a field group are not permitted if existing fields of schema already in use by draft or live journeys are modified — for example, changing the data type of a field. This will avoid breaking journeys.

To delete a field from a field group used in one or more journeys, follow these steps. Let us use an example of a field group named "Field Group A".

1. In the list of field groups, place the cursor on "Field Group A" and click on the **[!UICONTROL Duplicate]** icon located on the right. Name the duplicated field group "Field Group B", for example.
1. In "Field Group B", remove the fields you no longer want.
1. In "Field Group A", check where this field group is used. This information is displayed in the **[!UICONTROL Used in]** field.
1. Open all the journeys which use "Field Group A".
1. Create new versions of each of these journeys. Edit all activities using "Field Group A" and select "Field Group B".
1. Stop old versions of journeys that use "Field Group A". You should then have no journey using "Field Group A".
1. Remove "Field Group A" as it is not used anymore.

{{$include /help/_includes/do-not-localize/datasource/ai-augmented-configure-data-sources.md}}
