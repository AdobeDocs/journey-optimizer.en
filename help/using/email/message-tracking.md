---
solution: Journey Optimizer
product: journey optimizer
title: Track your messages
description: Learn how to add links and track sent messages
feature: Email Design, Monitoring
topic: Content Management
role: User
level: Beginner, Intermediate
keywords: links, tracking, monitor, email
exl-id: 689e630a-00ca-4893-8bf5-6d1ec60c52e7
TQID: 'https://experienceleague.adobe.com/mY-h-cTs9mlZH5XJNS9Yv3pxGVoRn-pBTHAh8TlBi8I'
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: fe338112-e2ce-4876-8989-fc4d497613f1
    internal-label: Email
  - id: dc22c819-3f29-4e91-8b7d-5c6719831141
    internal-label: Content management
  - id: b49ca41f-eb7a-4f4b-abeb-a97c06fd0c04
    internal-label: Track and monitor
  - id: d998adac-2f81-400b-a669-d07bb196e4eb
    internal-label: Journeys
subfeature_v2:
  - id: d145add9-d5b9-481b-aa8a-e15e6bb7f813
    internal-label: Performance monitoring
  - id: ee5bb250-0884-4d71-86eb-d8489e8bcadd
    internal-label: Email design
  - id: 9bb4b199-a2fd-5580-9021-eafbab678ff5
    internal-label: Monitoring
role_v2:
  - id: b69b2659-1057-424e-8fc5-ed9e016dc554
    internal-label: User
level_v2:
  - id: b5a62a22-46f7-4f0d-b151-3fc640bef588
    internal-label: Intermediate
  - id: e8ccd51f-da0d-4e3b-939b-e30d5ebb1ea5
    internal-label: Beginner
topic_v2:
  - id: aa2f3246-cb95-4b30-8899-fdf7d73550cc
    internal-label: Reporting
  - id: beb7a3c1-66ab-4786-b879-7621375b3c40
    internal-label: Email marketing
  - id: cc72dcf1-72e1-48cc-b434-e7c27d62d67c
    internal-label: Accessibility
  - id: e0eb8757-182f-49f3-94a4-1587d16f5094
    internal-label: Personalization
  - id: f4e6943a-c91a-4134-a2c7-f4f20cfff2f0
    internal-label: Privacy
---
# Add links & track messages {#tracking}

>[!BEGINSHADEBOX]

**On this page:** Learn how to insert and manage links, add a mirror page, and enable open and click tracking to monitor recipient engagement with your emails.

>[!ENDSHADEBOX]

Use [!DNL Journey Optimizer] to add links to your content and track the messages sent in order to monitor the behavior of your recipients.

>[!NOTE]
>
>When links are included in your content, they expire **761 days** (about 25 months) after the journey or campaign is published or activated, not after the message is sent. Links to a mirror page expire after **90 days**. Once a link expires, it cannot be restored. [Learn more](#link-expiration-best-practices)

## Enable tracking {#enable-tracking}

You can enable tracking at the email message level by checking the **[!UICONTROL Email opens]** and/or **[!UICONTROL Click on email]** options when creating your message inside a journey or a campaign, as shown in the tabs below:

>[!BEGINTABS]

>[!TAB Enable tracking in a journey]

![Tracking options in the Email action pane of a journey](assets/message-tracking-journey.png)

>[!TAB Enable tracking in a campaign]

![Action tracking section in the campaign Action screen](assets/message-tracking-campaign.png)

>[!ENDTABS]

>[!NOTE]
>
>Both options are enabled by default.

When enabled, these options track the behavior of the recipients of your messages:

* The **[!UICONTROL Email opens]** metric checks how many messages have been opened.
* The **[!UICONTROL Click on email]** metric calculates the number of clicks on links in an email.

### Track across multiple emails {#track-across-multiple-emails}

A unique tracking identifier (urlID) is only generated when both the **URL** and the **label** are unique. Links that share the same URL and have the same effective label (including when the label is blank) reuse the same urlID, which means you cannot tell which link was clicked.

To track the same URL across multiple emails (or multiple times in one email), use a unique label for each similar URL; otherwise, [!DNL Journey Optimizer] will not be able to track which link was clicked. You can set distinct labels in the Email Designer or, for HTML, via the `data-label` attribute.

| URL | Tag | Label | urlID behavior |
| --- | --- | --- | --- |
| `https://www.example.com` | First | (blank) | Gets a urlID (e.g. A) |
| `https://www.example.com` | Second | (blank) | Reuses urlID A — cannot tell which link was clicked |
| `https://www.example.com` | Third | First Label | Gets a urlID (e.g. B) |
| `https://www.example.com` | Fourth | Second Label | Gets a urlID (e.g. C) |

## Insert links {#insert-links}

When [tracking is enabled](#enable-tracking), all links included in the message content are tracked.

>[!NOTE]
>
>Links from fragments used in an email are also tracked. [Learn more on fragments](../content-management/fragments.md)

To insert links into your email content, follow the steps below:

1. Select an element (text or image) and click **[!UICONTROL Insert link]** from the contextual toolbar.

    ![Insert link popup on a button in the Email Designer](assets/message-tracking-insert-link.png)

1. Choose the type of link you want to create:

    * Select **[!UICONTROL External link]** to insert a link to an external URL.

    * Select **[!UICONTROL Landing page]** to insert a link to a landing page. [Learn more](../landing-pages/create-lp.md)

    * Select **[!UICONTROL One click Opt-out]** to insert a link to enable users to quickly unsubscribe from your communications without the need to confirm opting out. [Learn more](email-opt-out.md#one-click-opt-out).

    * Select **[!UICONTROL External Opt-in/Subscription]** to insert a link to accept receiving communications from your brand.

    * Select **[!UICONTROL External Opt-out/Unsubscription]** to insert a link to unsubscribe from receiving communications from your brand. Learn more about opt-out management in [this section](email-opt-out.md#email-opt-out).

    * Select **[!UICONTROL Mirror page]** to add a link to the email mirror page. [Learn more](#mirror-page)

    * Select **[!UICONTROL Deeplink]** to insert a link to a mobile app. This ensures users are taken directly to the right in-app content instead of being redirected to browsers or app stores, preserving context and engagement. [Learn more](deeplinks.md)

        >[!IMPORTANT]
        >
        >Before using deep linking, make sure you have completed the corresponding [configuration steps](deeplinks.md#configuration) in Journey Optimizer and implemented [deep link handling](deeplinks.md#mobile-implementation) in your mobile app. If you have not done so, the deep link will not direct users to the intended in-app content.
        >
        >Also, make sure [link tracking is enabled](#enable-tracking) for your message so that the URL is rewritten through Adobe systems.

1. Enter the desired URL in the corresponding field, or select a landing page, and define the link settings and styles. [Learn more](#adjust-links)

    For interpreting URLs, [!DNL Journey Optimizer] complies with the URI syntax ([RFC 3986 standard](https://datatracker.ietf.org/doc/html/rfc3986){target="_blank"}), which disables some special international characters in URLs. When trying to send the proof or email, if you are returned an error involving a URL added to your content, URL encode the string as a workaround. For example, if a URL path contains an apostrophe (`'`), use `%27` instead (e.g., `https://example.com/nature%27s-miracle` instead of `https://example.com/nature's-miracle`).
    
    >[!CAUTION]
    >
    >When tracked links or appended URL tracking parameters are used, leaving unsupported characters unencoded may lead to incorrect downstream URL handling after redirect. Encode any unsupported characters to help preserve the full destination URL.

    If a link in the HTML is malformed, tracking cannot be added to it. Correct the link in the HTML and save again.

    >[!NOTE]
    >
    >Tracking cannot be added to an `href` inside an MSO or VML conditional comment, for example on a `v:roundrect` element. In custom code, place the `<a href>` outside the conditional comment so that it wraps both branches.

1. You can personalize your links. [Learn more](url-personalization.md)

1. Save your changes.

1. Once the link is created, you can still modify it from the **[!UICONTROL Settings]** and **[!UICONTROL Styles]** panes on the right.

    ![Link settings in the Settings pane of a button in the Email Designer](assets/message-tracking-link-settings.png)

>[!NOTE]
>
>Marketing-type email messages must include an [opt-out link](../privacy/opt-out.md#opt-out-decision-management), which is not required for transactional messages. The message category (**[!UICONTROL Marketing]** or **[!UICONTROL Transactional]**) is defined in the [channel configuration](email-settings.md#email-type) when creating the message.

The retention period for a link starts when the journey or campaign is published, not when the message is sent. See the note at the top of this page.

>[!CAUTION]
>
>When both the **label** and **URL** of a button are made editable in a [customizable fragment](../content-management/customizable-fragments.md), tracking reports show the URL instead of the button label.

### Best practices for link expiration {#link-expiration-best-practices}

The expiration delay starts at publication, for both journeys and campaigns. Follow these guidelines to keep your links working:

* Publish or activate your journey or campaign close to the time you start sending. The longer you wait between publication and sending, the less time the links have left. A message sent late in the 761-day period contains links that stop working shortly after delivery.
* For long-running journeys and recurring campaigns, republish before the 761-day delay elapses so that messages sent afterwards contain newly registered links.
* Do not rely on links in messages that were already delivered. Their links keep their original expiration date, even if you republish.

## Link to a mirror page {#mirror-page}

The mirror page is an online version of your email. Adding a link to the mirror page is an email marketing good practice. Users can browse to the mirror page of an email, for example if they are experiencing rendering issues or broken images when trying to view it in their inbox. It is also recommended to provide an online version for accessibility reasons, or to encourage social sharing.

The mirror page generated by Adobe Journey Optimizer contains all personalization data.

To add a link to a mirror page in your email, [insert a link](#insert-links) and select **[!UICONTROL Mirror page]** as the type of link.

![Mirror page link type selected for a button in the Email Designer](assets/message-tracking-mirror-page.png)

The mirror page is automatically created. Once the email is sent, when the recipients click the mirror page link, the content of the email is displayed in their default web browser.

The retention period for a mirror page is **90 days**. After that delay, the mirror page is no longer available.

The mirror page URL is not currently available as a documented field in an Adobe Experience Platform dataset, and [!DNL Journey Optimizer] does not provide a public API to retrieve it using a delivery ID, message ID, message execution ID, or recipient identity. If you need to review or retain the content sent to a recipient, use [Message export](../configuration/message-export.md) or [BCC archiving](../configuration/archiving-support.md#enable-bcc) instead.

>[!CAUTION]
>
>* Mirror page links are auto-generated and cannot be edited. They contain all the encrypted personalized data that is required to render the original email. As a result, using personalized attributes with large values may generate lengthy mirror page URLs, which can prevent the link from working in web browsers that have a maximum URLs length.
>
>* When creating emails that rely heavily on runtime personalization (e.g., `#each` loops, nested objects, large payload data), mirror page URLs can become excessively large, particularly in API-triggered campaigns that use extensive contextual data from payloads. This can cause HTTP errors (404, 422, 502) in browsers or mail clients. Adobe recommends limiting the breadth and depth of dynamic fields, reducing reliance on complex fragments, and flattening personalization structures to prevent link failures.
>
>* In Outlook desktop, a long mirror page link can be truncated and stop working. The link works from Outlook on the web. To shorten the link, reduce the number of personalized attributes used in the email.
>
>* In the [proof](../content-management/proofs.md) sent to the test profiles, including proofs sent from journey [Simulation](../building-journeys/simulate-journey.md), the link to the mirror page is not active. It is only active in the final messages.

### Decisioning in mirror pages {#decisioning-mirror-page}

You can use [!DNL Decisioning] to personalize and optimize your email content, leveraging Priority Scores, Formulas, or AI Models to display the most relevant offers and content to each recipient. These [!DNL Decisioning] attributes are also rendered in mirror pages, including when the mirror page is inserted into a [visual fragment](../content-management/fragments.md), provided the mirror page is added before the fragment is published.

>[!CAUTION]
>
>If you add a mirror page to an already published visual fragment, you must republish the campaigns or journeys that use it for the [!DNL Decisioning] attributes to display when the link is clicked.

## Customize link appearance and target {#adjust-links}

You can make adjustments to your links such as underlining them, changing their color, or selecting their target. These changes are set in the **[!UICONTROL Settings]** and **[!UICONTROL Styles]** panes on the right section of the content editor.

### Target {#link-target}

The **target** attribute is used to control where a linked page will open. Adding a target attribute in an anchor tag can specify if the link should open in a new tab, the same tab, or a different frame.

To define the target of a link, follow these steps:

1. In a **[!UICONTROL Text]** component where a link is inserted, select your link.

1. From the **[!UICONTROL Settings]** tab, select where the link opens in the **[!UICONTROL Target]** drop-down. Possible values are listed below:

    * **[!UICONTROL None]**: opens the link in the same frame as it was clicked (default).
    * **[!UICONTROL Blank]**: opens the link in a new window or tab.
    * **[!UICONTROL Self]**: opens the link in the same frame as it was clicked.
    * **[!UICONTROL Parent]**: opens the link in the parent frame.
    * **[!UICONTROL Top]**: opens the link in the full body of the window.

   ![Target options list in the link settings of the Email Designer](assets/link_2.png)

1. Save your changes.


### Underline link {#link-underline}

Check the **[!UICONTROL Underline link]** option to underline the label of your link.

![Underline link option in the link settings of a text component](assets/link_1.png)

### Link color {#link-color}

To change the color of your link, click on **[!UICONTROL Link color]** from the **[!UICONTROL Styles]** tab.

![Link color option in the Styles tab of a text component](assets/link_3.png)


## Manage tracking {#manage-tracking}

The [Email Designer](content-from-scratch.md) allows you to manage the tracked URLs, such as editing the tracking type for each link.

1. Click the **[!UICONTROL Links]** icon from the left pane to display the list of all the URLs of your content that will be tracked.

    This list enables you to have a centralized view and to locate each URL in the email content.

1. To edit a link, click the corresponding pencil icon.

1. You can modify the **[!UICONTROL Tracking Type]** if needed:

   ![Tracking Type settings for a link in the Links pane](assets/message-tracking-edit-a-link.png)

    For each tracked URL, you can set the tracking mode to one of these values:

    * **[!UICONTROL Tracked]**: Activates tracking on this URL.
    * **[!UICONTROL Opt out]**: Considers this URL as an opt-out or unsubscription URL.
    * **[!UICONTROL Mirror page]**: Considers this URL as a mirror page URL.
    * **[!UICONTROL Never]**: Never activates tracking of this URL. 

Reporting on openings and clicks is available in the [Live report](../reports/live-report.md) and in the [Customer Journey Analytics report](../reports/report-gs-cja.md).

## Personalize URL tracking {#url-tracking}

For detailed guidance on URL personalization (including how to personalize URL tracking parameters and how to personalize a complete/base URL), refer to [URL personalization](url-personalization.md).

{{$include /help/_includes/do-not-localize/email/ai-augmented-message-tracking.md}}
