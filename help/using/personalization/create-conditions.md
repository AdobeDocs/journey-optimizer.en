---
solution: Journey Optimizer
product: journey optimizer
title: Create conditions
description: Learn how to create conditions
feature: Personalization, Rules
topic: Personalization
role: Developer
level: Intermediate
keywords: expression, editor, conditional, rules
exl-id: 246a4a55-059e-462c-ac1e-43b90f4abda4
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: fda7be7c-b81e-42c0-95a9-616e5b893c03
    internal-label: Build expressions
  - id: e27fbada-1278-56f5-ac8f-e77b392cb15b
    internal-label: Personalization
  - id: 736fce34-6237-51e6-acd3-371abb174feb
    internal-label: Rules
subfeature_v2:
  - id: a757b957-83f3-4a4d-9775-a93854f84f77
    internal-label: Conditional instruction
role_v2:
  - id: ff6a42d2-313e-452e-93a6-792e4fad9ff8
    internal-label: Developer
level_v2:
  - id: b5a62a22-46f7-4f0d-b151-3fc640bef588
    internal-label: Intermediate
---
# Work with conditional rules {#conditions}

>[!BEGINSHADEBOX]

**On this page:** Learn how to build conditional rules from profile attributes, contextual events, and audiences in the personalization editor, and save them to the library for reuse across your content.

>[!ENDSHADEBOX]

Conditional rules are sets of rules that define which content should be displayed in your messages, depending on various criteria like profiles' attributes, audience membership or contextual events.

Conditional rules are created using the personalization editor and can be stored if you want to reuse them across your contents. [Learn how to save a conditional rule to the library](#save)

>[!NOTE]
>
>Individuals will need the [Manage Library Items](../administration/ootb-product-profiles.md) permission to save or delete conditional rules. Saved conditions are available for use by all users within an organization.

## Access the conditional rule builder {#access}

Conditional rules are created from the **[!UICONTROL Conditions]** menu within the personalization editor, which is accessible either:

* From the Email Designer, when enabling dynamic content for a component in the email body. [Learn how to add dynamic content into emails](dynamic-content.md#emails)

    ![Email Designer Conditional Content pane with the Apply condition button](assets/conditions-access-email.png)

* In any field where you can add personalization using the [personalization editor](personalization-build-expressions.md).

    ![Conditions menu with the Create new button in the personalization editor](assets/conditions-access-editor.png)

## Create a conditional rule {#create-condition}

>[!CONTEXTUALHELP]
>id="ajo_expression_editor_conditions_create"
>title="Create condition"
>abstract="Combine profile attributes, contextual events or audiences to build rules that define which content should be displayed in your messages."

>[!CONTEXTUALHELP]
>id="ajo_expression_editor_conditions"
>title="Create condition"
>abstract="Combine profile attributes, contextual events or audiences to build rules that define which content should be displayed in your messages."

The steps to create a conditional rule are as follows:

1. Access the **[!UICONTROL Conditions]** menu from the personalization editor or the Email Designer, then click **[!UICONTROL Create new]**.

1. Build the conditional rule according to your needs. To do this, drag and drop and arrange the desired attributes from the left menu into the canvas. 

    The steps to combine attributes into the canvas are similar to the segment building experience. For more information on how to work with the rule builder canvas, refer to [this documentation](https://experienceleague.adobe.com/docs/experience-platform/segmentation/ui/segment-builder.html#rule-builder-canvas).
    
    ![Create condition screen with a conditional rule built in the canvas](assets/conditions-create.png)

    Attributes are organized into three tabs:

    * **[!UICONTROL Profile]**:
        * **[!UICONTROL Audiences]** lists all audience attributes (i.e. status, version etc.) for [Adobe Experience Platform Segmentation service](https://experienceleague.adobe.com/docs/experience-platform/segmentation/home.html){target="_blank"},
        * **[!UICONTROL XDM Individual profiles]** lists all the profile attributes associated to the [Experience Data Model (XDM) schema](https://experienceleague.adobe.com/docs/experience-platform/xdm/home.html){target="_blank"} defined in Adobe Experience Platform.
        * **[!UICONTROL Target]**: in Orchestrated campaigns, this folder lists incoming audience and enrichment attributes from the campaign worktable, including data from relational schemas. [Learn more about Profile and target attributes in Orchestrated campaigns](../orchestrated/add-personalization.md#attributes).
    * **[!UICONTROL Contextual]**: when your message is used in a journey, contextual journey fields are available through this tab.
    * **[!UICONTROL Audiences]**: lists all the audiences generated from segment definitions created in [Adobe Experience Platform Segmentation service](https://experienceleague.adobe.com/docs/experience-platform/segmentation/home.html){target="_blank"}.

1. Once your conditional rule is ready, you can add it to your message to create dynamic content. [Learn how to add dynamic content](dynamic-content.md)

    You can also save the rule to allow further reuse. [Learn how to save a condition](#save)

## Save a conditional rule {#save}

If there are condition rules that you will frequently reuse, you can save them to the conditions library. All saved rules are shared and can be accessed and used by individuals within your organization.

>[!NOTE]
>
>Conditional rules that leverage journey contextual attributes cannot be saved to the library.

1. In the condition edition screen, click the **[!UICONTROL Save condition]** button.

1. Give a name and a description (optional) to the rule, then click **[!UICONTROL Add]**.

    ![Save condition pane for naming a conditional rule in the Edit condition screen](assets/conditions-name-description.png)

1. The conditional rule is saved to the library. You can now use it to create dynamic content into your messages. [Learn how to add dynamic content](dynamic-content.md)


>[!CAUTION]
>
>When naming conditional content variants, use only alphanumeric characters (A-Z, a-z, 0-9). The use of special characters (such as `<`, `>`, `=`, `{`, `}`, etc.) in variant names can cause the template editor to break or hide components. 

## Edit and delete saved conditional rules {#edit-delete}

You can delete a conditional rule at any time using the ellipsis button.

![Ellipsis menu of a saved condition in the Conditions list](assets/conditions-open.png)

Conditional rules saved to the library cannot be modified. However, you can still use them to create new rules. To do this, open the conditional rule, make the desired changes then save it to the library. [Learn how to save a condition to the library](#save)

{{$include /help/_includes/do-not-localize/personalization/ai-augmented-create-conditions.md}}
