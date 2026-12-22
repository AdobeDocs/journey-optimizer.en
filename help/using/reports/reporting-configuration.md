---
solution: Journey Optimizer
product: journey optimizer
title: Configure Journey Optimizer reporting for experimentation
description: Learn how to set up reporting data source
feature: Experimentation, Reporting
topic: Administration
role: Admin
level: Intermediate
keywords: configuration, experimentation, reporting, optimizer
exl-id: 327a0c45-0805-4f64-9bab-02d67276eff8
TQID: 'https://experienceleague.adobe.com/GiszI8Z-dWb13HjGdIVPEKwdSw8DwesEadPBbbqhUkM'
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: b49ca41f-eb7a-4f4b-abeb-a97c06fd0c04
    internal-label: Track and monitor
  - id: 31bc9329-ef7e-5c6b-a292-c7386a476887
    internal-label: Experimentation
  - id: a9f73820-6899-47c2-a597-3fec28ab756a
    internal-label: Reporting
subfeature_v2:
  - id: d145add9-d5b9-481b-aa8a-e15e6bb7f813
    internal-label: Performance monitoring
  - id: a7289281-9ae4-47b1-b8cf-4028b98af776
    internal-label: Deliverability
  - id: b5afe8bf-bda6-41b5-ba06-922638872d63
    internal-label: Metrics catalog
role_v2:
  - id: c66ffd68-0f65-42bb-aa23-b4020f12e0bd
    internal-label: Admin
level_v2:
  - id: b5a62a22-46f7-4f0d-b151-3fc640bef588
    internal-label: Intermediate
topic_v2:
  - id: aa2f3246-cb95-4b30-8899-fdf7d73550cc
    internal-label: Reporting
  - id: bcc5edb5-84c3-4940-9f84-ed88b6c16274
    internal-label: Experimentation
  - id: d3cdead0-685a-4489-9250-4bb709942f66
    internal-label: Data collection
  - id: eddd9b14-83bd-4ff4-9072-54a4a484abb7
    internal-label: Administration
---
# Reporting & experimentation prerequisites {#reporting-configuration}

>[!BEGINSHADEBOX]

**On this page:** Learn how to configure a reporting data source by adding datasets so Journey Optimizer can retrieve the additional metrics used in your experimentation and campaign reports.

>[!ENDSHADEBOX]

>[!CONTEXTUALHELP]
>id="ajo_admin_reporting_config"
>title="Set up datasets for reporting"
>abstract="The reporting configuration allows you to retrieve additional metrics that will be used in your campaign reports. It must be performed by a technical user."

>[!CONTEXTUALHELP]
>id="ajo_admin_reporting_dataset"
>title="Select a dataset"
>abstract="You can only select an event-type dataset, which must contain at least one of the supported field groups: Application Details, Commerce Details, Web Details."

>[!NOTE]
>
>The reporting configuration must be performed by a technical user. 

The reporting data source configuration allows you to define a connection to a system in order to retrieve additional information that will be used in your reports.

For this configuration, you need to add one or more datasets containing the additional elements that you want to use for your reports. To do this, follow the steps [below](#add-datasets).

Note that for web, code-based and In-app channels, you need to make sure the [dataset](../data/get-started-datasets.md) configured for data collection is also added to this reporting configuration. Otherwise, web and In-app data will not display in the content experiment reports.

## Prerequisites

Before being able to add a dataset to the reporting configuration, you must create that dataset. Learn how in the [Adobe Experience Platform documentation](https://experienceleague.adobe.com/docs/experience-platform/catalog/datasets/user-guide.html#create){target="_blank"}.

* You can only add event-type datasets.

* These datasets must include the `Experience Event - Proposition Interactions` [field group](https://experienceleague.adobe.com/docs/experience-platform/xdm/tutorials/create-schema-ui.html#field-group){target="_blank"}.

* These datasets may also contain one of the following [field groups](https://experienceleague.adobe.com/docs/experience-platform/xdm/tutorials/create-schema-ui.html#field-group){target="_blank"}: `Application Details`, `Commerce Details`, `Web Details`.

    >[!NOTE]
    >
    >Other field groups may also be included, but only the above field groups are currently supported in Journey Optimizer reporting.

    For example, if you want to know the impact of an email campaign on commerce data such as purchases or orders, you need to create an experience event dataset with the `Commerce Details` field group.

    Likewise, if you want to report on mobile interactions, you need to create an experience event dataset with the `Application Details` field group.

    <!--The metrics corresponding to each field group are listed [here](#objective-list).-->

* You can add these field groups to one or several schemas that will be used in one or several datasets.

>[!NOTE]
>
>Learn more about XDM schemas and field groups in the [XDM System overview documentation](https://experienceleague.adobe.com/docs/experience-platform/xdm/home.html){target="_blank"}.

<!--
## Objectives corresponding to each field group {#objective-list}

The table below shows which metrics will be added to the **[!UICONTROL Objectives]** tab of your campaign reports for each field group.

| Field group | Objectives |
|--- |--- |
| Commerce Details | Price Total<br>Payment Amount<br>(Unique) Checkouts<br>(Unique) Product List Adds<br>(Unique) Product List Opens<br>(Unique) Product List Removal<br>(Unique) Product List Views<br>(Unique) Product Views<br>(Unique) Purchases<br>(Unique) Save For Laters<br>Product Price Total<br>Product Quantity |
| Application Details | (Unique) App Launches<br>First App Launches<br>(Unique) App Installs<br>(Unique) App Upgrades |
| Web Details | (Unique) Page Views |
-->

## Add datasets {#add-datasets}

>[!NOTE]
>
>Any newly created datasets will be only available in Customer Journey Analytics reports.

To add datasets to your reporting configuration, follow these steps:

1. From the **[!UICONTROL Administration]** menu, select **[!UICONTROL Configurations]**. In the **[!UICONTROL Reporting]** section, click **[!UICONTROL Manage]**.

    ![Configurations page with the Manage button in the Reporting section](assets/reporting-config-menu.png)

    The list of datasets that were already added is displayed.

1. From the **[!UICONTROL Dataset]** tab, click **[!UICONTROL Add dataset]**.

    ![Add dataset button in the Dataset tab of Reporting Setup](assets/reporting-config-add.png)

    >[!NOTE]
    >
    >If you select the **[!UICONTROL System dataset]** tab, only datasets created by the system are displayed. You will not be able to add other datasets.

1. From the **[!UICONTROL Dataset]** drop-down list, select the dataset that you want to use for your reports.

    >[!CAUTION]
    >
    >You can only select an event-type dataset, which must contain at least one of the supported [field groups](https://experienceleague.adobe.com/docs/experience-platform/xdm/tutorials/create-schema-ui.html#field-group){target="_blank"}: **Application Details**, **Commerce Details**, **Web Details**. If you select a dataset not matching those criteria, you will not be able to save your changes.

    ![Dataset drop-down list on the Add dataset page](assets/reporting-config-datasets.png)

    Learn more about datasets in the [Adobe Experience Platform documentation](https://experienceleague.adobe.com/docs/experience-platform/catalog/datasets/overview.html){target="_blank"}.

1. From the **[!UICONTROL Profile ID]** drop-down list, select the dataset field attribute that will be used to identify each profile in your reports.

    ![Profile ID drop-down list on the Add dataset page](assets/reporting-config-profile-id.png)

    >[!NOTE]
    >
    >Only IDs available for reporting are displayed.

1. The **[!UICONTROL Use Primary ID namespace]** option is enabled by default. If the selected **[!UICONTROL Profile ID]** is **[!UICONTROL Identity Map]**, you can disable this option and choose another namespace from the drop-down list that displays.

    ![Add dataset page with the Use Primary ID namespace option disabled](assets/reporting-config-namespace.png)

    Learn more about namespaces in the [Adobe Experience Platform documentation](https://experienceleague.adobe.com/docs/experience-platform/identity/namespaces.html){target="_blank"}.

1. Save your changes to add the selected dataset to the reporting configuration list.

    >[!CAUTION]
    >
    >If you selected a dataset which is not event-type, you will not be able to proceed.


If a reporting configuration returns an error code, see [Custom channel, inbound action, and reporting dataset errors](../configuration/channel-reporting-errors.md).

<!--
When building your campaign reports, you can now see the metrics corresponding to the field groups used in the datasets you added. Go to the **[!UICONTROL Objectives]** tab and select the metrics of your choice to better fine-tune your reports. [Learn more](content-experiment.md#objectives-global)

![](assets/reporting-config-objectives.png)

>[!NOTE]
>
>If you add several datasets, all data from all datasets will be available for reporting.


## How-to video {#video}

Understand how to configure Experience Platform reporting data sources.

>[!VIDEO]()
-->

{{$include /help/_includes/do-not-localize/reports/ai-augmented-reporting-configuration.md}}
