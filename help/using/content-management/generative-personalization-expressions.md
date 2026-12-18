---
solution: Journey Optimizer
product: journey optimizer
title: Generate content for personalization expressions
description: Learn how to use Generate Content in Journey Optimizer to generate personalization expressions from natural language in the Personalization Editor, and how the Add expression control works in the Email Designer.
feature: Content Assistant
topic: Content Management, Artificial Intelligence
role: User
level: Intermediate
mini-toc-levels: 1
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: dc22c819-3f29-4e91-8b7d-5c6719831141
    internal-label: Content management
subfeature_v2:
  - id: d6e0d39b-5df3-4c72-8263-fd834397ee97
    internal-label: AI content generation
  - id: c41e8697-e629-4c38-96b3-564faaa17acf
    internal-label: Dynamic content
  - id: f659587f-8bf8-5d99-be43-652c46ebaa44
    internal-label: Content Assistant
role_v2:
  - id: b69b2659-1057-424e-8fc5-ed9e016dc554
    internal-label: User
level_v2:
  - id: b5a62a22-46f7-4f0d-b151-3fc640bef588
    internal-label: Intermediate
---
# Generate content for personalization expressions{#generative-personalization-expressions}

>[!BEGINSHADEBOX]

**On this page:** Learn how to use Generate Content in Adobe Journey Optimizer to generate, fix, and explain personalization expressions from natural language in the Personalization Editor and the Email Designer.

>[!ENDSHADEBOX]

>[!IMPORTANT]
>
>Before starting using this capability, read out related [Guardrails and Limitations](gs-generative.md#generative-guardrails).
></br>
>
>You must agree to a [user agreement](https://www.adobe.com/legal/licenses-terms/adobe-dx-gen-ai-user-guidelines.html) before you can use Generate Content in Journey Optimizer. For more information, contact your Adobe representative.

## Overview {#where-available}

[!UICONTROL Generate Content] helps you generate new personalization from plain language, explain what existing expressions do, and fix issues in selected code, so that you spend less time on syntax and manual field discovery. You can also iterate on a selection or ask for other changes in conversation. It is available in two ways:

* **[!UICONTROL Personalization Editor]** — wherever the editor is available across channels (subject line, body, and other fields that open it). This is the general path for AI-assisted personalization. For where and how to open the editor, see [Add personalization](../personalization/personalization-build-expressions.md#where).
* **Email Designer toolbar** — when you author emails in the Email Designer, select a component and use **[!UICONTROL Add expression]** in the contextual toolbar to open the expression generator in a toolbox without opening the full editor first. This entry point is not available outside email authoring. See [Generate from the Email Designer](#generate-email-designer).

For broader Generate Content setup and languages, see [Get started with Generate Content](gs-generative.md). For personalization concepts, see [Get started with personalization](../personalization/personalize.md). To write prompts that produce usable expressions, see [Write effective prompts for personalization expressions](#prompt-best-practices). For content-generation prompt ideas (tone, style, brand), see [Generate content prompt best practices](ai-assistant-prompting-guide.md).

Depending on your campaign or journey context, [!UICONTROL Generate Content] can work with data and constructs the [!UICONTROL Personalization Editor] already exposes — for example profile attributes, segment membership, helper functions, and related personalization sources.

>[!NOTE]
>
>[!UICONTROL Generate Content] keeps context from your prompts only while it stays open in that session. Closing [!UICONTROL Generate Content] or the editor clears the conversation; the next time you open it, you start a new conversation.

## Generate personalization expressions {#generate}

These steps cover generating personalization expressions from scratch. To work with code already in the editor, see [Edit, fix or explain existing code](#edit-existing).

1. In your message or content, open the **[!UICONTROL Personalization Editor]**.

1. Place your cursor in the editor where you want generated personalization code to be inserted, then click the **[!UICONTROL Generate Content]** button.

    ![Generate expression button at the bottom of the Personalization Editor](assets/ai-perso-access.png)

1. In the text field, describe the personalization expression you want in plain language — for example which profile attributes, segments, or logic you need, then click **[!UICONTROL Generate]**.

    You can also use ready-to-use prompts from the **[!UICONTROL Quick Prompts]** section, such as personalized greeting, promo code generation, and more.

    ![Generate expression panel with a typed prompt and the Generate button](assets/ai-perso-generate.png)

    >[!NOTE]
    >
    >Any unrelated prompt or question returns an out-of-scope error. Adjust your prompt and ask a relevant question about the personalization you need.

1. You can keep discussing with [!UICONTROL Generate Content] in a multi-turn conversation: it keeps context from your prompts so you can refine the same expression step by step. To start over, click the **[!UICONTROL New session]** button.

    ![New session button in the Generate expression panel](assets/ai-perso-question.png)

1. Use the **[!UICONTROL Add explanation]** button to add inline documentation explaining what the expression does.

    ![Generated expression with an explanation added in the Generate expression panel](assets/ai-perso-explain.png)

1. Click the **[!UICONTROL Preview]** button to see how the expression evaluates against a sample profile and to view the associated payload as JSON.

    ![Preview of the expression output and JSON payload for a sample profile](assets/ai-perso-preview-button.png)
    
    This control is for a quick check of your personalization code in the editor — not a full message preview of your content. For complete validation of the experience, use your usual simulation flow. [Learn how to preview & test your content](../content-management/preview-test.md)

    If you need the sample adjusted (for example, different attributes emphasized), describe what you need in the discussion with [!UICONTROL Generate Content] and include the keyword **preview** in your prompt.

    >[!NOTE]
    >
    >Do not expect multiple preview rows or exhaustive scenarios here. The control is intentionally limited to **one** sample evaluation for a quick code check, not partial coverage across many profiles. Asking for an unrealistically large set of previews may cause the request to fail.

1. To implement the output in your personalization expression, click **[!UICONTROL Apply]**. The output is inserted at the cursor location in the personalization editor. To replace code that is already there instead, select that code in the editor first, then use **[!UICONTROL Edit with Generate Content]** (see [Edit, fix or explain existing code](#edit-existing)).

    You can also copy the output and paste it where you need it using the ![Copy icon](../orchestrated/assets/do-not-localize/activity-copy.svg) icon.

## Edit, fix or explain existing code {#edit-existing}

You can select an existing personalization expression and use Generate Content to fix personalization issues, explain what the code does, or ask for other changes.

1. Select existing personalization code in the editor.

1. Right-click the selection and choose **[!UICONTROL Edit with Generate Content]** so [!UICONTROL Generate Content] uses your selection as context.

    ![Edit with AI Assistant option in the editor right-click menu](assets/ai-perso-right-click.png)

1. **[!UICONTROL Generate Content]** opens. Select the **[!UICONTROL Explain]** or **[!UICONTROL Fix]** button, or use the text field to ask for other changes and start a conversation.

    ![Generate expression panel with selected code and the Explain and Fix buttons](assets/ai-perso-edit.png)

1. When you select **[!UICONTROL Fix]**, click **[!UICONTROL Show fix details]** in the discussion to show an explanation of the fix and a line-by-line before and after preview.

    ![Code Fix Details with original and fixed code in the Generate expression panel](assets/ai-perso-fix.png)

1. As when you generate a personalization expression, click **[!UICONTROL Apply]** to implement the generated output. It replaces the code you had selected in the personalization editor. For example, if you asked for an explanation of the code, applying will add comments in the expression that describe what it does.

## Generate from the Email Designer toolbar {#generate-email-designer}

>[!NOTE]
>
>This section applies only when you edit **email** content in the Email Designer. For other channels, use the **[!UICONTROL Personalization Editor]**.

In the Email Designer, you can use [!UICONTROL Generate content for personalization expressions] from the contextual toolbar without opening the full [!UICONTROL Personalization Editor] first.

1. In the Email Designer, select the component you want to personalize, and click at the location where you want to insert the expression.

1. In the contextual toolbar, click **[!UICONTROL Add expression]**.

    ![Add expression button in the contextual toolbar of the Email Designer](assets/ai-perso-add-expression.png)

1. A toolbox opens where you can prompt Generate Content for personalization. Type what you need in plain language, and [!UICONTROL Generate Content] suggests profile fields and other attributes that match your prompt so you can build the expression faster.

1. [!UICONTROL Generate Content] generates the expression.

    ![Use AI to generate popover with a generated expression in the Email Designer](assets/ai-perso-add-expression-insert.png)

    You can:

    * Validate the expression output with one sample value - use the **[!UICONTROL Preview]** tab.
    * Generate another suggestion from the same prompt - use **[!UICONTROL Regenerate]**.
    * Clear the discussion and start over - use **[!UICONTROL Reset]**.
    * Refine the expression in the full editor - click the ![Edit icon](assets/do-not-localize/Smock_Edit_18_N.svg "Edit") icon to open **[!UICONTROL Personalization Editor]**.

1. When you are satisfied with the result, click **[!UICONTROL Insert]** to add the expression to your content.

## Write effective prompts for personalization expressions {#prompt-best-practices}

Prompts for personalization expressions differ from content-generation prompts, which center on tone, style, and brand. Because [!UICONTROL Generate Content] builds template logic that resolves against profile and contextual data, your prompt should describe that logic precisely. Start from the customer experience you want to deliver, then express it in terms [!UICONTROL Generate Content] can translate into an expression.

An effective prompt generally defines four elements:

* **Data source** — the profile attribute, context data, segment, offer, or other resource to evaluate. Include the exact field path when you know it, such as `profile.person.name.firstName`.
* **Condition** — the logic to apply, for example whether a value exists or matches a specific criterion.
* **Output** — what to display when the condition is met, including any required format.
* **Fallback** — what to display when the data is missing or the condition is not met.

For example, a request to *take the customer's renewal date, add one year, format it as MM/dd/yy, and display nothing when the renewal date is missing* provides a data source, a transformation, an output format, and a fallback — everything [!UICONTROL Generate Content] needs to produce a usable expression.

### Recommendations {#prompt-recommendations}

To get the most relevant results:

* Keep each prompt focused on a single personalization rule rather than combining several unrelated rules in one request.
* Reference only fields, fragments, offers, and datasets that exist in your environment. [!UICONTROL Generate Content] works with what the editor exposes and does not create data sources for you.
* Describe fallback behavior for optional or potentially missing data, so the expression resolves gracefully for every profile.
* State the expected output structure explicitly when it matters — for example, the keys an offer payload must return as JSON.
* When you edit existing code, provide only the relevant expression as context instead of an entire message, and use **[!UICONTROL Explain]** to understand code before you apply a **[!UICONTROL Fix]** or other change.

## Data and setup requirements {#requirements}

[!UICONTROL Generate Content] generates expressions from the resources the [!UICONTROL Personalization Editor] already exposes, so the underlying data must be configured and available. If a prompt does not return a usable expression, confirm that:

* the field you referenced belongs to a schema that is active in your environment,
* any fragment you want to reuse is published,
* any dataset used for a lookup is enabled for lookups, and
* your request relates to template personalization rather than another task.

When the setup is correct, refine the prompt by clarifying the data source, condition, output, and fallback, then generate again.

{{$include /help/_includes/do-not-localize/content-management/ai-augmented-generative-personalization-expressions.md}}
