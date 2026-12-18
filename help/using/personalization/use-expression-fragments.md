---
solution: Journey Optimizer
product: journey optimizer
title: Use expression fragments
description: Learn how to use expression fragments in the [!DNL Journey Optimizer] personalization editor.
feature: Personalization, Fragments
topic: Personalization
role: Developer
level: Intermediate
keywords: expression, editor, library, personalization
exl-id: 74b1be18-4829-4c67-ae45-cf13278cda65
TQID: 'https://experienceleague.adobe.com/0N5waBGElHBnlsk1pHhKT8roaly-A6srIjb3UPIDNqY'
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: fda7be7c-b81e-42c0-95a9-616e5b893c03
    internal-label: Build expressions
  - id: e27fbada-1278-56f5-ac8f-e77b392cb15b
    internal-label: Personalization
  - id: dc22c819-3f29-4e91-8b7d-5c6719831141
    internal-label: Content management
subfeature_v2:
  - id: a757b957-83f3-4a4d-9775-a93854f84f77
    internal-label: Conditional instruction
  - id: c6e980f5-2d4f-494f-beef-186b9ecf1513
    internal-label: Fragments
role_v2:
  - id: ff6a42d2-313e-452e-93a6-792e4fad9ff8
    internal-label: Developer
level_v2:
  - id: b5a62a22-46f7-4f0d-b151-3fc640bef588
    internal-label: Intermediate
topic_v2:
  - id: b5ce8718-c3af-4fdb-a1a9-fca32f83a87c
    internal-label: Implementation
  - id: c1579802-ddd4-4214-8a91-97b2066abe11
    internal-label: Troubleshooting
  - id: e0eb8757-182f-49f3-94a4-1587d16f5094
    internal-label: Personalization
---
# Leverage expression fragments {#use-expression-fragments}

>[!BEGINSHADEBOX]

**On this page:** Learn how to insert and reuse expression fragments in the personalization editor, work with implicit variables, use fragments inside loops, customize editable fields, and break inheritance in Adobe Journey Optimizer.

>[!ENDSHADEBOX]

When using the **personalization editor**, you can leverage all the expression fragments that have been created or saved to the current sandbox.

A fragment is a reusable component that can be referenced across [!DNL Journey Optimizer] campaigns and journeys. This functionality allows you to prebuild multiple custom content blocks that can be used by marketing users to quickly assemble contents in an improved design process. [Learn more on fragments](../content-management/fragments.md)

➡️ [Learn how to manage, author and use fragments in this video](../content-management/fragments.md#video-fragments)

## Use an expression fragment {#use-expression-fragment}

To add expression fragments to your content, follow the steps below.

>[!NOTE]
>
>You can add up to 30 fragments in a given delivery. Fragments can only be nested up to 1 level.

1. Open the [personalization editor](personalization-build-expressions.md) and select the **[!UICONTROL Fragments]** button on the left pane.

    The list displays all the expression fragments that have been created or saved as fragments on the current sandbox. [Learn how to create fragments](../content-management/create-fragments.md)
    They are sorted by creation date: recently added expression fragments are shown first in the list.

    ![Fragments pane of the personalization editor listing expression fragments](assets/expression-fragments-pane.png)

    You can also refresh this list. 
    
    >[!NOTE]
    >
    >If some fragments were modified or added while you are editing your content, the list will be updated with the latest changes.

1. Place the cursor at the desired location in the content, then click the + icon next to an expression fragment to insert the corresponding fragment ID into the editor.

    >[!NOTE]
    >
    >You can also add expression fragments to the `<head>` section of an email or content template.

    ![Add button next to an expression fragment and its inserted fragment ID](assets/expression-fragment-add.png)

    >[!CAUTION]
    >
    >You can add any **Draft** or **Live** fragment to your content. However, you will not be able to activate your journey or campaign if a fragment with the **Draft** status is being used in it. At journey or campaign publication, draft fragments will show an error and you will need to approve them to be able to publish.

1. Once the fragment ID has been added, if you open the corresponding expression fragment and [edit it](../content-management/manage-fragments.md#edit-fragments) from the interface, the changes are synchronized. They are automatically propagated to all draft or live journeys/campaigns containing that fragment ID.

1. Click the **[!UICONTROL More actions]** button next to a fragment. From the contextual menu that opens, select **[!UICONTROL View fragment]** to get more information about that fragment. The **[!UICONTROL Fragment ID]** is also displayed and can be copied from here.

    ![Fragment info pane opened with View fragment from the More actions menu](assets/expression-fragment-view.png)

1. You can open the expression fragment in another window to edit its content and properties - either using the **[!UICONTROL Open fragment]** option in the contextual menu or from the **[!UICONTROL Fragment info]** pane. [Learn how to edit a fragment](../content-management/manage-fragments.md#edit-fragments)

    ![Open draft version menu option and open control in the Fragment info pane](assets/expression-fragment-open.png)

1. You can then customize and validate your content as usual using all the personalization and authoring capabilities of the [personalization editor](personalization-build-expressions.md).

1. In some cases, you only need to compute variables, so you may want to hide the content of the expression fragment. To do this, use the `render` attribute and set it to `false`. For example:

    ```
    Hi {{profile.person.name.firstName|fragment id='ajo:fragmentId/variantId' mode ='inline' render=false}}
    ```

>[!NOTE]
>
>If you create an expression fragment that contains multiple line breaks and use it in [Mobile message](../mobile/create-mobile-message.md#sms-content) or [push](../push/design-push.md) content, the line breaks are preserved. Thus make sure to test your [Mobile message](../mobile/send-mobile-message.md) or [push](../push/send-push.md) message before sending it.

## Use implicit variables {#implicit-variables}

The implicit variables enhance the existing fragment functionality to improve efficiency for content reusability and scripting use cases. Fragments can use input variables and create output variables which can be used in campaign and journey content.

This capability can for example be used to initialize tracking parameters of your emails, based on the current campaign or journey, and use these parameters into the personalized links added to the email content.

The following use cases are possible:

1. **Use input variables in a fragment.**

    When a fragment is used in a campaign/journey action content, it has the ability to leverage variables that were declared outside of the fragment. Below is an example: 

    ![Variables declared in the content and the Hero block fragment that uses them](../personalization/assets/variable-in-a-fragment.png)

    We can see above the `utm_content` variable is declared in the campaign content. When the fragment **Hero block** is used, it will show a link to which the `utm_content` parameter value will be appended. The final result is: `https://luma.enablementadobe.com?utm_campaign= Product_launch&utm_content= start_shopping`.
    
1. **Use output variables from a fragment.**

    Variables calculated or defined inside a fragment are available for use in your contents. In the following example, a fragment **F1** declares a set of variables:

    ![Fragment editor declaring the utm_campaign and utm_content variables](../personalization/assets/personalize-with-variables.png)

    In an email content, you can have the following personalization:

    ![Link using the utm_campaign and utm_content variables from the inserted fragment](../personalization/assets/use-fragment-variable.png)

    The fragment F1 initializes the following variables: `utm_campaign` and `utm_content`. Then the link in the message content will have these parameters appended. The final result is: `https://luma.enablementadobe.com?utm_campaign= Product_launch&utm_content= start_shopping`.

>[!NOTE]
>
>At runtime, the system expands what is inside fragments and then interprets the personalization code from top to bottom. Keeping this in mind, more complex use cases can be achieved. For example, you can have a fragment F1 passing variables to another fragment F2 sitting below. You can also have a visual fragment F1 passing variables to a nested expression fragment F2. 

## Use expression fragments inside loops {#fragments-in-loops}

When using expression fragments within `{{#each}}` loops, it is important to understand how variable scoping works. Expression fragments can access global variables defined in your message content, but they cannot receive loop-specific variables as parameters.

### Supported pattern: Use global variables {#global-variables-in-loops}

Expression fragments can reference global variables that are defined outside of the fragment, even when the fragment is called from within a loop. This is the recommended approach when you need to use fragments in iterative contexts.

**Example: Using a fragment with global variables inside a loop**

In your message content, define a global variable and use a fragment that references it:

```handlebars
{% let globalDiscount = 15 %}

{{#each context.journey.actions.GetProducts.items as |product|}}
  <div class="product">
    <h3>{{product.name}}</h3>
    <p>Price: ${{product.price}}</p>
    {{fragment id='ajo:fragment123/variant456' mode='inline'}}
  </div>
{{/each}}
```

In the expression fragment (fragment123), you can reference the `globalDiscount` variable:

```handlebars
<p class="discount-info">Save {{globalDiscount}}% on all items!</p>
```

This pattern works because the global variable is accessible throughout the message, including within fragments, regardless of loop context.

### Not supported: Passing loop variables as fragment parameters {#loop-variables-limitations}

You cannot pass the current iteration item (e.g., `product` in the example above) as a parameter to an expression fragment. The fragment cannot directly access loop-scoped variables from the surrounding `{{#each}}` block.

**Example: What does NOT work**

```handlebars
{{#each context.journey.actions.GetProducts.items as |product|}}
  <!-- This will NOT work as expected -->
  {{fragment id='ajo:fragment123/variant456' mode='inline' currentProduct=product}}
{{/each}}
```

The fragment cannot receive `product` as a parameter and use it internally because parameter passing for loop-specific variables is not supported in the current implementation.

### Recommended workarounds {#fragments-in-loops-workarounds}

When you need to use expression fragments with data from a loop, consider these approaches:

1. **Include logic directly in the message**: Instead of using a fragment for loop-specific logic, add the personalization code directly within your `{{#each}}` block.

    ```handlebars
    {{#each context.journey.actions.GetProducts.items as |product|}}
      <div class="product">
        <h3>{{product.name}}</h3>
        <p>Price: ${{product.price}}</p>
        {{#if product.price > 100}}
          <span class="premium-badge">Premium Product</span>
        {{/if}}
      </div>
    {{/each}}
    ```

2. **Use fragments outside of loops**: If the fragment content is not loop-dependent, call the fragment before or after the iteration block.

    ```handlebars
    {{fragment id='ajo:fragment123/variant456' mode='inline'}}
    
    {{#each context.journey.actions.GetProducts.items as |product|}}
      <div class="product">
        <h3>{{product.name}}</h3>
        <p>Price: ${{product.price}}</p>
      </div>
    {{/each}}
    ```

3. **Set multiple global variables**: If you need to pass different values to a fragment across iterations, set global variables before each fragment call (though this limits flexibility).

>[!NOTE]
>
>For iterating over contextual data and working with loops, see the comprehensive guide on [iterating over contextual data](iterate-contextual-data.md), which includes best practices, troubleshooting tips, and advanced patterns.

## Customize editable fields {#customize-fields}

If certain portions of an expression fragment have been made editable using variables, you can override their default values using a specific syntax. [Learn how to make your fragments customizable](../content-management/customizable-fragments.md)

To customize the fields, follow these steps:

1. Insert the fragment into your code from the **[!UICONTROL Fragments]** menu.

1. Use the `<fieldId>="<value>"` code at the end of the syntax to override the default value of the variable.

    In the example below, we are overriding the value of a variable whose ID is "sports" with the "yoga" value. This will display "yoga" in your fragment content everywhere the "sport" variable is referenced.

    ![Fragment syntax in the Subject line editor with the sport field set to yoga](../content-management/assets/fragment-expression-use.png)

An example showing how to add editable fields into an expression fragment and override their values when creating an email is available in [this section](../content-management/customizable-fragments.md#example).

## Use dynamic fragment resolution {#dynamic-resolution}

Instead of statically embedding a fragment ID at design time, you can resolve the fragment ID dynamically at runtime per recipient. This allows different profiles to receive entirely different content blocks within the same campaign or journey, based on profile attributes, dataset lookups, or context data.

[Learn how to use dynamic fragments](../content-management/dynamic-fragments.md)

## Break inheritance {#break-inheritance}

When adding a fragment ID to the personalization editor, the changes made to the original expression fragment are synchronized.

However, you can also paste the content of an expression fragment into the editor. From the contextual menu, select **[!UICONTROL Paste fragment]** to insert that content.

![Paste fragment option in the fragment menu with the pasted content in the editor](assets/expression-fragment-paste.png)

In that case, the inheritance from the original fragment is broken. The content of the fragment is copied into the editor, and the changes are not synchronized anymore.

It becomes a standalone element that is no longer linked to the original fragment; you can edit it as any other element in your code.

{{$include /help/_includes/do-not-localize/personalization/ai-augmented-use-expression-fragments.md}}
