---
title: Get started with an In-app messaging
description: Learn how to send an In-app notifications with Journey Optimizer
feature: In App
topic: Content Management
role: User
level: Beginner
keywords: in-app, message, creation, start
exl-id: 51562843-7b50-4eb5-bf79-5ce03f7549cb
TQID: 'https://experienceleague.adobe.com/b139LQsPe3HwKe1O5cyBx4Nj4jpW3GXCFIVIWTAIlbg'
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: d0a62d3c-b79e-47e4-929e-40ef3cffa037
    internal-label: Communication channels
  - id: a984631b-2bae-4860-9b15-69c41a799dcb
    internal-label: APIs and SDKs
  - id: bb359667-ec7d-4d4b-8663-5850fc219d32
    internal-label: Administration
subfeature_v2:
  - id: e30b0a1a-b594-47b8-af94-1e3a2be6df11
    internal-label: Get started
  - id: cc5c44e2-54a1-4927-b794-442cd87d8f74
    internal-label: In App channel
  - id: c96d2aa5-76a2-443d-8d23-5de95577c909
    internal-label: Mobile SDK
role_v2:
  - id: b69b2659-1057-424e-8fc5-ed9e016dc554
    internal-label: User
level_v2:
  - id: e8ccd51f-da0d-4e3b-939b-e30d5ebb1ea5
    internal-label: Beginner
topic_v2:
  - id: aa2f3246-cb95-4b30-8899-fdf7d73550cc
    internal-label: Reporting
---
# Get started with In-app channel {#gs-in-app}

>[!BEGINSHADEBOX]

**On this page:** Get started with the In-app messaging channel in Adobe Journey Optimizer to engage app users with notifications that promote features, offers, and onboarding.

>[!ENDSHADEBOX]

In-app messages are notifications that can be sent to users within your app, guiding them to specific points of interest. These notifications can be used for different purposes, such as promoting new features, presenting special offers, or facilitating user onboarding. By leveraging In-app messages, you can effectively engage with your audience and steer them towards important aspects of your application.

In-app messages are temporary overlays, such as modals or banners, that display on top of the current screen when a trigger fires. They differ from [content cards](../../rp_landing_pages/content-card-landing-page.md), which are persistent messages displayed inline in your app, for example in a feed or inbox, until the user dismisses them or your delivery rules hide them.

In-app messages are available in journeys and in action campaigns (Marketing) only. For the full list of channels by journey and campaign type, refer to [Channels in journeys & campaigns](../channels/gs-channels.md#channels).

Use Journey Optimizer to create In-app notifications, and configure experience options, including the message layout and display, text, and button options.   

</br>

<table style="table-layout:fixed"><tr style="border: 0;">
<td>
<a href="inapp-configuration.md">
<img alt="Configure the In-app channel" src="../assets/do-not-localize/inapp-config.jpg">
</a>
<div>
<a href="inapp-configuration.md"><strong>Configure the In-app channel</strong></a>
</div>
<p>
</td>
<td>
<a href="create-in-app.md">
<img alt="Create an In-app message" src="../assets/do-not-localize/inapp-create.jpeg">
</a>
<div><a href="create-in-app.md"><strong>Create an In-app message</strong></a>
</div>
<p>
</td>
<td>
<a href="design-in-app.md">
<img alt="Design your In-app content" src="../assets/do-not-localize/inapp-design.jpg">
</a>
<div>
<a href="design-in-app.md"><strong>Design your In-app content</strong></a>
</div>
<p></td>
<td>
<a href="../reports/campaign-global-report-cja-inapp.md">
<img alt="Access In-app reports" src="../assets/do-not-localize/inapp-report.jpg">
</a>
<div>
<a href="../reports/campaign-global-report-cja-inapp.md"><strong>Access In-app reports</strong></a>
</div>
<p>
</td>
</tr></table>

## Use cases

In-app messages work best when you want to guide or influence users while they are already engaged with your app, taking advantage of that moment of active attention.

| Benefit | Why | Example use cases |
| --- | --- | --- |
| High user engagement | Reaches users while they are actively in an app session | Feature announcements, onboarding tips |
| Contextually relevant triggers | Can be triggered based on in-app behavior or location | Highlighting a feature right after a user visits a related screen |
| Real-time delivery | No dependency on push tokens or external delivery services | Time-sensitive prompts shown during the current session |
| No dependency on external channels | Works entirely within the app, independent of opt-in status for other channels | Reaching users who have opted out of push notifications |
| Better conversion potential | Delivered at a moment of active attention, increasing response rates | Upsell or cross-sell offers, survey prompts |
| Customization & segmentation | Layout, text, and buttons can be tailored to specific audiences | Personalized onboarding flows for different user segments |
| Non-intrusive design | Can be designed to complement rather than interrupt the user experience | Banners or modals that align with the app's UI |

## When not to use

In-app messages depend on an active session, so they are not suited to every scenario. Consider another channel in the following situations:

* The user is not actively using the app, since the message will never be displayed
* The message is a critical or time-sensitive issue that requires reaching users outside the app, such as an outage or security alert
* The communication is regulatory or legal and requires a read confirmation that in-app messages cannot provide
* The goal is account reactivation or a win-back campaign for inactive users who are unlikely to open the app
* The message is a high-volume transactional update, such as an order confirmation, that is better suited to email or mobile message
* Overuse could lead to banner blindness, where users start ignoring messages that appear too often
* Users may be offline or without app connectivity when the message is meant to be delivered
* You want to target a custom upload (CSV) audience, which is not supported for in-app messages. [Learn more](../audience/target-audiences.md#guardrails)



## Additional resources

* **[Create in-app messages](create-in-app.md)** - Learn how to create and configure in-app messages for mobile applications.
* **[Configure in-app channel](inapp-configuration.md)** - Set up your in-app messaging channel with proper mobile app configurations.
* **[Design in-app content](design-in-app.md)** - Customize in-app message layouts, styles, buttons, and interactive elements.
* **[In-app for web](create-in-app-web.md)** - Discover how to create and deliver in-app messages for web applications.
* **[In-app channel tutorials](https://experienceleague.adobe.com/en/docs/journey-optimizer-learn/tutorials/channels/in-app-channel/in-app-messages-overview){target="_blank"}** - Explore step-by-step video tutorials on in-app messaging features and best practices.

{{$include /help/_includes/do-not-localize/in-app/ai-augmented-get-started-in-app.md}}
