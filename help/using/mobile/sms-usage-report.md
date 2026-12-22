---
solution: Journey Optimizer
product: journey optimizer
title: View SMS usage metrics
description: Learn how to generate SMS usage reports to reconcile messaging volume with vendor billing in Journey Optimizer.
feature: SMS, Channel Configuration
role: Admin
level: Intermediate
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: d0a62d3c-b79e-47e4-929e-40ef3cffa037
    internal-label: Communication channels
  - id: 6eb7d9ad-3477-58b3-957a-080ef7738a30
    internal-label: SMS
  - id: d556b755-390a-43f0-be32-a08cf6236126
    internal-label: Configuration
subfeature_v2:
  - id: b3b09fe1-10f1-4793-9f6b-1ca0269eebe7
    internal-label: SMS and MMS channel
  - id: 3c5473a1-8c61-58ed-83fe-e928ccbe0743
    internal-label: Channel Configuration
role_v2:
  - id: c66ffd68-0f65-42bb-aa23-b4020f12e0bd
    internal-label: Admin
level_v2:
  - id: b5a62a22-46f7-4f0d-b151-3fc640bef588
    internal-label: Intermediate
---
# Generate SMS usage report {#sms-usage-report}

>[!CONTEXTUALHELP]
>id="ajo_admin_sms_usage_metrics"
>title="SMS usage metrics"
>abstract="Generate SMS usage reports to reconcile messaging volume with vendor billing. Reports list mobile-terminated (MT) and mobile-originated (MO) counts for each short code or phone number, aggregated by day."

>[!BEGINSHADEBOX]

**On this page:** Generate SMS usage reports in Adobe Journey Optimizer to reconcile mobile-terminated (MT) and mobile-originated (MO) volume with vendor billing, using a Sinch MMS API credential and downloadable CSV output.

>[!ENDSHADEBOX]

SMS usage metrics are available when you purchase SMS through Adobe Journey Optimizer. Reports summarize send and receive traffic by short code or phone number, aggregated by day, for the last **90 days**.

To view usage metrics, an administrator must:

1. [Create a Sinch MMS API credential](#sinch-mms) used only to retrieve usage data from Sinch.

1. [Configure and retrieve an SMS usage report](#configure-sms-usage-report).

These steps require the **[!UICONTROL Manage SMS settings]** permission. [Learn more about permissions](../administration/high-low-permissions.md#administration-permissions).

## Create a Sinch MMS API credential {#sinch-mms}

Usage reports require an API credential with **[!UICONTROL SMS vendor]** set to **Sinch MMS**. This credential lets Journey Optimizer retrieve usage data from Sinch. It is separate from the Sinch credentials used to send SMS or MMS messages, although the field values come from the same Sinch project.

1. In the left rail, go to **[!UICONTROL Administration]** > **[!UICONTROL Channels]** > **[!UICONTROL SMS Settings]**, then select **[!UICONTROL API Credentials]**. Click **[!UICONTROL Create new API credentials]**.

    ![Create API credential button on the API Credentials page](assets/sms-report-api-1.png)

1. Configure the credential as follows:

    * **[!UICONTROL SMS vendor]**: Sinch MMS.

    * **[!UICONTROL Name]**: enter a name for your API credential.

    * **[!UICONTROL Project ID]**: enter the ID of your Sinch project.
    
    * **[!UICONTROL App ID]**: enter the ID of the application associated with your Sinch project.
    
    * **[!UICONTROL API Token]**: enter the API token used to authenticate requests to Sinch.

    ![Create API credentials form with Sinch MMS selected as SMS Vendor](assets/sms-report-api-2.png)

1. Click **[!UICONTROL Submit]** when you finish configuring the credential.

1. To delete a credential, click the bin icon next to it in the **[!UICONTROL API Credentials]** menu.

1. To modify a credential, locate it in the **[!UICONTROL API Credentials]** menu and click **[!UICONTROL Edit]**.

The credential is now available for configuring SMS usage reports.


## Configure and view SMS usage reports {#configure-sms-usage-report}

>[!CONTEXTUALHELP]
>id="ajo_admin_sms_usage_report_name"
>title="Report name"
>abstract="Enter a label that helps you recognize this report in the list later, for example, May 2026 billing review."

>[!CONTEXTUALHELP]
>id="ajo_admin_sms_usage_credential"
>title="SMS credentials"
>abstract="Select the Sinch API credential whose send and receive traffic should appear in this report. To add or update credentials, go to **Administration** > **Channels** > **API credentials**, then choose **SMS Vendor** > **Sinch MMS**."

>[!CONTEXTUALHELP]
>id="ajo_admin_sms_usage_start_date"
>title="Start date"
>abstract="First day of the date range to include in the report. Usage data is available only for the last 90 days."

The SMS usage reports present mobile-originated (MO) and mobile-terminated (MT) volume by short code to support reconciliation between vendor billing and messaging activity in Journey Optimizer. 

1. In the left rail, browse to **[!UICONTROL Administration]** > **[!UICONTROL Channels]** > **[!UICONTROL SMS Settings]**. 

1. Access the **[!UICONTROL View SMS usage metrics]** menu, then click **[!UICONTROL Configure new report]**.

    ![Configure new report button on the SMS usage metrics page](assets/usage_report_1.png)
  
1. Configure the report:

    * **[!UICONTROL Report name]**: enter a label that helps you recognize your report.
    * **[!UICONTROL SMS credentials]**: select the **Sinch MMS** API credential you previously created for your SMS usage reporting.
    * **[!UICONTROL Start date]** and **[!UICONTROL End date]**: set the date range for the report. Usage data is available only for the last 90 days.

      ![Configure a usage report dialog with the Configure report button](assets/usage_report_2.png)

1. Click **[!UICONTROL Configure report]** to submit the request. 

1. On the **[!UICONTROL Submitted reports]** list, find the report you configured and click **[!UICONTROL Retrieve report]**. 

    The status changes to **Pending** while the report is generated.

1. Once your report status is updated to **[!UICONTROL Ready]**, click **[!UICONTROL View]** to open the report. The report includes:

    * **Usage summary**: total mobile-originated (MO) and mobile-terminated (MT) messages for the selected dates, broken down by short code.

    * **Daily SMS volume**: SMS volume by day, broken down by short code.

      ![SMS usage report with usage summary table and daily SMS volume chart](assets/usage_report_3.png)

1. To export the report, click **[!UICONTROL Download CSV]**. Journey Optimizer downloads a CSV file for the report you are viewing.

{{$include /help/_includes/do-not-localize/mobile/ai-augmented-sms-usage-report.md}}
