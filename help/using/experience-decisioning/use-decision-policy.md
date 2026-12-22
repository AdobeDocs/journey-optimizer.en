---
title: Use decision policies in messages
description: Learn how to use decision policies in your messages.
feature: Decisioning
topic: Integrations
role: User
level: Experienced
mini-toc-levels: 1
version: Journey Orchestration
exl-id: 35fc3cf2-1b91-4f30-ad71-f9d7d2a0291c
TQID: 'https://experienceleague.adobe.com/zKV67LEfRVmEk9Fac-D45qdHLqbuVCS3rUt6Rt0HB7w'
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: a4cb03e1-327e-499d-9de8-e0c0db8a63a2
    internal-label: Decision capabilities
  - id: a984631b-2bae-4860-9b15-69c41a799dcb
    internal-label: APIs and SDKs
subfeature_v2:
  - id: a7a194a0-75e2-4913-8a83-14714fbf68e6
    internal-label: Decisioning API
  - id: eb547372-2a95-4d13-b0fd-f720c9895880
    internal-label: Edge Decisioning
role_v2:
  - id: b69b2659-1057-424e-8fc5-ed9e016dc554
    internal-label: User
level_v2:
  - id: d378ca77-2da1-4f39-ad92-1917fe974a38
    internal-label: Experienced
topic_v2:
  - id: aa2f3246-cb95-4b30-8899-fdf7d73550cc
    internal-label: Reporting
  - id: b5ce8718-c3af-4fdb-a1a9-fca32f83a87c
    internal-label: Implementation
  - id: e0eb8757-182f-49f3-94a4-1587d16f5094
    internal-label: Personalization
  - id: e1e0219c-f879-479f-8427-888ed2a6e9c2
    internal-label: Insights
---
# Use decision policies in messages {#create-decision}

>[!BEGINSHADEBOX]

**On this page:** Insert decision policy code into your code-based experience, web, email, mobile message, push notification, custom channel, and direct mail content, so you can personalize messages with attributes from the returned decision items.

>[!ENDSHADEBOX]

Once you've added a decision policy to your content, you can use attributes from returned decision items for personalization. To do so, first insert the decision policy code into your content.

>[!CAUTION]
>
>Decision policies are available to all customers for the **Code-based Experience**, **Web**, **Email**, **Mobile message**, **Push notification**, **[Custom channels](../custom-channel/get-started-custom-channel.md)**, and **Direct mail** channels.

## Insert the decision policy code {#insert}

>[!BEGINTABS]

>[!TAB Code-based Experience]

To use a decision policy in your code-based experience, follow these steps:

1. Open the **Personalization Editor** and navigate to **[!UICONTROL Decision policy]**.

2. Select **[!UICONTROL Insert policy]** to add the decision policy code.  

   ![Insert policy button in the Decision policy panel of the code-based experience editor](assets/decision-code-based-add-decision.png)

>[!NOTE]
>
>For code-based experiences, if your decision policy contains decision items including fragments, you can leverage these fragments in the decision policy code. [Learn how to leverage fragments](fragments-decision-policies.md)

>[!TAB Email]

To use a decision policy in your email content, follow these steps:

1. Open the **Personalization Editor** and navigate to **[!UICONTROL Decision policies]**.

2. Select **[!UICONTROL Insert syntax]** to add the code for your decision policy.

   ![Insert syntax button in the Edit Personalization dialog of the Email Designer](assets/decision-policy-add.png)

   >[!NOTE]
   >
   >If the insertion option doesn't appear, a decision policy might already be configured for the parent component.

3. If no placement has been assigned yet to the component, select one from the list and click **[!UICONTROL Assign]**.

   ![Select a placement to build syntax dialog](assets/decision-policy-placement.png)

   >[!NOTE]
   >
   >If you use multiple decision policies in the same email (for example, one for the header and one for the footer), the same offer is deduplicated across placements: it is not rendered twice. The second decision policy will not return any content and will display a blank space, unless you have configured a fallback offer, in which case the fallback will be displayed instead.

You can also insert the decision policy code when using the **[!UICONTROL Code your own]** mode in the Email Designer. Navigate to **[!UICONTROL Decision policies]** and select **[!UICONTROL Insert syntax]** — the placement selection UI will appear so you can assign a placement directly. [Learn how to code your own email content](../email/code-content.md).

>[!AVAILABILITY]
>
>Inserting decision policies in **[!UICONTROL Code your own]** mode is in Limited Availability.

>[!NOTE]
>
>In **[!UICONTROL Code your own]** mode, only one decision item can be returned per policy, because the **[!UICONTROL Repeat Grid]** component is not available.

>[!TAB Mobile message]

To use a decision policy in your mobile message, follow these steps:

1. Open the **Personalization Editor** and navigate to **[!UICONTROL Decision policies]**.

2. Select **[!UICONTROL Insert syntax]** to add the code for your decision policy.

   ![Insert syntax button in the Message personalization editor](assets/decision-policy-add-sms-insert-syntax.png)

>[!TAB Push]

To use a decision policy in your push notification, follow these steps:

1. Open the **Personalization Editor** and navigate to **[!UICONTROL Decision policies]**.

2. Select **[!UICONTROL Insert syntax]** to add the code for your decision policy.

   ![Insert syntax button in the Body personalization editor](assets/decision-policy-add-push-insert-syntax.png)

>[!IMPORTANT]
>
>Experience Decisioning with push notifications requires a specific version of the Mobile SDK. Before implementing this feature, check the [release notes](https://developer.adobe.com/client-sdks/home/release-notes){target="_blank"} to identify the required version and ensure you have upgraded accordingly. You can also view all available SDK versions for your platform in [this section](https://developer.adobe.com/client-sdks/home/current-sdk-versions){target="_blank"}.

>[!TAB Web]

To use a decision policy in your web experience, follow these steps:

1. Open your web campaign or journey and navigate to the **web visual editor**.

2. Select the component you want to personalize, then click the personalization icon from the contextual menu.

3. In the **Personalization Editor**, navigate to **[!UICONTROL Decision policies]**.

4. Select **[!UICONTROL Insert syntax]** to add the code for your decision policy.

>[!IMPORTANT]
>
>The total payload size of a web channel response must not exceed **64 KB**. Requests exceeding this limit will result in an error. Ensure your decision items and attributes remain within this threshold.

>[!TAB Custom channel]

To use a decision policy in your custom channel payload, follow these steps:

1. Open the payload editor by clicking **[!UICONTROL Edit code]**, then open the **Personalization Editor** on the field you want to personalize.

2. Navigate to **[!UICONTROL Decision policies]**.

3. Select **[!UICONTROL Insert syntax]** to add the code for your decision policy.

>[!TAB Direct Mail]

To use a decision policy in your direct mail extraction file, follow these steps:

1. From the extraction file configuration, open the **Personalization Editor** (for example, in the **[!UICONTROL Data]** field of a column).

2. Navigate to **[!UICONTROL Decision policies]** and select **[!UICONTROL Insert policy]** to add the code for your decision policy.

   ![Insert policy button in the Data personalization editor](assets/decision-policy-add-dm-syntax.png)

3. Use the returned decision item attributes as column data so that the selected offer information is included in the extraction file for each profile. 

>[!ENDTABS]

The decision policy code is added. You can now use attributes from the returned decision items to personalize your content.

>[!NOTE]
>
>For code-based experience, web, email and direct mail channels, repeat this sequence once per decision item you want returned. For example, if you chose to return 2 items when [creating the decision](create-decision-policy.md), repeat the sequence twice. For Mobile and Push channels, only one decision item can be returned.

## Personalize with decision item attributes {#attributes}

After you've added the code for a decision policy in your content, all attributes from the returned decision items become available for personalization. [Learn how to work with personalization](../personalization/personalize.md).

Attributes are stored in the "Offers" [catalog schema](catalogs.md). They display in the following folders from the personalization editor:

* **Custom attributes**: `_\<imsOrg\>` folder 
* **Standard attributes**: `_experience` folder

Decision item attributes and contextual attributes are not supported by default in [!DNL Journey Optimizer] fragments. However, you can use global variables instead, such as described below.

![Attribute folders in the Decision policy panel of the Edit code screen](assets/decision-code-based-decision-attributes.png)

To add an attribute, click the **`+`** icon next to the attribute. You can add as many attributes as needed. You can also include other personalization attributes, such as profile data.

* For **Email**, **Web**, **Code-based**, and **Direct Mail** channels, wrap the attributes within the `#each` loop using square brackets `[ ]`, and add a comma before the closing `/each` tag.

   +++See example

   ![Edit code screen with decision item attributes in an each loop and square brackets](assets/decision-code-based-wrap-code.png)

   +++

* For **Mobile** and **Push** channels, make sure you insert attributes after the syntax code for the decision policy. This syntax should always be kept at line 1.

   +++See example

   ![Message editor for an SMS offer with the decision policy syntax and a text line](assets/decision-added-sms.png)

   +++

   >[!NOTE]
   >If you insert an image asset attribute in Mobile or Push content (for example, in the title or body), the attribute value displays as a URL. The image itself is not rendered in those fields.

* To enable decision item tracking, add the `trackingToken` attribute: `trackingToken: {{item._experience.decisioning.decisionitem.trackingToken}}`

## Preview & test your content

After building your content, preview and test it before activating your journey or campaign. Decision items render based on selected profiles in the simulation interface. [Learn how to preview and test content](../content-management/preview-test.md).

## Next steps {#final-steps}

Once your content is ready, review and publish your campaign or journey:

* [Publish a journey](../building-journeys/publish-journey.md)
* [Review and activate a campaign](../campaigns/review-activate-campaign.md)

For code-based experiences, as soon as your developer makes an API or SDK call to fetch content for the surface defined in your channel configuration, the changes will be applied to your web page or app.

## View decision policy details from the campaign summary {#decision-policy-summary}

When an action or API-triggered [campaign](../campaigns/get-started-with-campaigns.md) uses decision policies in its content, the campaign summary page displays a **[!UICONTROL Decision policies]** section listing all policies used in the campaign.

You can also access each decision policy's technical details and copy them to the clipboard, which can be useful to troubleshoot issues with Adobe Support or your engineering team.

+++ To access decision policy details and technical information, follow the steps below.

To inspect the decision policies associated with a campaign, follow these steps:

1. Open the campaign summary by clicking **[!UICONTROL Review to activate]** during [configuration](../campaigns/review-activate-campaign.md#action-campaign-review), or by opening a campaign from the **[!UICONTROL Campaigns]** list.

1. In the **[!UICONTROL Decision policies]** section, all the policies used in the campaign are listed.

    ![Decision policies section of the campaign summary page](assets/campaign-summary-decision-policies.png)

1. Select a decision policy or click **[!UICONTROL View all]**. You can review the details for each policy, including:

    * The strategies used in the decision policy
    * The number of items to return
    * The collection, ranking method and eligibility rules used for each selection strategy
    * The fallback offer used if no decision item is eligible

    ![Decision policy details page with selection strategies and fallback items](assets/campaign-decision-policy-details.png)

1. Click a collection to display all the decision items that it contains.
    
1. Click a decision item to access its details and edit it if needed - it opens in a new browser tab. Alternatively, click **[!UICONTROL View item]** to display decision items that are not in a collection.

    ![Side panel listing the approved decision items of a collection](assets/campaign-decision-policy-collection.png)

1. You can also view information about the ranking methods and eligibility rules used for each selection strategy.

    ![Side panel showing the PQL expression of an eligibility rule](assets/campaign-decision-policy-eligibility.png){width="80%"}

1. Back in the campaign summary, you can also select a decision policy from the **[!UICONTROL Actions]** section and click the **Information** icon to access the decision policy's technical details.

    ![Decision policy details pop-up with the JSON representation of the policy](assets/campaign-decision-policy-information.png)

1. Click the **Copy to clipboard** icon to copy a JSON representation of the decision policy to the clipboard.

    The copied JSON includes your organization name and ID, sandbox name, decision policy ID, and the full decision policy structure. You can share this information with Adobe Support or your engineering team to troubleshoot decision policy issues faster.

+++

## Use reporting dashboards

To see how your decisions are performing, you can view out-of-the-box decisioning metrics in the campaign or journey report, or build custom Customer Journey Analytics dashboards to measure performance and gain insights into how your decision policies and offers are delivered and engaged with. [Learn more about Decisioning reporting](cja-reporting.md).

![Decision Item Performance table in Customer Journey Analytics](../reports/assets/cja-decisioning-item-performance.png)

## How-to video {#video}

Learn how to use Decisioning to personalize your web page within the web visual editor.

>[!VIDEO](https://video.tv.adobe.com/v/3496300/?learn=on&enablevpops)

{{$include /help/_includes/do-not-localize/experience-decisioning/ai-augmented-use-decision-policy.md}}
