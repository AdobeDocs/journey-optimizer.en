---
solution: Journey Optimizer
product: journey optimizer
title: Adobe Experience Platform data source
description: Learn how to configure Adobe Experience Platform data source
feature: Journeys, Data Sources
topic: Administration
role: Developer, Admin
level: Intermediate, Experienced
keywords: built-in, source, data, platform, integration
exl-id: 9083e355-15e3-4d1f-91ae-03095e08ad16
TQID: 'https://experienceleague.adobe.com/tvO8GjVADFHV1i6ff5krss2YyS-rtnQZ4BHcvvhG-t4'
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
# Adobe Experience Platform data source {#adobe-experience-platform-data-source}

>[!BEGINSHADEBOX]

**On this page:** Set up field groups on the built-in Adobe Experience Platform data source so you can retrieve and use Real-time Customer Profile data in your journeys.

>[!ENDSHADEBOX]

>[!CONTEXTUALHELP]
>id="ajo_journey_data_source_built_in"
>title="Adobe Experience Platform data source"
>abstract="Adobe Experience Platform data source defines the connection to Adobe Real-time Customer Profile. This data source is built-in and pre-configured, and cannot be deleted. It is designed to retrieve and use data from the Real-time Customer Profile Service (for example, check if the person who entered a journey is a female)."

Adobe Experience Platform data source defines the connection to Adobe Real-time Customer Profile. This data source is built-in and pre-configured, and cannot be deleted. This data source is designed to retrieve and use data from the Real-time Customer Profile Service (for example, check if the person who entered a journey is a female). For more information about Adobe Real-time Customer Profile, refer to [Adobe Experience Platform documentation](https://experienceleague.adobe.com/docs/experience-platform/profile/home.html){target="_blank"}.

To allow the connection to the Real-time Customer Profile Service, we must use a key to identify a person, and a [namespace](https://experienceleague.adobe.com/en/docs/experience-platform/identity/features/namespaces){target="_blank"} that contextualizes the key. As a result, you can only use this data source if your journeys start with an event containing a key and a namespace. [Learn more](../building-journeys/journey.md).

You can edit the pre-configured field group named "ProfileFieldGroup", add new ones and remove the ones that are not used in any live, draft, or finished journeys. [Learn more](../datasource/configure-data-sources.md#define-field-groups).

>[!CAUTION]
>
>Using experience events in journey expressions/conditions is not supported. If your use case requires the use of experience events, consider alternative methods. [Learn more](../building-journeys/exp-event-lookup.md)

Main steps to add field groups to the built-in data source are detailed below:

1. From the list of data sources, select the built-in **Adobe Experience Platform** data source.

    This opens the data source configuration pane on the right-hand side of the screen.

    ![Edit Data Source pane for the built-in Adobe Experience Platform data source](assets/journey23.png)

1. Select **[!UICONTROL Add a New Field Group]** to define a [new series of fields to retrieve](../datasource/configure-data-sources.md#define-field-groups).

    ![Add a New Field Group button in the Edit Data Source pane](assets/journey24.png)

1. Select a schema from the **[!UICONTROL Schema]** drop-down. Schema creation is performed in Adobe Experience Platform, not performed in Adobe Journey Optimizer.

    >[!NOTE]
    >
    >Only XDM Individual Profile-based schemas are supported in the [!DNL Journey Optimizer] Data Source configuration. For more information, see [XDM Individual Profile class](https://experienceleague.adobe.com/en/docs/experience-platform/xdm/classes/individual-profile){target="_blank"}.

1. Select the fields to use, and save your changes.

>[!TIP]
>
>Hover over the name of a field group to reveal two icons on the right. Use these to **Duplicate** or **Delete** the field group. Note that the **[!UICONTROL Delete]** icon is only available if the field group is not used in any **Live**, **Draft** or **Finished** journey. Refer to the **[!UICONTROL Used in]** field to check if this is the case.

{{$include /help/_includes/do-not-localize/datasource/ai-augmented-adobe-experience-platform-data-source.md}}
