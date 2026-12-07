---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** Code your own lets you write or paste raw HTML to build email content directly in the Journey Optimizer Email Designer, add personalization, and work with the date and time functions available in email personalization.

**Intents:**

* Build email content by entering or pasting raw HTML code after selecting Code your own from the Email Designer home page.
* Use Code your own when you need full control over markup or when importing existing HTML.
* Define a preheader by adding the preheader text directly in your HTML code.
* Use the left pane of the code editor to leverage Journey Optimizer personalization capabilities.
* Clear your email content and start your email from a new design by selecting Change your design from the options menu.
* Check the message design and personalization using test profiles with Preview, then select Save and go back to the message creation screen to finalize your message.

**Glossary:**

* **Code your own** *(product-specific)*: The Email Designer mode that lets you write or paste raw HTML to build email content directly in the Journey Optimizer Email Designer.
* **Code editor** *(product-specific)*: The editor in which you enter or paste your raw HTML code when using Code your own; its left pane gives access to Journey Optimizer personalization capabilities.
* **Switch to code editor** *(product-specific)*: The option that lets you go back to the code editor from the Email Designer after selecting Change your design.
* **`getCurrentZonedDateTime()`**: A function that returns the current date and time with time zone information.
* **`currentTimeInMillis()`**: A function that returns the current time in epoch milliseconds.

**Guardrails:**

* Once you choose Code your own, you stay in the code editor: you cannot switch to the visual editor.
* Unlike when you design your email from scratch, the code editor does not offer a Preheader field.
* The plain text version of an email is not generated automatically with Code your own: you must manage it manually.
* Images from Adobe Experience Manager Assets cannot be referenced when using the Code your own method; store images referenced in your HTML code in a public location.
* The personalization editor in the Email Designer has some function limitations compared to journey expressions.
* The `now()` function is not supported in the Email Builder's expression language: it cannot be used within email content or the code editor, while it is available in journey conditions.

**Prerequisites and permissions:**

* You must have HTML skills to use Code your own.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Adobe Experience Manager — Acronym: AEM
* Do not confuse: "Code your own" ≠ "advanced HTML editor". The advanced HTML editor in the Email Designer lets you toggle between HTML view and the visual (Desktop) view at any time; with Code your own you stay in the code editor.

**FAQ:**

* **Can I switch from Code your own to the visual editor?** No. Once you choose this mode, you stay in the code editor and cannot switch to the visual editor.
* **Is the plain text version generated automatically with Code your own?** No. With Code your own, the plain text version of your email is not generated automatically: you must manage it manually.
* **How do I define a preheader when coding my own email content?** The code editor does not offer a Preheader field, so add the preheader text directly in your HTML code.
* **Can I use the `now()` function in email content?** No. The `now()` function is not supported in the Email Builder's expression language and cannot be used within email content or the code editor.
* **What can I use instead of `now()` in email personalization?** Use `getCurrentZonedDateTime()`, which is the recommended alternative to `now()`, or `currentTimeInMillis()`.
* **Can I reference images from Adobe Experience Manager Assets in my HTML code?** No. Store images referenced in your HTML code in a public location.
* **How do I clear my email content and start from a new design?** Select Change your design from the options menu. This action opens the selected template in the Email Designer, where you can complete the design of your email or go back to the code editor using the Switch to code editor option.

**Examples:**

* `getCurrentZonedDateTime()` example: `{%= getCurrentZonedDateTime() %}` returns `2024-12-06T17:22:02.281067+05:30[Asia/Kolkata]`.
* `currentTimeInMillis()` example: `{%= currentTimeInMillis() %}`.
* Reference to a pre-calculated date field in email personalization: `{%= profile.timeSeriesEvents._mobile.hotelBookingDetails.bookingDate %}`.
* Date manipulation with a date value from profile attributes in email personalization: `{%= formatDate(profile.timeSeriesEvents._mobile.hotelBookingDetails.bookingDate, "MM/dd/YY") %}`.

**Best practices:**

* `getCurrentZonedDateTime()` is the recommended alternative to `now()` for working with the current date and time in email personalization.
* Recommended workaround for date calculations in email content: pre-calculate date fields by calculating the required date values in your data pipeline or profile attributes before sending the email, then reference these pre-calculated values in your personalization.
* Recommended workaround for date calculations in email content: use date/time functions like `dayOfYear()` or `diffInDays()` with date values from profile attributes.
* Recommended workaround for date calculations in email content: create computed attributes that perform complex date calculations, making the results available as profile attributes.

**Related pages:**

* To open the home page where you select Code your own: [Email Designer](/help/using/email/get-started-email-design.md)
* To toggle between HTML view and the visual (Desktop) view instead: [Learn more about the advanced HTML editor](/help/using/email/email-expert-mode.md)
* To define a preheader and other email metadata: [Learn more about email metadata](/help/using/email/email-metadata.md)
* For the plain text version of an email: [Manage the text version of an email](/help/using/email/text-version-email.md)
* To leverage personalization capabilities in the left pane: [Personalize content in Journey Optimizer](/help/using/personalization/personalize.md)
* To check the message design and personalization using test profiles: [Preview and test your content](/help/using/content-management/preview-test.md)
* For the images that cannot be referenced with Code your own: [Adobe Experience Manager Assets](/help/using/integrations/assets.md)
* For the full list of supported date and time functions: [Date and time functions](/help/using/personalization/functions/dates.md)
* To create computed attributes that perform complex date calculations: [computed attributes](/help/using/audience/computed-attributes.md)

**Personas:**

* **marketer:** Can select Code your own from the Email Designer home page and enter or paste raw HTML code. Can use the left pane to leverage Journey Optimizer personalization capabilities. Can select Change your design from the options menu to clear the email content and start from a new design. Can select Preview to check the message design and personalization using test profiles. Can select Save, then go back to the message creation screen to finalize the message. The page states that once you choose this mode, you stay in the code editor and cannot switch to the visual editor. Where: "Use the code editor".

**Onboarding:**

* **Level:** Intermediate, Experienced
* **First minimal step:** From the Email Designer home page, select Code your own.

+++

<!-- ai-section-version: 1 | source-hash: 45a5f6de -->
