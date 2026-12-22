---
solution: Journey Optimizer
product: journey optimizer
title: Design emails
description: Learn how to design your emails
feature: Email Design
topic: Content Management
role: User
level: Beginner, Intermediate
keywords: email, design, stock, assets
exl-id: e4f91870-f06a-4cd3-98b7-4c413233e310
TQID: 'https://experienceleague.adobe.com/fyUHQD4jpIUI2KdyrGbgktEhNNc4OWYRJ8AkgZhrIoQ'
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: d556b755-390a-43f0-be32-a08cf6236126
    internal-label: Configuration
  - id: dc22c819-3f29-4e91-8b7d-5c6719831141
    internal-label: Content management
  - id: fe338112-e2ce-4876-8989-fc4d497613f1
    internal-label: Email
  - id: bb359667-ec7d-4d4b-8663-5850fc219d32
    internal-label: Administration
subfeature_v2:
  - id: ee5bb250-0884-4d71-86eb-d8489e8bcadd
    internal-label: Email design
  - id: e30b0a1a-b594-47b8-af94-1e3a2be6df11
    internal-label: Get started
role_v2:
  - id: b69b2659-1057-424e-8fc5-ed9e016dc554
    internal-label: User
level_v2:
  - id: b5a62a22-46f7-4f0d-b151-3fc640bef588
    internal-label: Intermediate
  - id: e8ccd51f-da0d-4e3b-939b-e30d5ebb1ea5
    internal-label: Beginner
topic_v2:
  - id: cc72dcf1-72e1-48cc-b434-e7c27d62d67c
    internal-label: Accessibility
  - id: e0eb8757-182f-49f3-94a4-1587d16f5094
    internal-label: Personalization
---
# Get started with email design {#get-started-content-design}

>[!BEGINSHADEBOX]

**On this page:** Learn how to design your email content in the Email Designer, the key steps to build it from scratch, code, or imported HTML, and the best practices that keep your emails rendering well across clients.

>[!ENDSHADEBOX]

To access the Email Designer and start designing your email content, you must first [create an email](create-email.md) in a journey or a campaign.

Designing your content is the second step of the email workflow: you [create the email](create-email.md) in a journey or a campaign, design its content in the Email Designer, then [check and send it](create-email.md#check-and-send-your-email).

You can then use [!DNL Journey Optimizer] **email design capabilities** to import existing content or start building responsive emails from scratch. [Learn more](content-from-scratch.md)

The Email Designer also enables you to:

* Leverage **Adobe Experience Manager Assets Essentials** to enrich your emails, build and manage your own assets database. [Learn more](../integrations/assets.md)

* Find **Adobe Stock photos** to build your content and improve your email design. [Learn more](../integrations/stock.md)

* Enhance customers' experience by creating personalized and dynamic messages based on their profile attributes. Learn more about [personalization](../personalization/personalize.md) and [dynamic content](../personalization/get-started-dynamic-content.md).

➡️ [Discover this feature in video](#video)

## Email content model {#email-content-model}

An email in Adobe Journey Optimizer has a subject line, sender information, and body content. You can personalize supported content and use templates or fragments to help build and reuse it.

* **Subject line** — The text displayed as the email’s subject. A subject line is required and cannot contain line breaks.
* **Sender information** — The sender name and email address shown to recipients. These values come from the email configuration you select. You can override the sender name and the email prefix at the email action level. [Learn more](create-email.md#override-email-channel-configuration)
* **Body content** — The message recipients receive, including text, images, links, and other content you add in the Email Designer.
* **Personalization** — Dynamic values or content that adapt supported parts of the email for each recipient.
* **Templates and fragments** — Reusable starting designs and content blocks that help you create and maintain email content. They are optional authoring tools, not required elements of every email.

## Key steps to create email content {#key-steps}

Once you have created an email, you can start designing your email content.

1. From the journey or campaign configuration screen, go through the **[!UICONTROL Edit content]** screen to access the Email Designer. [Learn more](create-email.md#define-email-content)

    ![Edit email body button on the Edit content screen](assets/email_designer_edit_email_body.png)

1. On the Email Designer home page, choose how you want to design your email from the following options:

    * **Design your email from scratch** through the Email Designer's interface and leverage images from [Adobe Experience Manager Assets](../integrations/assets.md). Learn how to design your email content in [this section](content-from-scratch.md).

    * **Code or paste raw HTML** directly in the Email Designer. Learn how to code your own content in [this section](code-content.md).
    
        >[!NOTE]
        >
        >In a campaign, you can also select the **[!UICONTROL Code Editor]** button from the **[!UICONTROL Edit content]** screen. [Learn more](create-email.md#define-email-content)

    * **Import existing HTML content** from a file or a .zip folder. Learn how to import an email content in [this section](existing-content.md).

    * **Convert image designs to HTML templates** using the AI-powered image to HTML converter. Learn how to transform static images into editable email templates in [this section](../content-management/image-to-html.md).

    * **Select an existing content** from a list of built-in or custom templates. Learn how to work with email templates in [this section](../email/use-email-templates.md).

    ![Create your email screen with design options and sample templates](assets/email_designer_create_options.png)

1. Once your email content has been defined and personalized, you can verify your email content with **automated content checks** to catch HTML and CSS issues — such as unsupported tags, empty divs, and size limit violations — directly in the authoring panel, before sending. [Learn more](content-check.md)

    >[!NOTE]
    >
    >The system also checks for key settings as you design and displays alerts for warnings (recommendations and best practices) and errors (blocking issues that prevent testing or activation). [Learn more about email alerts](create-email.md#check-email-alerts)

    ![Content check pane in the Email Designer with issues](assets/content-check.png)

1. You can also validate your content quality to identify potential issues with readability, content cohesiveness, and effectiveness. [Learn more about content quality validation](../content-management/brands-score.md#validate-quality)

    ![Content quality pane with the alignment score in the Email Designer](../content-management/assets/brand-score-7.png)

1. Finally, you can export your content for validation or for later use. Click **[!UICONTROL Export HTML]** to save on your computer a zip file which will include your HTML and assets.

   ![Export HTML option in the More menu of the Email Designer](assets/email_designer_export.png)

Once your content is ready, [check and send your email](create-email.md#check-and-send-your-email).

>[!BEGINSHADEBOX]

![Coworker icon](../start/assets/coworker-icon.png){width="20"} **Ask Coworker** - If you have access to Coworker, you can also generate email content for your journeys, then edit it in the Email Designer, with the **Channel Content Create** skill.

Try this prompt: *Generate email content for my welcome journey. Create a welcome email for new customers with a friendly tone and include a 10% discount offer.*

[Explore Coworker skills for journeys](../building-journeys/journeys-coworker-skills.md#channel-content-create)

>[!ENDSHADEBOX]

## Email design best practices {#best-practices}

When sending emails, it is important to consider that recipients may forward them, which can sometimes cause issues with the email's rendering. This is particularly true when using CSS classes that may not be supported by the email provider used for forwarding, for example, if you are using the "is-desktop-hidden" CSS class to hide an image on mobile devices.

To minimize these rendering issues, we recommend keeping your email design structure as simple as possible. Try to use a single design that works well for both desktop and mobile devices, and avoid using complex CSS classes or other design elements that may not be fully supported by all email clients.

>[!NOTE]
>
>The same applies when emails are opened in Gmail or Outlook via a mobile web browser, where CSS handling differs significantly from native apps — simple, table-based layouts with fully inlined styles are the safest choice. [Learn more](#mobile-web-limitations)

By following these best practices, you can help ensure that your emails are consistently rendered correctly, regardless of how they are viewed or forwarded by recipients.

Refer to the table below for best practices for email design:

| Recommended|Use with care|Not recommended|
|-|-|-|
| <ul><li><b>Static, table-based layouts</b> for structure</li> <li><b>HTML tables and nested tables</b> for layout consistency</li> <li><b>Template widths</b> between 600px and 800px </li> <li><b>Simple, inline CSS</b> for styling </li> <li><b>Web-safe fonts</b> for universal compatibility</li></ul>| <ul><li><b>Background images</b> may not appear on certain email platforms.</li><li><b>Custom web fonts</b> lack universal support.</li><li><b>Wide layouts</b> can display poorly on smaller screens.</li><li><b>Image maps</b> offer limited functionality.</li><li><b>Embedded CSS</b> is sometimes removed during email delivery.</li></ul>| <ul><li><b>JavaScript</b> is generally unsupported in email environments.</li> <li> <b>`<iframe>`</b> tags are blocked on most platforms. </li> <li><b>Flash</b> is outdated and no longer supported.</li> <li><b>Embedded audio</b> often fails to play.</li> <li><b>Embedded video</b> is incompatible with many email platforms.</li> <li> <b>Forms</b> do not work within emails.</li> <li> `<div>` layering can lead to rendering issues.</li></ul>|

>[!NOTE]
>
>The [European accessibility act](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A32019L0882){target="_blank"} states that all digital communications should be accessible. In addition to the email design best practices listed in this section, make sure you also follow the guidelines listed on [this page](accessible-content.md) specific to building accessible content with the Email Designer.

## Specific guardrails and limitations {#email-guardrails}

Even well-structured emails can render differently depending on the client or environment where they are opened. The sections below document known limitations and client-specific behaviors to keep in mind when designing your emails.

For guardrails specific to an Email Designer feature, refer to:

* [Advanced HTML editor](email-expert-mode.md#guardrails)
* [Dark mode](dark-mode.md#guardrails)
* [Enhanced email authoring experience](apply-email-themes.md#themes-guardrails)
* [Custom CSS with imported content](custom-css.md#guardrails-imported-content)

### Mobile web browser limitations {#mobile-web-limitations}

Email rendering may differ when recipients open Gmail or Outlook **via a mobile web browser** (e.g., Chrome on a phone), rather than using a native mobile app or desktop client. This is a known limitation of mobile webmail environments and is not specific to Journey Optimizer.

This rendering difference stems from how webmail clients behave inside a mobile browser. The browser renders the full desktop webmail UI first, placing the email two layers deep — beyond the reach of any responsive CSS or media queries. Gmail Web additionally strips CSS `<style>` blocks and wraps email content in its own `<div>`, which can override your styles and create alignment conflicts.

Typical symptoms include text alignment shifting (left-aligned text appearing centered), extra white separator lines between content sections, and an overall layout that differs from the template design.

These issues only occur in Gmail Web and Outlook Web when accessed via a mobile browser. Outlook and Gmail native mobile apps, as well as all desktop clients, are not affected.

>[!TIP]
>
>To minimize the impact:
>
>* Use simple table-based layouts with fully inlined CSS.
>
>* Avoid relying on media queries or `<style>` blocks for critical layout properties such as text alignment.

### Outlook rendering considerations {#outlook-tips}

Outlook has a number of rendering quirks that can affect your email layout if not accounted for during design. To help ensure your emails render correctly in Outlook, follow these best practices:

* Use even numbers for padding, font sizes, and widths. Outlook converts pixels to points internally, which can introduce uneven spacing and unwanted white lines when odd numbers are used.
* Set table widths in pixels, not percentages. Percentage-based widths can break the layout in Outlook. Apply width values directly in the style attribute of each table.
* Always set image widths using the `width` attribute. Outlook ignores CSS `width` and `height` properties on images and falls back to the file's native dimensions if no HTML attribute is present.
* Set the width of images with personalized URLs yourself, in the image properties. The Email Designer cannot measure an image that is resolved only at send time, so Outlook for Windows can display it much smaller than intended. To avoid repeating this step, save the image in a [visual fragment](use-visual-fragments.md).
* Include Alt text on all images. This prevents display and security issues when images are blocked.
* Apply borders to table cells, not to the table element itself. If a border is not rendering as expected, move it from the `<table>` to the `<td>`.
* Avoid rounded corners. CSS `border-radius` is not reliably supported in Outlook — square corners are the safe default.
* Test with the default components before you add custom code. A generic selector in a custom style tag, such as `p` with `margin: 0 !important`, can make Outlook render the email incorrectly, for example by showing mobile-only content. Custom components can also give inconsistent Outlook output.

For dark mode design considerations, including how to use media queries and Outlook.com-specific image swap techniques, refer to [this page](dark-mode.md).

### Browser extensions {#browser-extensions}

Browser extensions that modify web pages, such as Grammarly or WalkMe, can inject HTML, CSS, or JavaScript into the Email Designer. That content can be saved with the email and appear in the delivered message as duplicated content, invisible elements, or unexpected spacing. Author emails in a browser profile without such extensions, or disable them for experience.adobe.com.

## How-to videos {#video}

Learn how to create email content with the message editor.

>[!VIDEO](https://video.tv.adobe.com/v/334150?quality=12)

Learn how to configure content experiments to A/B test and explore which email content best drives your business objectives.

>[!VIDEO](https://video.tv.adobe.com/v/3419893)

{{$include /help/_includes/do-not-localize/email/ai-augmented-get-started-email-design.md}}
