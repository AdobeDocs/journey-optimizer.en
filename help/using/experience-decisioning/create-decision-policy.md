---
title: Create decisions policies
description: Learn how to create decisions policies
feature: Decisioning
topic: Integrations
role: User
level: Experienced
version: Journey Orchestration
exl-id: e7a89354-28ea-431f-a15d-a8c18946d266
TQID: 'https://experienceleague.adobe.com/ooRR2Tz1Tphu4JUHgeYjfz-guj8S87NVaWKxM4jShEM'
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
  - id: e0eb8757-182f-49f3-94a4-1587d16f5094
    internal-label: Personalization
---
# Create decision policies {#create-decision}

>[!BEGINSHADEBOX]

**On this page:** Add and configure a decision policy in your campaign or journey content so you can return and rank the best decision items for each profile across the supported channels.

>[!ENDSHADEBOX]

>[!CONTEXTUALHELP]
>id="ajo_code_based_item_number"
>title="Define the number of items to be returned"
>abstract="Select the number of decision items you want to be returned back. For example, if you select 2, the best 2 eligible offers will be presented for the current configuration."

>[!CONTEXTUALHELP]
>id="ajo_code_based_fallback"
>title="Select a fallback"
>abstract="A fallback item displays to the user when none of the selection strategies defined for that decision policy are qualified."

>[!CONTEXTUALHELP]
>id="ajo_code_based_strategy"
>title="What is a strategy?"
>abstract="The sequence of selection strategy determines which strategy would be evaluated first. At least one strategy is required. Decision items in combined strategies will be evaluated together."
>additional-url="https://experienceleague.adobe.com/en/docs/journey-optimizer/using/decisioning/offer-decisioning/get-started-decision/starting-offer-decisioning" text="Create strategies"

To present the best dynamic offer and experience to your customers, add a decision policy to your content in a campaign or journey then configure the items to return and the selection strategy to use. To do so, follow the steps below:

1. [Add a decision policy](#add)
1. [Configure the decision policy](#configure) - Add a name and, for Email and Direct mail channels, specify the number of items to return.
1. [Set up a strategy sequence](#strategy) - Select the items to return with the decision policy.
1. [Select fallback offers](#fallback) (optional) - Select items to display if no items or selection strategies are qualified.
1. [Review and save](#review) the selection strategy
1. [Assign a placement](#placement) (Email channel only)

>[!AVAILABILITY]
>
>Decision policies are available to all customers for the **Code-based Experience**, **Email**, **Push notification**, **Mobile message**, **[Custom channels](../custom-channel/get-started-custom-channel.md)**, and **Direct Mail** channels.

## Add a decision policy {#add}

Access a configured channel action in your journey or campaign, and edit the content of your message. Browse the tabs below for more information on how to add the decision policy based on the selected channel.

>[!BEGINTABS]

>[!TAB Code-based Experience]

For code-based experiences, you can add a new decision policy using either the **code editor**, or the **Decisioning** menu available in the properties pane.

+++Add a decision policy from the code editor

1. Open the code editor using the **[!UICONTROL Edit code]** button.

1. Navigate to the **[!UICONTROL Decision policy]** menu then click the **[!UICONTROL Add decision policy]** button.

    ![Code editor of a code-based experience with the Decision policy menu highlighted and the cursor on the Add decision policy button.](assets/decision-policy-add-code-editor.png)

+++

+++Add a decison policy from the Decisioning menu

1. Click the ![Decisioning](assets/do-not-localize/decisioning-icon.png) icon from the properties pane to access the **[!UICONTROL Decisioning]** menu.

1. Click the **[!UICONTROL Add decision policy]** button.

    ![Decisioning pane of a code-based experience with the Add decision policy button under Decision policy.](assets/decision-policy-add-code.png)

+++

>[!TAB Email]

>[!IMPORTANT]
>
>A single email supports a maximum of 10 decision policies.

1. Toggle the **[!UICONTROL Enable decisioning]** option.

    ![Email content screen of a campaign with the Enable decisioning toggle highlighted.](assets/decision-policy-enable.png)

    >[!IMPORTANT]
    >
    >Enabling decisioning clears existing email content. If you have already designed your email, be sure to save your content as a template beforehand.

1. Add a new decision policy, using either the **personalization editor** or the **Decisioning** menu available in the Email designer.

    +++Add a decision policy from the Personalization editor

    1. Open the personalization editor using the ![Personalization editor](assets/do-not-localize/editor-icon.svg) icon available in the subject line field or in any field in the email body where you can add personalization.

    1. Navigate to the **[!UICONTROL Decision policies]** menu then click the **[!UICONTROL Add decision policy]** button.

        ![Edit personalization dialog in the Email Designer with the Decision policies menu highlighted and the cursor on the Add decision policy button.](assets/decision-policy-add-email-editor.png)

    +++

    +++Add a decison policy from the Decisioning menu

    1. Open the Email Designer and select any component in the email structure.

    1. Click the ![Decisioning](assets/do-not-localize/decisioning-icon.png) icon from the properties pane to access the **[!UICONTROL Decisioning]** menu.

    1. Click the **[!UICONTROL Add new policy]** button.

        ![Decisioning pane in the Email Designer with an image selected, showing the Add new policy and Reuse decision output options under the Add decision policy button.](assets/decision-policy-add-email-add.png)

    >[!NOTE]
    >
    >The **[!UICONTROL Reuse decision output]** option lets you reuse a decision policy that has already been created in this email. It is particularly helpful when you want to show the same offer in multiple locations (for example, header and footer).
    >
    >When the same offer can be selected by more than one decision policy in the email body, the engine deduplicates offers: each placement receives a different offer, so the same offer will not appear in both places. To display the same offer in multiple placements, use **[!UICONTROL Reuse decision output]** to reuse the output of an existing decision policy in this email.

    +++

You can also add decision policies when using the **[!UICONTROL Code your own]** mode in the Email Designer. To do so, navigate to **[!UICONTROL Decision policies]** to insert the decision policy code — the placement selection UI will appear, allowing you to choose a placement for the decision policy. [Learn how to code your own email content](../email/code-content.md).

![Email Designer in Code your own mode with the Decision policies menu open and the Add decision policy button next to the HTML code.](assets/decision-policy-add-code-your-own.png)

>[!AVAILABILITY]
>
>Inserting decision policies in **[!UICONTROL Code your own]** mode is in Limited Availability.

>[!NOTE]
>
>In **[!UICONTROL Code your own]** mode, you can only return one decision item per policy, because the **[!UICONTROL Repeat Grid]** component is not available.

>[!TAB Mobile message]

For Mobile message, you can add a new decision policy using either the **personalization editor**, or the **Decisioning** menu available in the properties pane.

+++Add a decision policy from the personalization editor

1. Open the personalization editor using the ![Personalization editor](assets/do-not-localize/editor-icon.svg) icon.
1. Navigate to the **[!UICONTROL Decision policies]** menu then click the **[!UICONTROL Add decision policy]** button.

    ![Personalization editor of a message with the Decision policies menu highlighted and the Add decision policy button below it.](assets/decision-policy-add-sms-editor.png)

+++

+++Add a decison policy from the Decisioning menu

1. Click the ![Decisioning](assets/do-not-localize/decisioning-icon.png) icon from the properties pane to access the **[!UICONTROL Decisioning]** menu.

1. Click the **[!UICONTROL Add decision policy]** button.

    ![Decisioning pane next to a phone preview of a text message, showing the Add decision policy button.](assets/decision-policy-add-sms.png)

+++

>[!TAB Push notification]

For Push notifications, you can add a new decision policy using either the **personalization editor**, or the **Decisioning** menu available in the properties pane.

+++Add a decision policy from the personalization editor

1. Open the personalization editor using the ![Personalization editor](assets/do-not-localize/editor-icon.svg) icon.
1. Navigate to the **[!UICONTROL Decision policies]** menu then click the **[!UICONTROL Add decision policy]** button.

    ![Personalization editor of a push notification body with the Decision policies menu highlighted and the cursor on the Add decision policy button.](assets/decision-policy-add-push.png)

+++
    
+++Add a decison policy from the Decisioning menu

1. Click the ![Decisioning](assets/do-not-localize/decisioning-icon.png) icon from the properties pane to access the **[!UICONTROL Decisioning]** menu.

1. Click the **[!UICONTROL Add decision policy]** button.

    ![Decisioning pane of a push notification with the cursor on the Add decision policy button.](assets/decision-policy-add-push-menu.png)

>[!IMPORTANT]
>
>Experience Decisioning with push notifications requires a specific version of the Mobile SDK. Before implementing this feature, check the [release notes](https://developer.adobe.com/client-sdks/home/release-notes){target="_blank"} to identify the required version and ensure you have upgraded accordingly. You can also view all available SDK versions for your platform in [this section](https://developer.adobe.com/client-sdks/home/current-sdk-versions){target="_blank"}.
 
+++

>[!TAB Custom channel]

For custom channels, add a decision policy using the **personalization editor** available in the payload editor. [Learn how to author custom channel content](../custom-channel/create-custom-experience.md#author-content).

1. Click **[!UICONTROL Edit code]** to open the payload editor, then open the personalization editor using the ![Personalization editor](assets/do-not-localize/editor-icon.svg) icon on the field you want to personalize.

1. Navigate to the **[!UICONTROL Decision policies]** menu then click the **[!UICONTROL Add decision policy]** button.

>[!TAB Direct Mail]

For direct mail, add a decision policy from the **extraction file** configuration. [Learn how to create a direct mail message](../direct-mail/create-direct-mail.md).

1. In the **[!UICONTROL Data Fields]** section, select a column or click **[!UICONTROL Add]** to create one.

1. In the formatting pane, open the personalization editor using the ![Personalization editor](assets/do-not-localize/editor-icon.svg) icon.

    ![Direct mail content with the Data Fields table and, in the formatting pane, the Open personalization dialog button under Data.](assets/decision-policy-dm-add.png)

1. Navigate to the **[!UICONTROL Decision policies]** menu then click the **[!UICONTROL Add decision policy]** button.

    ![Personalization editor for a direct mail data field with the Decision policies menu highlighted and the cursor on the Add decision policy button.](assets/decision-policy-dm-create.png)

1. In the decision policy configuration screen, use the **[!UICONTROL Number of items]** field to define how many decision items to return for each profile (for example, 2 to export the top 2 eligible offers). Continue with [strategy setup](#strategy) and [personalization](use-decision-policy.md) in your extraction file columns.

>[!ENDTABS]

## Configure the decision policy {#configure}

After you have added a new decision policy into your content, the decision policy configuration screen opens. Follow these steps to configure the decision policy:

1. Provide a name for the decision policy and select a catalog (currently limited to the default **[!UICONTROL Offers]** catalog).

    ![Details step of the Create decision policy screen with a policy name, the Offers catalog and the Number of items field set to 2.](assets/decision-code-based-details.png)

1. The **[!UICONTROL Number of items]** field allows you to define the number of decision items to return with the decision policy. For example, if you select 2, the best 2 eligible offers will be presented for the current configuration.

    >[!NOTE]
    >
    >The **[!UICONTROL Number of items]** field is available for **Email**, **Code-based experience**, and **Direct mail** channels. For **Mobile message** and **Push** channels, only 1 decision item can be returned per action.

    To return multiple items for the Email channel, you need to add the decision policy within a **[!UICONTROL Repeat Grid]** component. Expand the section below for more details:

    +++Return multiple decision items in emails

    1. Drag a **[!UICONTROL Repeat Grid]** component in your email and configure it as desired using the **[!UICONTROL Settings]** pane. 

        ![Email Designer with a Repeat Grid of two columns and two rows added to the email and its Layout settings highlighted.](assets/decision-policy-repeat.png)

    1. Click the **[!UICONTROL Decisioning]** icon in the canvas toolbar or open the **[!UICONTROL Decisioning]** pane and select **[!UICONTROL Add decision policy]**.

    1. Specify the number of items to return in the **[!UICONTROL Number of items]** field then configure the decision policy as documented below. The maximum number of items you can select is limited by the number of tiles defined in the **[!UICONTROL Repeat grid]** component.

    ![Details step of the Create decision policy dialog with the Number of items field highlighted and set to 4.](assets/decision-policy-repeat-number.png)

    +++

1. Click **[!UICONTROL Next]**.

## Set up a strategy sequence {#strategy}

The **[!UICONTROL Strategy sequence]** section allows you to select the decision items and set up selection strategies to present with the decision policy.

1. Click **[!UICONTROL Add]** and choose the type of object to include in the policy:

    ![Strategies step of the Create decision policy screen with the Add menu open, offering Selection strategy and Decision item.](assets/decision-code-based-strategy-sequence.png)

    * **[!UICONTROL Selection strategy]** - Decision strategies leverage collections associated with eligibility constraints and ranking methods to determine the items to be shown. You can select one or multiple existing selection strategies, or create a new one using the **[!UICONTROL Create selection strategy]** button. [Learn how to create selection strategies](selection-strategies.md)

    * **[!UICONTROL Decision item]** - Select single decision items without having to run through a selection strategy. You can only select one decision item at a time. Any eligibility constraints set for the item will apply.

    >[!NOTE]
    >
    >A decision policy supports up to 10 selection strategies and decision items combined. [Learn more about Decisioning guardrails & limitations](decisioning-guardrails.md#decision-policy)

1. When adding several decision items and/or strategies, they will be evaluated in a specific order. The first object that was added to the sequence will be evaluated first, and so on. To change the default sequence, drag and drop the objects and/or the groups to reorder them as wanted. Expand the section below for more details.

    +++Manage evaluation order in a decision policy

    Once you have added decision items and selection strategies to your policy, you can arrange their order to determine their evaluation order and combine together selection strategies to evaluate them together.

    The **sequential order** in which items and strategies will be evaluated is indicated with numbers at the left of each object or group of objects. To move the position of a selection strategy (or a group of strategies) within the sequence, drag and drop it to another position.

    ![Strategy sequence with group 1 holding two selection strategies and group 2 holding a third one. Arrows show that strategies and groups can be reordered by drag and drop.](assets/decision-code-based-strategy-groups.png)

    >[!NOTE]
    >
    >Only selection strategies can be dragged and dropped within a sequence. To change the position of a decision item, you need to remove it and add it back using the **[!UICONTROL Add]** button after adding the other items you want to evaluate before.

    You can also **combine** multiple selection strategies into groups so they are evaluated together and not separately. To do this, click the **`+`** button under a selection strategy to combine it with another one. You can also drag and drop a selection strategy on another one to group the two strategies into a group.

    >[!NOTE]
    >
    >Decision items cannot be grouped together with other items or selection strategies.

    Multiple strategies and their grouping determine the priority of the strategies and ranking of eligible offers. The first strategy has the highest priority and the strategies combined within the same group have the same priority.

    For example, you have two collections, one in strategy A and one in strategy B. The request is for two decision items to be sent back. Let us say there are two eligible offers from strategy A and three eligible offers from strategy B.

    * If the two strategies are **not combined** or in sequential order (1 and 2), the top two eligible offers from the first strategy will be returned in the first row. If there are not two eligible offers for the first strategy, the decision engine will move on to the next strategy in sequence to find as many offers as are still needed, and ultimately will return a fallback if needed.

        ![Two selection strategies listed one after the other, numbered 1 and 2 and highlighted, so they are evaluated in sequence.](assets/decision-code-based-consecutive-strategies.png)

    * If the two collections are **evaluated at the same time**, as there are two eligible offers from strategy A and three eligible offers from strategy B, the five offers will all be stack ranked together based on the value determined by the respective ranking methods. Two offers are requested, therefore the top two eligible offers from these five offers will be returned.

        ![Two selection strategies combined in a single group numbered 1, with 2 items in total, so they are evaluated together.](assets/decision-code-based-combined-strategies.png)

    **Example with multiple strategies**

    Now let us consider an example where you have multiple strategies divided into different groups. You defined three strategies. Strategy 1 and Strategy 2 are combined together in Group 1 and Strategy 3 is independent (Group 2). The eligible offers for each strategy and their priority (used in the ranking function evaluation) are as follows:

    * Group 1:
        * Strategy 1 - (Offer 1, Offer 2, Offer 3) - Priority 1
        * Strategy 2 - (Offer 3, Offer 4, Offer 5) - Priority 1

    * Group 2:
        * Strategy 3 - (Offer 5, Offer 6) - Priority 0

    The highest priority strategy offers are evaluated first and added to the ranked offers list.

    * **Iteration 1:**

        Strategy 1 and Strategy 2 offers are evaluated together (Offer 1, Offer 2, Offer 3, Offer 4, Offer 5). Let's say the result is:

        Offer 1 - 10
        Offer 2 - 20
        Offer 3 - 30 from Strategy 1, 45 from Strategy 2. The highest of both will be considered, so 45 is taken into account.
        Offer 4 - 40
        Offer 5 - 50

        The ranked offers are now as follows: Offer 5, Offer 3, Offer 4, Offer 2, Offer 1.

    * **Iteration 2:**

        Strategy 3 offers are evaluated (Offer 5, Offer 6). Let's say the result is:

        * Offer 5 - Will not be evaluated since it already exists in the result above.
        * Offer 6 - 60

        The ranked offers are now as follows: Offer 5, Offer 3, Offer 4, Offer 2, Offer 1, Offer 6.

    +++

1. When your selection strategy is ready, click **[!UICONTROL Next]**.

## Add fallback offers {#fallback}

Once you have selected decision items and/or selection strategies, you can add fallback offers to display if none of the above items or selection strategies are qualified.

You can select any item from the list, which displays all the decision items created on the current sandbox. If no selection strategy is qualified, the fallback is displayed to the user no matter the dates and eligibility constraint applied to the selected item<!--nor frequency capping when available - TO CLARIFY-->.

![Select fallback screen listing decision items with their status and last modified date, with a search field and a filter.](assets/decision-code-based-strategy-fallback.png)

>[!NOTE]
> Fallbacks are optional. Up to the number of requested items can be selected. If none are eligible and no fallback is set, nothing will be displayed.

## Review & save the decision policy {#review}

After configuring a selection strategy and adding fallback offers, click **[!UICONTROL Next]** to review and save your decision policy then click **[!UICONTROL Create]** to confirm the policy creation.

>[!IMPORTANT]
>
>Once a decision policy is created, any changes made to it can take up to 15 minutes to propagate across all data regions, and up to 30 minutes for Canada. This includes changes such as adding a new decision item to a collection, changing a rule in an item, changing item content, or updating a formula.

You can edit or delete a decision policy at any time using the ellipsis button in the personalization editor, or in the **[!UICONTROL Decisioning]** menu within the component properties pane.

>[!BEGINTABS]

>[!TAB Edit or delete a policy from the personalization editor]

![Personalization editor with the ellipsis menu of a decision policy open, offering Edit decision policy and Delete decision policy.](assets/decision-policy-edit.png)

>[!TAB Edit or delete a policy from the Decisioning menu]

![Decisioning pane in the Email Designer showing a decision policy with the Edit decision policy and delete buttons highlighted.](assets/decision-policy-edit-properties.png)

>[!ENDTABS]

## Assign a placement (Email) {#placement}

For emails, you need to define a placement for the component associated to the decision policy. To do so, click the **[!UICONTROL Decisioning]** button in the component properties pane and select **[!UICONTROL Assign placement]**. [Learn how to work with placements](../experience-decisioning/placements.md)

![Decisioning pane in the Email Designer with the Placement section and its Assign placement button highlighted.](assets/decision-policy-rail.png)

## Next steps {#next-steps}

Now that you understand how to create a decision policy, you are ready to use it in [!DNL Journey Optimizer] channels to deliver offers.
 
➡️ [Learn how to use decision policies in messages](../experience-decisioning/use-decision-policy.md)

{{$include /help/_includes/do-not-localize/experience-decisioning/ai-augmented-create-decision-policy.md}}
