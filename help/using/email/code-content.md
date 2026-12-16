---
solution: Journey Optimizer
product: journey optimizer
title: Code your own email content
description: Learn how to code your own email content
feature: Email Design
topic: Content Management
role: User
level: Intermediate, Experienced
keywords: code, HTML, editor
exl-id: 5fb79300-08c6-4c06-a77c-d0420aafca31
TQID: 'https://experienceleague.adobe.com/8CR92GEP0qQqj2h-JqzUdu9oq07Ahedcs1xh8rINvkY'
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: dc22c819-3f29-4e91-8b7d-5c6719831141
    internal-label: Content management
  - id: fe338112-e2ce-4876-8989-fc4d497613f1
    internal-label: Email
subfeature_v2:
  - id: d595a60b-bcf5-4a63-a189-66a0be755cc7
    internal-label: Templates
  - id: ee5bb250-0884-4d71-86eb-d8489e8bcadd
    internal-label: Email design
  - id: fb9a80eb-bebc-492f-a0e9-584595621ebb
    internal-label: Publish
role_v2:
  - id: b69b2659-1057-424e-8fc5-ed9e016dc554
    internal-label: User
level_v2:
  - id: b5a62a22-46f7-4f0d-b151-3fc640bef588
    internal-label: Intermediate
  - id: d378ca77-2da1-4f39-ad92-1917fe974a38
    internal-label: Experienced
topic_v2:
  - id: e0eb8757-182f-49f3-94a4-1587d16f5094
    internal-label: Personalization
---
# Code your own content {#code-content}

>[!BEGINSHADEBOX]

**On this page:** Learn how to write or paste raw HTML in the Email Designer code editor to build email content, including how to add personalization and the available date and time functions.

>[!ENDSHADEBOX]

<!-- **When to use this approach:** When you need full control over markup and have HTML skills. You stay in the code editor and cannot switch to the visual editor. Compare all methods on the [Start creating content](../../rp_landing_pages/start-creating-content-landing-page.md#choose-method) page. -->

**[!UICONTROL Code your own]** lets you write or paste raw HTML to build email content directly in the [!DNL Journey Optimizer] Email Designer. Use this mode when you need full control over markup or when importing existing HTML.

You must have HTML skills, and once you choose this mode, you stay in the code editor—you cannot switch to the visual editor.

With **[!UICONTROL Code your own]**, the plain text version of your email is not generated automatically. You must manage it manually. [Learn more about the text version of an email](text-version-email.md)

➡️ [Discover this feature in video](#video)

>[!NOTE]
>
>**[!UICONTROL Code your own]** is not the same as the advanced HTML editor in the Email Designer. The advanced HTML editor lets you toggle between HTML view and the visual (Desktop) view at any time—not the code editor. [Learn more about the advanced HTML editor](email-expert-mode.md).

## Use the code editor {#use-code-editor}

To create or edit email content using the code editor, follow these steps.

1. From the [Email Designer](get-started-email-design.md) home page, select **[!UICONTROL Code your own]**.

    ![Create your email screen with the Code your own option](assets/code-your-own.png)

1. Enter or paste your raw HTML code. 

    >[!NOTE]
    >
    >Unlike when you design your email from scratch, the code editor does not offer a **[!UICONTROL Preheader]** field. To define a preheader, add the preheader text directly in your HTML code. [Learn more about email metadata](email-metadata.md)

1. Use the left pane to leverage [!DNL Journey Optimizer] personalization capabilities. [Learn more](../personalization/personalize.md)

    ![Code editor with the personalization pane on the left](assets/code-editor.png)

    >[!NOTE]
    >
    >The personalization editor in the Email Designer has some function limitations compared to journey expressions. [Learn more about date/time function limitations](#date-time-limitations)

1. If you want to clear your email content and start your email from a new design, select **[!UICONTROL Change your design]** from the options menu.
    
    ![Change your design option in the code editor options menu](assets/code-editor-change-design.png)

    >[!NOTE]
    >
    >This action opens the selected template in the Email Designer. From there, you can either complete the design of your email, or go back to the code editor using the **[!UICONTROL Switch to code editor]** option.

1. Click the **[!UICONTROL Preview]** button to check the message design and personalization using test profiles. [Learn more](../content-management/preview-test.md)

    ![Preview button in the code editor toolbar](assets/code-editor-preview.png)

1. Once your code is ready, click **[!UICONTROL Save]** then go back to the message creation screen to finalize your message.

    ![Back arrow at the top left of the code editor](assets/code-editor-save.png)

>[!CAUTION]
>
>Images from [Adobe Experience Manager Assets](../integrations/assets.md) cannot be referenced when using the Code your own method. Store images referenced in your HTML code into a public location.

## Date and time function limitations {#date-time-limitations}

When using personalization in the Email Designer code editor, the `now()` function is not available for dynamic date calculations.

>[!IMPORTANT]
>
>The `now()` function is **not supported** in the Email Builder's expression language. While `now()` is available in journey conditions, it cannot be used within email content or the code editor.

**Available alternatives:**

Use the following functions to work with current date and time in email personalization:

* **`getCurrentZonedDateTime()`** - Returns the current date and time with time zone information. This is the recommended alternative to `now()`.
  
  Example: `{%= getCurrentZonedDateTime() %}` returns `2024-12-06T17:22:02.281067+05:30[Asia/Kolkata]`

* **`currentTimeInMillis()`** - Returns current time in epoch milliseconds.
  
  Example: `{%= currentTimeInMillis() %}`

**Recommended workarounds:**

If you need to perform date calculations in your email content:

* **Pre-calculate date fields** - Calculate required date values in your data pipeline or profile attributes before sending the email, then reference these pre-calculated values in your personalization.
  
  Example: `{%= profile.timeSeriesEvents._mobile.hotelBookingDetails.bookingDate %}`

* **Use date manipulation functions** - Use [date/time functions](../personalization/functions/dates.md) like `dayOfYear()` or `diffInDays()` with date values from profile attributes.
  
  Example: `{%= formatDate(profile.timeSeriesEvents._mobile.hotelBookingDetails.bookingDate, "MM/dd/YY") %}`

* **Use computed attributes** - Create [computed attributes](../audience/computed-attributes.md) that perform complex date calculations, making the results available as profile attributes.

See [Date and time functions](../personalization/functions/dates.md) for the full list of supported functions.

{{$include /help/_includes/do-not-localize/email/ai-augmented-code-content.md}}
