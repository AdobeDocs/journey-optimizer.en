---
solution: Journey Optimizer
product: journey optimizer
title: Review & activate the API triggered campaign
description: Learn how to review & activate API triggered campaign.
feature: Campaigns, API
topic: Content Management
role: Developer
level: Experienced
keywords: campaigns, API-triggered, REST, optimizer, messages
exl-id: 561f1215-d13d-4ffc-b6f1-396ae67774c8
TQID: 'https://experienceleague.adobe.com/nP10Q8F2mo1JIcRiFOPRXqlrhRCDKKdtmgFJhRDOTAU'
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: d556b755-390a-43f0-be32-a08cf6236126
    internal-label: Configuration
  - id: a653cc2e-bc85-4353-a306-399e5b247978
    internal-label: Journey Optimizer campaigns
  - id: 629f438c-ea49-5ade-aa39-c2a256ff3036
    internal-label: API
subfeature_v2:
  - id: f7479fa1-474b-479d-8c98-f6cee5865a38
    internal-label: API triggered campaigns
  - id: ee67bd4a-25ee-4cdd-9eab-0d7549fde0c6
    internal-label: Campaign management
role_v2:
  - id: ff6a42d2-313e-452e-93a6-792e4fad9ff8
    internal-label: Developer
level_v2:
  - id: d378ca77-2da1-4f39-ad92-1917fe974a38
    internal-label: Experienced
topic_v2:
  - id: aa2f3246-cb95-4b30-8899-fdf7d73550cc
    internal-label: Reporting
---
# Review & activate the API triggered campaign {#api-review}

>[!BEGINSHADEBOX]

**On this page:** Review your API triggered campaign's configuration and content to catch errors before activating it, so you can confidently make the campaign live and ready to trigger through APIs.

>[!ENDSHADEBOX]

Once your API triggered campaign has been configured, you need to review its parameter and content before activating it. To do this, follow these steps:

>[!IMPORTANT]
>
> If your campaign is subject to an approval policy, you will need to request approval in order to be able to send your campaign. [Learn more](../test-approve/gs-approval.md)

1. In the campaign configuration screen, click **[!UICONTROL Review to activate]** to display a summary of the campaign.

    ![Review to activate button in the campaign configuration screen](assets/campaign-review.png)

1. A summary of the campaign configuration displays, allowing you to check if any parameter is incorrect or missing and to modify your campaign if necessary.

    In case of errors, you cannot activate the campaign. Resolve the errors before proceeding.

    ![Alerts list on the Review to activate screen of a campaign](assets/create-campaign-alerts.png)

1. When a campaign uses [decision policies](../experience-decisioning/create-decision.md) in its content, you can review each policy's structure and copy technical details directly from the campaign summary. [Learn how](../experience-decisioning/use-decision-policy.md#decision-policy-summary)
    
1. Check that your campaign is correctly configured, then click **[!UICONTROL Activate]**.

1. The campaign is activated. Its status is **[!UICONTROL Live]**, or **[!UICONTROL Scheduled]** if you entered a start date.

    The **[!UICONTROL Completed]** status is automatically assigned to the campaign 3 days after it has been activated or at the campaign's end date if it has a recurring execution. [Learn more about campaigns statuses](manage-campaigns.md#statuses).

    If no end date has been specified, the campaign keeps the **[!UICONTROL Live]** status. To change it, you need to stop the campaign manually. [Learn how to stop a campaign](manage-campaigns.md) 

1. Once a campaign has been activated, you can check at any time its information by opening it. The summary allows you to get statistics about number of targeted profiles and delivered and failed actions.

    You can also get additional statistics in dedicated reports by clicking the **[!UICONTROL Reports]** button. [Learn more](../reports/campaign-global-report-cja.md)

    ![Campaign statistics section on the summary of a live campaign](assets/create-campaign-summary.png)

## Next steps {#next}

Once the API triggered campaign is ready, you can trigger its execution using APIs. [Learn more](trigger-campaigns.md)

{{$include /help/_includes/do-not-localize/campaigns/ai-augmented-review-activate-api-triggered-campaign.md}}
