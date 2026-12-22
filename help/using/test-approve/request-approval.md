---
title: Request approval
description: Learn how to request approval before publishing your journeys & campaigns.
role: User
level: Beginner
feature: Approval
exl-id: 75dafecd-805d-4aa2-86c6-99e6da4d378b
TQID: https://experienceleague.adobe.com/UQ-5ddCbDJsF6muK1Am74fpx4ptRvHvB5VKwiIxd9d4
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: baecb07f-ce89-4ebb-9cd9-0f7c053f944f
    internal-label: Journey management
role_v2:
  - id: b69b2659-1057-424e-8fc5-ed9e016dc554
    internal-label: User
level_v2:
  - id: e8ccd51f-da0d-4e3b-939b-e30d5ebb1ea5
    internal-label: Beginner
subfeature_v2:
  - id: bf7a266e-e483-42c6-b5bc-09ca6e49900c
    internal-label: Approval workflows
---
# Request approval {#request-approval}

>[!BEGINSHADEBOX]

**On this page:** Move your journey or campaign toward go-live with confidence by sending it to the right reviewers, and stay in control while it is in review — cancel, edit, and resubmit as needed so only approved, on-brand content ever reaches your customers.

>[!ENDSHADEBOX]

Access to the approval workflow is determined by your specific use case:

* **No active Approval policy exists**

    * **Campaigns**: If no approval policy is active for the Campaign object in a sandbox, campaigns will show the **[!UICONTROL Activate]** button, allowing you to activate them without needing approval.

    * **Journeys**: If no approval policy is active for the Journey object, journeys will display the **[!UICONTROL Publish]** button, allowing you to publish directly.

* **Active Approval policies exist**

    * **Campaigns**: If one or more active approval policies exist for the Campaign object in a sandbox, all campaigns in said sandbox will display the **[!UICONTROL Request Approval]** button. 
    If no approval policy applies to the selected object when the **[!UICONTROL Request Approval]** button is clicked, the auto-approval workflow will be triggered.

    * **Journeys**: If one or more active approval policies exist for the Journey object in a sandbox, all journeys will display the **[!UICONTROL Request Approval]** button. 
    If no approval policy applies to the selected object when the **[!UICONTROL Request Approval]** button is clicked, the auto-approval workflow will be triggered.

## Send approval request

For journeys, first click **[!UICONTROL Validate]** in the journey header. Resolve any errors in the Alerts panel and validate again before requesting approval. [Learn about journey validation](../building-journeys/publish-journey.md#validate).

After creating your campaign or journey, click the **[!UICONTROL Request Approval]** button. This will check if there is an active approval policy in your sandbox that applies to the campaign or journey.

* If an applicable approval policy is found, your campaign or journey will be sent for review.

* If no approval policy is applicable to the campaign or journey after clicking the **[!UICONTROL Request Approval]** button, the campaign or journey will be automatically approved and either activated or published.

The **[!UICONTROL Request approval]** pane opens. Provide a message for the approver(s) if necessary and click **[!UICONTROL Send]** to submit your request.

![Approval request dialog](assets/approval-request.png)

While the campaign or journey is in **[!UICONTROL In review]** state, you have the option to cancel the approval request. By clicking the **[!UICONTROL Cancel request]** button, the campaign or journey will return to the draft stage, and a notification will be sent to the reviewers informing them that the request has been canceled. You can then make the necessary edits and resubmit the campaign or journey for approval.

![Cancel approval request button](assets/approval-cancel.png)

## Manage approval requests 

Once the approval request has been sent to the approvers, they can review it and either activate the journey/campaign to make it live or request changes if necessary. [Learn how to review & approve a request](review-approve-request.md)

If the approvers request changes, you are notified through an email and a Journey Optimizer alert, which is accessible when clicking the bell icon on the top right of the screen, in the **[!UICONTROL Requests]** tab.

![Changes requested notification](assets/changes-requested.png)

To go through the change request, open it from the email or the alert to access the journey or campaign and make the requested changes. When your journey/campaign is ready to be reviewed again, send a new approval request using the **[!UICONTROL Request approval]** button.

For journeys, run **[!UICONTROL Validate]** again after making changes and resolve any errors before resubmitting the approval request.

{{$include /help/_includes/do-not-localize/test-approve/ai-augmented-request-approval.md}}
