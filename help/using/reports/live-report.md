---
solution: Journey Optimizer
product: journey optimizer
title: Live report
description: Learn how to use data from the live report
feature: Reporting
topic: Content Management
role: User
level: Intermediate
exl-id: 8dd48bb2-a805-4c46-a16c-c68173a9ac08
TQID: 'https://experienceleague.adobe.com/RmJeQGDGLOM5LbdRS4HQbWE7sttyT4jGsuyXF-BdB-Q'
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: b49ca41f-eb7a-4f4b-abeb-a97c06fd0c04
    internal-label: Track and monitor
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
  - id: b69b2659-1057-424e-8fc5-ed9e016dc554
    internal-label: User
level_v2:
  - id: b5a62a22-46f7-4f0d-b151-3fc640bef588
    internal-label: Intermediate
topic_v2:
  - id: aa2f3246-cb95-4b30-8899-fdf7d73550cc
    internal-label: Reporting
---
# Get started with live report {#live-report}

>[!BEGINSHADEBOX]

**On this page:** Get started with the Adobe Journey Optimizer live report to visualize journey and campaign performance in real time, customize dashboard widgets, and export your reports.

>[!ENDSHADEBOX]

Use the **[!UICONTROL Live report]** to measure and visualize in real time the impact and performances of your journeys and your messages in a built-in dashboard. Data are available in the **[!UICONTROL Live report]** as soon as your delivery is sent or your journey is executed from the **[!UICONTROL Last 24hrs]** tab. 

* If you want to target a journey in the context of a journey, from the **[!UICONTROL Journeys]** menu, access your journey's **[!UICONTROL More actions]** menu and click the **[!UICONTROL View last 24hrs report]** button. 

    ![View last 24hrs report option in the More actions menu of a journey](assets/report_journey.png)

* If you want to target a campaign, from the **[!UICONTROL Campaigns]** menu, access your campaign and click the **[!UICONTROL Reports]** button then **[!UICONTROL View last 24hrs report]**.

    ![Reports menu with View last 24hrs report option on a campaign](assets/report_campaign.png)

For a detailed list of every metric available in Adobe Journey Optimizer, refer to [this page](#list-of-components-live).

>[!NOTE]
>
>Short-term discrepancies between the live report and the all-time report are expected. The live report uses near-real-time data feeds, while the all-time report relies on aggregated data. Should discrepancies occur, allow a minimum of two hours before reconciling the two reports, as data typically propagates to the aggregated view within that timeframe.

## Customize dashboard {#modify-dashboard}

Each reporting dashboard can be modified by resizing or removing widgets. Changing the widgets only impacts the current user's dashboard. Other users will see their own dashboards or the ones set by default. 

1. From the **[!UICONTROL Actions]** drop-down, choose if you want to report on one particular action of your journeys.

1. Choose if you want to exclude test events from your reports with the toggle bar. For more information on test events, refer to [this page](../building-journeys/testing-the-journey.md).

    Note that the **[!UICONTROL Exclude test events]** option is only available for Journey reports.

    ![Exclude test events toggle at the top of the journey report](assets/report_modify_6.png)

1. To resize or remove widgets, click **[!UICONTROL Modify]**.

    ![Modify button at the top right of the journey report](assets/report_modify_7.png)

1. Adjust the widget size by dragging its bottom-right corner.

    ![Email - Performance by date widget being resized from its bottom-right corner](assets/report_modify_8.png)

1. Click **[!UICONTROL Remove]** to remove any widget you do not need.

    ![Remove option in the More actions menu of the Email - Statistics widget](assets/report_modify_9.png)

1. Once you are satisfied with the display order and the size of your widgets, click **[!UICONTROL Save]**.

1. To customize the way your data is displayed, you can switch from different visualization options, such as graphs, tables, and donut charts.

   ![Visualization options in the Actions executed and errors widget](assets/report_modify_11.png)

Your dashboard is now saved. Your different changes will be reapplied for a later use of your live reports. If needed, use the **[!UICONTROL Reset]** option to restore the default widgets and widgets' order.

## Export your reports {#export-reports}

You can easily export your different reports to PDF or CSV formats, which enables you to share or print them.

>[!BEGINTABS]

>[!TAB Export your report as a PDF file]

To export your live report as a PDF file, follow these steps:

1. From your report, click **[!UICONTROL Export]** and select **[!UICONTROL PDF file]**.

   ![Export menu with PDF file option in a campaign report](assets/export_6.png)

1. From the Print window, configure your document as needed. Note that options may vary depending on your browser.

1. Choose to print or save your report as PDF.

1. Locate the folder where you want to save your file, rename it if needed and click Save.

Your report is now available to view or share in a PDF file.

>[!TAB Export your report as a CSV file]

To export your live report data as a CSV file, follow these steps:

1. From your report, click **[!UICONTROL Export]** and select **[!UICONTROL CSV file]** to generate a CSV file at overall report-level. 

   ![Export menu with CSV file option in a campaign report](assets/export_4.png)

1. You can also choose to export data from a specific widget. Click **[!UICONTROL Download CSV file]** next to the selected widget.

   ![Download CSV file button in the Campaign's statistics widget](assets/export_5.png)

1. Your file is automatically downloaded and can be located in your local files.

    If you generated the file at the report level, it contains detailed information for each widget, including its title and data.

    If you generated the file at the widget level, it specifically provides data for the selected widget.

>[!ENDTABS]

{{$include /help/_includes/do-not-localize/reports/ai-augmented-live-report.md}}
