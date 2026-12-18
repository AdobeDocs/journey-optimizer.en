---
solution: Journey Optimizer
product: journey optimizer
title: Create dynamic content
description: Learn how to add dynamic content into your messages.
feature: Personalization
topic: Personalization
role: Developer
level: Intermediate
keywords: expression, editor, dynamic, content
exl-id: 639ad7df-0d0f-4c9b-95d1-f3101267aae2
TQID: 'https://experienceleague.adobe.com/j9jmVxc9Pn53hghR-2sUGXjcczfQibs5XTGuD7gwiI4'
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: fda7be7c-b81e-42c0-95a9-616e5b893c03
    internal-label: Build expressions
  - id: e27fbada-1278-56f5-ac8f-e77b392cb15b
    internal-label: Personalization
subfeature_v2:
  - id: a757b957-83f3-4a4d-9775-a93854f84f77
    internal-label: Conditional instruction
  - id: e51e8901-97d9-4f7d-a835-503025a90e32
    internal-label: Advanced expression editor
role_v2:
  - id: ff6a42d2-313e-452e-93a6-792e4fad9ff8
    internal-label: Developer
level_v2:
  - id: b5a62a22-46f7-4f0d-b151-3fc640bef588
    internal-label: Intermediate
topic_v2:
  - id: e0eb8757-182f-49f3-94a4-1587d16f5094
    internal-label: Personalization
---
# Create dynamic content {#dynamic-content}

>[!BEGINSHADEBOX]

**On this page:** Learn how to use conditional rules to add dynamic content into your messages, both in personalization expressions and as content component variants in the Email Designer.

>[!ENDSHADEBOX]

Adobe Journey Optimizer allows you to leverage conditional rules created in the library to add dynamic content into your messages.

Dynamic content can be created into any field where you can add personalization using the personalization editor. This includes subject line, links, push notifications content, or text-type offers' representations. [Learn more about personalization](personalize.md)

Additionally, you can use conditional rules in the Email Designer to create multiple variants of a content component.

## Add dynamic content into expressions {#perso-expressions}

The steps to add dynamic content in expressions are as follows:

1. Navigate to the field where you want to add dynamic content, then open the personalization editor.

1. Select the **[!UICONTROL Conditions]** menu to display the list of available conditional rules. Click the + button next to a rule to add it into the current expression.

    You can also create a new rule by selecting **[!UICONTROL Create new]**. [Learn how to create conditions](create-conditions.md)

    ![Conditions menu with the plus button next to a rule in the personalization editor](assets/conditions-expression.png)

1. Add between the `{%if}` and `{%/if}` tags the content that you want to display if the conditional rule is met. You can add as many rules as needed to create several variants of an expression.

    In the example below, two variants have been created for a mobile message content, depending on the recipient's preferred language.

    ![Message content with English and French variants in the personalization editor](assets/conditions-language-sample.png)

1. Once your content is ready, you can preview different variants using either simulation method: click **[!UICONTROL Simulate content]** to test content variations with sample input data or AI auto-generation, or click **[!UICONTROL Simulate content]**, then select **[!UICONTROL Simulate content (AEP profiles)]** from the dropdown to preview with test profiles. [Learn how to test and preview messages](../content-management/preview-test.md)

    ![Preview & test screens showing the message variant for each test profile](assets/conditions-preview.png)

>[!CAUTION]
>
>If the Email Designer fails to render properly after adding conditional blocks, verify that each new condition's syntax is correct and that no duplicate or conflicting statements exist. If issues persist, consider rebuilding problematic sections in a fresh template and test each conditional block incrementally.


## Add dynamic content into emails {#emails}

>[!CONTEXTUALHELP]
>id="ac_conditional_content"
>title="Conditional content"
>abstract="Use conditional rules to create multiple variants of a content component. If none of the conditions are met when sending the message, the content from the Default variant will display."

>[!CONTEXTUALHELP]
>id="ac_conditional_content_select"
>title="Conditional content"
>abstract="Use a conditional rule saved into the library or create a new one."

>[!CONTEXTUALHELP]
>id="ac_conditional_content_default"
>title="Default variant"
>abstract="The Default variant displays when none of the conditions defined in the other variants are met. You can remove it if the content component should only display when a condition is met, removing the need for a default variant."

The steps to create variants of a content component in the Email Designer are as follows:

1. In the [Email Designer](../email/content-from-scratch.md), select a content component, then click **[!UICONTROL Enable conditional content]**.

    ![Enable conditional content button in the toolbar of a text component](assets/conditions-enable-conditional.png)

1. The **[!UICONTROL Conditional Content]** pane displays on the left. In this pane, you can create multiple variants of the selected content component using conditions.
    
    Configure your first variant by selecting the **[!UICONTROL Select condition]** button.

    ![Select condition button for a variant in the Conditional Content pane](assets/conditions-apply.png)

1. The conditions library displays. Select the conditional rule to associate to the variant, then click **[!UICONTROL Select]**. In this example, we want to adapt the component text depending on the recipient's preferred language.

    ![Select condition dialog with a conditional rule selected from the library](assets/conditions-select.png)

    You can also create a new rule by clicking **[!UICONTROL Create new]**. [Learn how to create conditions](create-conditions.md)

1. The conditional rule is associated to the variant. For better readability, rename the variant by selecting the **[!UICONTROL Rename]** action from the More actions icon.

    ![Rename action in the More actions menu of a conditional content variant](assets/conditions-rename.png)

1. Configure how the component should display if the rule is met when sending the message. In this example, we want to display the text in French if it is the recipient's preferred language.

    ![French variant of the text component in the Email Designer](assets/conditions-design.png)

1. Add as many variants as needed for the content component. You can switch at any time between the different variants to check how the content component will display depending on the conditional rules.

    >[!NOTE]
    >
    >* If none of the rules defined in the variants are met when sending the message, the content component will display the content defined in the **[!UICONTROL Default variant]**.
    >
    >* Conditional content will be evaluated against associated rules in the order in which the variants are displayed. The default variant is always displayed if no other conditions are met.
    >
    >* When simulating or rendering proofs for emails containing multiple conditional variants, Journey Optimizer may require more processing time. If you experience timeouts or error messages, consider reducing the total number of variants or simplifying conditional rules. Learn more about testing your content on [this page](../content-management/preview-test.md).
    

1. To delete a variant, click the More actions icon next to the desired variant and select **[!UICONTROL Delete]**.

    ![Delete action in the More actions menu of a conditional content variant](assets/conditions-delete.png)

{{$include /help/_includes/do-not-localize/personalization/ai-augmented-dynamic-content.md}}
