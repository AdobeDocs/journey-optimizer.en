---
solution: Journey Optimizer
product: journey optimizer
title: Channel reports
description: Get started with Channel reports
feature: Reporting
topic: Content Management
role: User
level: Intermediate
exl-id: 247b966d-4f84-453b-8178-9c9ebcd494ef
TQID: 'https://experienceleague.adobe.com/kinrsOdqHviDBSmjv1waCA-XUQmHd4jFTCXAMRH3R1Y'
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
# Get started with Channel reports {#channel-report-gs}

>[!BEGINSHADEBOX]

**On this page:** Get started with the customizable Channel reports that unify traffic and engagement metrics across your campaigns and journeys, and learn how to manage your dashboard widgets and export reports to PDF or CSV.

>[!ENDSHADEBOX]

>[!AVAILABILITY]
>
>The current reporting experience will be retired as of January 2025. After this date, the new reporting experience will become the standard. We recommend familiarizing yourself with the new features and functionalities to ensure a smooth transition. [Get started with Journey Optimizer new Reporting interface.](report-gs-cja.md)

The Channel reports serve as a powerful tool that provides a comprehensive overview of traffic and engagement metrics into a unified report for each channel, encompassing all Actions from all Campaigns and Journeys. It is divided into different widgets, each of which provides a specific view of your campaign or journey performance.

The Channel reports are fully customizable, so you can resize or remove widgets to create a dashboard that meets your specific needs. You can also export the report data to a PDF or CSV file for further analysis.

Learn more about the different metrics and widgets available for the Channel reports on <!--[this page](channel-report.md)-->.

## Before starting {#manage-reports-prereq}

Before starting, check that you have access to the **[!UICONTROL Reports]** menu. 

If you cannot see the **[!UICONTROL Reports]** menu, your access rights must be extended to include the **[!UICONTROL View Channel Reports]** permission. You can extend your own permissions, if you have access to Adobe Experience Platform [Permissions](https://experienceleague.adobe.com/docs/experience-platform/access-control/home.html){target="_blank"} for your organization. If not, contact your Adobe Journey Optimizer Administrator.

+++Learn how to assign report permission
    
Note that this permission is included in the following built-in **[!UICONTROL Roles]**: Campaign Manager, Campaign Approver, Campaign Viewer and Campaign Administrator.

To assign the corresponding permission to your **[!UICONTROL Role]**:

1. From the [!DNL Permissions] product, navigate to the **[!UICONTROL Roles]** menu and select the role that you want to update with the new **[!UICONTROL View Channel Reports]** permission.

1. From your **[!UICONTROL Role]** dashboard, click **[!UICONTROL Edit]**.
        
    ![Edit button on a Role dashboard in the Permissions product](assets/channel_permission_1.png)

1. Drag and drop the **[!UICONTROL Reports]** resource to assign permission.

    From the **[!UICONTROL Report]** resource drop-down, select the **[!UICONTROL View Channel Reports]** permission.

    ![View Channel Reports permission in the Reports resource drop-down](assets/channel_permission_2.png)

1. Click **[!UICONTROL Save]**.

Users assigned to this **[!UICONTROL Role]** are now able to access the **[!UICONTROL Reports]** menu. 

+++

## Manage your report dashboard {#manage-reports}

To access and manage your channel reports, follow these steps:

1. Navigate to the **[!UICONTROL Reports]** menu within the **[!UICONTROL Journey Management]** section.

    ![Reports menu in the Journey Management section](assets/channel_report_1.png)

1. From your dashboard, choose a **Start** and **[!UICONTROL End time]** to target specific data.

1. From the **[!UICONTROL Action from]** drop-down, select if you want to target Campaigns, Journeys or both.

    ![Action from drop-down in the Reports dashboard](assets/channel_report_2.png)

1. Click **[!UICONTROL Modify]** to resize or remove widgets to create a dashboard that meets your specific needs.

    ![Reports dashboard with widgets being resized after clicking Modify](assets/channel_report_3.png)

1. Once you are satisfied with the display order and the size of your widgets, click **[!UICONTROL Save]**.

1. Depending on the widget, you can choose to switch from a table, bar chart, or donut. 

1. Click the percentage icon to display your data as rates.

    ![Percentage icon in the Email - Total sending statistics widget](assets/channel_report_4.png)

## Export your reports {#export-reports}

You can easily export your different reports to PDF or CSV formats, which enables you to share, manipulate, or print them. Detailed steps to export your channel reports are available in the following tabs:

>[!BEGINTABS]

>[!TAB Export your report as a PDF file]

To export your channel report as a PDF file, follow these steps:

1. From your report, click **[!UICONTROL Export]** and select **[!UICONTROL PDF file]**.

1. From the Print window, configure your document as needed. Note that options may vary depending on your browser.

1. Choose to print or save your report as PDF.

1. Locate the folder where you want to save your file, rename it if needed and click Save.

Your report is now available to view or share in a PDF file.

>[!TAB Export your report as a CSV file]

To export your channel report data as a CSV file, follow these steps:

1. From your report, click **[!UICONTROL Export]** and select **[!UICONTROL CSV file]** to generate a CSV file at overall report-level. 

1. You can also choose to export data from a specific widget. Click **[!UICONTROL Export widget data to CSV]** next to the selected widget.

1. Your file is automatically downloaded and can be located in your local files.

    If you generated the file at the report level, it contains detailed information for each widget, including its title and data.

    If you generated the file at the widget level, it specifically provides data for the selected widget.

>[!ENDTABS]

{{$include /help/_includes/do-not-localize/reports/ai-augmented-channel-report-gs.md}}
