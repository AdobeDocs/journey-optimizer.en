---
solution: Journey Optimizer
product: journey optimizer
title: Create an email
description: Learn how to create an email in Journey Optimizer
feature: Email
topic: Content Management
role: User
level: Beginner
keywords: create, email, start, journey, campaign
exl-id: c77dc420-a375-4376-ad86-ac740e214c3c
TQID: https://experienceleague.adobe.com/EM2msybn-3qaRJz113oIwMOU4Aj9h3BiDeLnl4vpO-Q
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
subfeature_v2:
  - id: fae48155-b23f-40d2-a252-a25bce350b4d
    internal-label: Email configuration
  - id: ee5bb250-0884-4d71-86eb-d8489e8bcadd
    internal-label: Email design
  - id: f8d2e9f0-69c9-40cd-890f-71336c8dfff7
    internal-label: Preview
role_v2:
  - id: b69b2659-1057-424e-8fc5-ed9e016dc554
    internal-label: User
level_v2:
  - id: e8ccd51f-da0d-4e3b-939b-e30d5ebb1ea5
    internal-label: Beginner
topic_v2:
  - id: cdd65e7e-8839-44a2-bc21-0e03623b5dd1
    internal-label: Optimization
  - id: e0eb8757-182f-49f3-94a4-1587d16f5094
    internal-label: Personalization
  - id: f4e6943a-c91a-4134-a2c7-f4f20cfff2f0
    internal-label: Privacy
---
# Create an email {#create-email}

>[!BEGINSHADEBOX]

**On this page:** Learn how to add an email action to a journey or campaign in Adobe Journey Optimizer, define its subject and content, check alerts, and preview before sending.

>[!ENDSHADEBOX]

>[!CONTEXTUALHELP]
>id="ajo_message_email"
>title="Email creation"
>abstract="Define your email subject line, and open the Email Designer to create the content of the email."
>additional-url="https://experienceleague.adobe.com/en/courses/ajo-ai-powered-on-brand-content-creation-for-marketers" text="Take the AI content course"


## How it works {#how-it-works}

You create an email by adding an **[!UICONTROL Email]** action to a [journey](../building-journeys/journey-gs.md) or a [campaign](../campaigns/create-campaign.md). You then define the email content, which includes the subject line, the sender information, and the email body. While you work, alerts tell you which settings are missing. Once all error alerts are resolved, you can test the email and activate the journey or campaign to send the message.

## Constraints and limitations {#constraints}

* The subject line is mandatory and must not include line breaks.
* You must resolve all error alerts to test or activate the journey or campaign. [Learn more about alerts](#check-email-alerts)
* The email uses a channel configuration. If that configuration is deleted after you create the message, select another one in the message properties.
* For optimal delivery, the size of your email should not exceed 100KB. [Learn how to optimize the HTML size](#optimize-html-size)
* Marketing emails must include an opt-out link, which is not required for transactional messages. [Learn more about opt-out](email-opt-out.md)

## Add an email action {#email-action}

>[!CONTEXTUALHELP]
>id="ajo_journey_action_email"
>title="Email action"
>abstract="An email channel action sends an email to profiles when they reach this step of the journey. The label identifies the activity in the journey canvas, and the action references an email configuration that defines the content delivered. The **Optimization** section can include content experiments or targeting rules, the **Multilingual** section can deliver content in multiple languages, and the **Timeout or error** section can define an alternative path if the action fails."
>additional-url="https://experienceleague.adobe.com/en/docs/journey-optimizer/using/orchestrate-journeys/about-journey-building/journey-action#add-action" text="Get started with channel actions"

To create an email in [!DNL Journey Optimizer], add an **[!UICONTROL Email]** action to a journey or a campaign. Then follow the steps below, according to your case.

>[!BEGINTABS]

>[!TAB Add an email to a journey]

To add an email message to a journey, follow these steps:

1. Open your journey, then drag and drop an **[!UICONTROL Action]** activity from the **[!UICONTROL Actions]** section of the palette. Learn more about the [Action activity](../building-journeys/journey-action.md).

    >[!IMPORTANT]
    >
    >Legacy native channel activities (Email, Push, Mobile message, In-app, Web, Code-based experience, and Content Card) are deprecated as of the March 2026 release. Existing journeys using these activities continue to work without any changes—no migration is required.

1. Select **[!UICONTROL Email]** as the action type.

    ![Action activity in the palette and the Actions: Email pane of a journey](assets/email_journey.png)

1. Enter a **[!UICONTROL Label]** to identify your action in the journey canvas.

1. Click the **[!UICONTROL Configure action]** button.

1. You are directed to the **[!UICONTROL Actions]** tab. From there, select or create the email configuration to use. [Learn more](email-settings.md)

    ![Email configuration field in the Actions tab of the email action](assets/email-action-config.png)

1. Additionally:

    * You can apply capping rules to your Action activity with the Email channel selected by selecting a rule set in the **[!UICONTROL Business rules]** drop-down list. [Learn more](../conflict-prioritization/channel-capping.md)

    * You can use the **[!DNL Send time optimization]** option to predict the best time to send the message to maximize engagement based on historical open and click rates. [Learn how](../building-journeys/send-time-optimization.md)

1. Select the **[!UICONTROL Edit content]** button and create your content as desired using the Email Designer. [Learn more](#define-email-content)

1. Go back to the journey canvas. If necessary, complete your journey flow by dragging and dropping additional actions or events. [Learn more](../building-journeys/about-journey-activities.md)

For more information on how to create, configure and publish a journey, refer to [this page](../building-journeys/journey-gs.md).

>[!TAB Add an email to a campaign]

To create a campaign that sends an email message, follow these steps:

1. [Create a campaign](../campaigns/create-campaign.md), and select **[!UICONTROL Email]** as your action.

    ![Create campaign screen with the Email action selected](assets/email_campaign.png)

1. Complete the steps to create an email campaign, such as the campaign properties, [audience](../audience/about-audiences.md), and [schedule](../campaigns/campaign-schedule.md).

1. Select the **[!UICONTROL Email]** action.

1. Select or create the email configuration. [Learn more](email-settings.md)

    ![Campaign page with the Email configuration field in the Action section](assets/email_campaign_steps.png)

<!--
From the **[!UICONTROL Action]** section, specify if you want to track how your recipients react to your delivery: you can track email opens, and/or clicks on links and buttons in your email.

![](assets/email_campaign_tracking.png)
-->
For more information on how to create, configure and activate a campaign, refer to [this page](../campaigns/get-started-with-campaigns.md).

>[!ENDTABS]

### Override email channel configuration {#override-email-channel-configuration}

When building your email campaign or journey, you can override specific values inherited from the selected channel configuration directly at the action level.

This enables you to **change only specific fields** in your settings without creating a new channel configuration, allowing for targeted adjustments while maintaining the overall setup.

For more precise control, you can also [personalize](../personalization/personalization-build-expressions.md) these override fields **using contextual data**, in addition to profile attributes and helper functions.

>[!NOTE]
>
>As opposed to channel configuration which is defined at setup time, the email action runs in a journey or campaign execution context where contextual attributes are available.

After selecting the email configuration, enable **[!UICONTROL Override email channel configuration]**.

![Email action with Override email channel configuration toggle enabled](../campaigns/assets/create-campaign-action-override.png){width=80%}

You can override:

* Email header fields: **[!UICONTROL From name]**, **[!UICONTROL From email prefix]**, **[!UICONTROL Reply to name]**, and **[!UICONTROL Reply to email]**. Overriding these fields allows sender details to reflect information such as the relevant advisor, location, or branch for each recipient, rather than routing all sends through a single corporate address. [Learn more on header parameters](header-parameters.md)

  ![Email header override fields including From and Reply-to parameters](../campaigns/assets/create-campaign-action-override-header.png){width=70%}

  For example, a customer visits one of your stores, discusses selected items with a relationship manager, and shares their email address. A few days later, you can send a personalized follow-up email and override the sender name and email address so the message appears to come from that same relationship manager, creating a more consistent and relevant experience.

* Execution address: **[!UICONTROL Delivery address]**. When several email addresses are available for a given profile, [!DNL Journey Optimizer] uses the execution field set in the [general settings](../configuration/primary-email-addresses.md) or in the [channel configuration](email-settings.md#execution-address) to determine which email address to use from the profile service in priority. In some cases, you may want to override the delivery address set globally and define a different value at the action level.

  ![Execution address override field in the email action](../campaigns/assets/create-campaign-action-override-exec-address.png){width=70%}

* List-unsubscribe values: **[!UICONTROL Mailto (unsubscribe)]** and **[!UICONTROL One-click unsubscribe URL]**. The one-click [List unsubscribe](list-unsubscribe.md) URL is an unsubscribe link or button displayed next to the email sender information and lets recipients instantly opt out of your mailing lists with a single click. Here you can replace the unsubscribe address and one-click unsubscribe URL set at the channel configuration level.

  ![List unsubscribe override fields in the email action](../campaigns/assets/create-campaign-action-override-list.png){width=70%}

The configured value displays under each override field. To keep the configured value for a setting, leave that field empty.

>[!CAUTION]
>
>For API-triggered campaigns, as the context is generated from the API payload at runtime, contextual attributes are not available in the personalization editor when defining the email action, so they must be entered manually. The expression path must match the API payload structure exactly as no check is performed by [!DNL Journey Optimizer]. [Learn more on contextual data syntax](../campaigns/api-triggered-campaign-content.md#contextual)

## Define your email content {#define-email-content}

<!-- update the quarry component with right ID value-->

>[!CONTEXTUALHELP]
>id="test_id"
>title="Configure email content"
>abstract="Create the content of your email. Define its subject, then leverage the Email Designer to build and personalize the body of the email."

After adding the email action to your journey or campaign, you need to define the email content including the subject line, sender information, and email body using the Email Designer. For an overview of the parts of an email, see [Email content model](get-started-email-design.md#email-content-model). Follow these steps:

1. From the journey or campaign configuration screen, click the **[!UICONTROL Edit content]** button to configure the email content. [Learn more](get-started-email-design.md)

    ![Edit content button of the Email action in a campaign](assets/email_campaign_edit_content.png)

1. Toggle **[!UICONTROL Enable decisioning]** if you want to add decision policies in your email. 

   Decision policies are containers for your offers that leverage the Decisioning engine to dynamically return the best content to deliver for each audience member. [Learn how to add a decision policy in an email](../experience-decisioning/create-decision.md#create-decision)

    ![Enable decisioning toggle on the email content screen of a campaign](assets/../../experience-decisioning/assets/decision-policy-enable.png)

1. In the **[!UICONTROL Header]** section, check the **[!UICONTROL From name]**, **[!UICONTROL From email]** and **[!UICONTROL BCC]** fields. They are configured in the email configuration that you selected. [Learn more](email-settings.md) <!--check if same for journey-->

    ![Header section of the email content screen in a campaign](assets/email_designer_edit_content_header.png)

1. Add a subject line for your message. To configure and personalize the subject line with the personalization editor, click the **[!UICONTROL Open personalization dialog]** icon. [Learn more](../personalization/personalization-build-expressions.md)

    >[!NOTE]
    >
    >The subject line is mandatory. It must not include line breaks.
   
1. Click the **[!UICONTROL Edit email body]** button to access the Email Designer and  start building your content. [Learn more](get-started-email-design.md)

    ![Edit email body button in the Body section of the email content screen](assets/email_designer_edit_email_body.png)

1. If you are in a campaign, you can also click the **[!UICONTROL Code Editor]** button to code your own content in plain HTML using the pop-up window that displays.

    ![Pop-up window to code your own HTML content of the email](assets/email_designer_edit_code_editor.png)

    >[!NOTE]
    >
    >If you already created or imported content through the Email Designer, this content will display in HTML.

1. If needed, enable the **[!UICONTROL Optimize HTML size]** option to reduce the size of your email HTML during the publishing process. [Learn more](#optimize-html-size)
    
## Check alerts {#check-email-alerts}

As you are designing your messages, alerts are displayed in the interface (on top right of the screen) when key settings are missing.

![Error and warning details dialog opened from the Alerts button](assets/email_journey_alerts_details.png)

>[!NOTE]
>
>If you do not see this button, no alert has been detected.

The settings and elements checked by the system are listed below. You will also find information on how to adapt your configuration to resolve the corresponding issues.

Two types of alerts can happen:

* **Warnings** refer to recommendations and best practices, such as:

    * **[!UICONTROL The opt-out link is not present in the email body]**: adding an unsubscription link into your email body is a best practice. Learn how to configure it in [this section](../privacy/opt-out.md#opt-out-decision-management).

        >[!NOTE]
        >
        >Marketing-type email messages must include an opt-out link, which is not required for transactional messages. The message category (**[!UICONTROL Marketing]** or **[!UICONTROL Transactional]**) is defined at the [channel configuration](email-settings.md#email-type) level and when [creating the message](#create-email-journey-campaign) from a journey or a campaign.

    * **[!UICONTROL Text version of HTML is empty]**: do not forget to define a text version of your email body, as it will be used when HTML content cannot be displayed. Learn how to create the text version in [this section](text-version-email.md).

    * **[!UICONTROL Empty link is present in email body]**: check that all the links in your email are correct. Learn how to manage content and links in [this section](content-from-scratch.md).

    * **[!UICONTROL Email size has exceeded the limit of 100KB]**: for optimal delivery, make sure the size of your email does not exceed 100KB. To reduce the HTML size, use the **[!UICONTROL Optimize HTML size]** option. [Learn more](#optimize-html-size)

* **Errors** prevent you from testing or activating the journey/campaign as long as they are not resolved, such as:

    * **[!UICONTROL The subject line is missing]**: email subject line is mandatory. Learn how to define and personalize it in [this section](create-email.md).

    <!--HTML is empty when Amp HTML is present-->

    * **[!UICONTROL The email version of the message is empty]**: this error is displayed when the email content has not been configured. Learn how to design email content in [this section](get-started-email-design.md).

    * **[!UICONTROL configuration doesn't exist]**: you cannot use your message if the configuration you have selected is deleted after the message creation. If this error occurs, select another configuration in the message **[!UICONTROL Properties]**. Learn more about channel configurations in [this section](../configuration/channel-surfaces.md).

>[!CAUTION]
>
>To be able to test or activate the journey/campaign using the email, you must resolve all **error** alerts.

## Optimize email HTML size {#optimize-html-size}

>[!CONTEXTUALHELP]
>id="ajo_email_minification"
>title="Reduce HTML size"
>abstract="Enable this option to compress your email HTML during publishing by removing unnecessary whitespace and indentation. This helps prevent email clipping in clients such as Gmail, which truncates messages exceeding 100 KB. Note that when working with multilingual emails, this option is enabled by default for all locales."

[!DNL Journey Optimizer] allows you to compress your email HTML version during the publishing process by removing unnecessary whitespace and indentation. Keeping HTML size small helps you:

>[!NOTE]
>
>Removal of non-essential HTML comments is also part of optimization, but this capability has been temporarily disabled as of July 10, 2026.

* Avoid **email clipping** — some clients such as Gmail truncate messages larger than ~100 KB, preventing recipients from viewing the full content.
* Improve **email load time** in the recipient's inbox.
* Improve **deliverability** and reduce bandwidth usage.

This optimization is not applied automatically — you must manually enable it in the [Edit content](#define-email-content) screen.

![Optimize HTML size checkbox in the Body section of the email content screen](assets/email-optimize-html-size.png)

>[!IMPORTANT]
>
> The HTML size reduction is only applied at publication time.

The optimization is email-client safe:

* It preserves MSO/Outlook conditional comments.
* It does not alter your actual content, images, or videos.

>[!NOTE]
>
>The reduction in email size depends on the original HTML structure of your email. If the content is already compact or the email payload is very large, the reduction may be minimal and may not fully prevent clipping in all cases.

You can test the impact of HTML size optimization before publishing when sending proofs. [Learn more](#optimize-html-proof)

### Optimize HTML size in multilingual emails {#optimize-html-multilingual}

When working with [multilingual email variants](../content-management/multilingual-gs.md), the **[!UICONTROL Optimize HTML size]** setting is tracked at the email level, not per locale.

Therefore, enabling this setting on any one locale applies it to all locales of that email at publish time — even locales where the checkbox still appears unchecked in the UI. You do not need to repeat the action for each locale.

To disable HTML size optimization, you must uncheck **[!UICONTROL Optimize HTML size]** on every locale. Leaving it enabled on even one locale is sufficient for the optimization to be applied across all locales.

>[!NOTE]
>
>If you are running a [content experiment](../content-management/content-experiment.md), the **[!UICONTROL Optimize HTML size]** setting is managed independently for each treatment, as each treatment is considered a separate message.

## Check and send your email

Once your message content has been defined, you can preview its content using either simulation method:

* Click **[!UICONTROL Simulate content]** to test content variations with sample input data or AI auto-generation. [Learn how to simulate content variations](../test-approve/simulate-sample-input.md)
* Click **[!UICONTROL Simulate content]**, then select **[!UICONTROL Simulate content (AEP profiles)]** from the dropdown to preview with test profiles, send proofs, and check email rendering.

You can also validate your content quality to assess readability, effectiveness, and content cohesiveness. [Learn more about content quality validation](../content-management/brands-score.md#validate-quality)

![Simulate content button on the Edit content screen of an email](assets/email_designer_edit_simulate.png)

Detailed information on how to select test profiles and preview your content is available in the [Content Management](../content-management/preview-test.md) section.

When your email is ready, complete the configuration of your [journey](../building-journeys/journey-gs.md) or [campaign](../campaigns/create-campaign.md), and activate it to send the message.

>[!NOTE]
>
>To track the behavior of your recipients through email openings and/or interactions, make sure that the dedicated options in the **[!UICONTROL Tracking]** section are enabled in the journey's [Action activity with the Email channel selected](../building-journeys/journey-action.md) or in the email [campaign](../campaigns/create-campaign.md).<!--to move?-->

### Test HTML size optimization {#optimize-html-proof}

If you have enabled the [HTML size optimization](#optimize-html-size) option, you can evaluate its impact before publishing when sending proofs. Follow the steps below.

1. In the Email Designer, click the Issues icon in the right rail. If the rendered email size exceeds 100 KB, a message displays to warn you that this may cause truncation in some email clients. <!--Learn more about content checks in [this section](#check-email-alerts).-->

    ![Email optimization issues](assets/email-optimize-size-issues.png)

1. Click **[!UICONTROL Simulate content]**.

    <!--![](assets/email-optimize-size-simulate-warning.png)-->

1. To test the optimized version, click the **[!UICONTROL Send proof]** button and select the **[!UICONTROL Optimize HTML size]** option. This will send a proof with the reduced HTML size to your test recipients.

    ![Optimize HTML size option in the Send proof dialog](assets/email-optimize-size-proof-option.png)

    >[!NOTE]
    >
    >This setting is independent from the email editor — the proof reflects whatever you select in the proof, regardless of whether the option is enabled or disabled in the email itself.

1. Select the test recipients and click the **[!UICONTROL Send proof]** button. Learn more about sending proofs in [this section](../content-management/proofs.md).
1. Once sent, back in the **[!UICONTROL Simulate]** screen, click the **[!UICONTROL View Proof]** button.
1. Click the Info icon next to the status of the proof. The optimization details are displayed in a pop-up window, including the original HTML size, the optimized HTML size, and the size reduction percentage.

    ![Email optimization details](assets/email-optimize-size-view-proof.png)
    
    Use this information to validate the optimized output and confirm the email stays within the recommended 100 KB threshold before publishing.

    >[!NOTE]
    >
    >The sizes displayed in the **[!UICONTROL View proofs]** pop-up reflect the size of your HTML template, where Handlebars expressions are evaluated at their minimum possible value — not the size of the final delivered email. At delivery time, dynamic expressions such as `{{#each}}` loops are resolved against the recipient's profile data, which may significantly increase the actual email size.

<!--
## Define your email content {#email-content}

Use [!DNL Journey Optimizer] Email Designer to [design your email from scratch](../email/content-from-scratch.md). If you have an existing content, you can [import it in the Email Designer](../email/existing-content.md), or [code your own content](../email/code-content.md) in [!DNL Journey Optimizer]. 

[!DNL Journey Optimizer] comes with a set of [built-in templates](email-templates.md) to help you start. Any email can also be saved as a template.

Use [!DNL Journey Optimizer] personalization editor to personalize your messages with profiles' data. For more on personalization, refer to [this section](../personalization/personalize.md).

Adapt the content of your messages to the targeted profiles by using [!DNL Journey Optimizer] dynamic content capabilities. [Get started with dynamic content](../personalization/get-started-dynamic-content.md)

## Email tracking {#email-tracking}

If you want to track the behavior of your recipients through openings and/or clicks on links, enable the following options: **[!UICONTROL Email opens]** and **[!UICONTROL Click on email]**. 

Learn more about tracking in [this section](message-tracking.md).

## Validate your email content {#email-content-validate}

Control the rendering of your email, and check personalization settings with test profiles, using the preview section on the left-hand side. For more on this, refer to [this section](preview.md).

![](assets/messages-simple-preview.png)

You must also check alerts in the upper section of the editor.  Some of them are simple warnings, but others can prevent you from using the message. 
-->

If your email content returns an error code, see [Content authoring errors](../content-management/content-authoring-errors.md).

{{$include /help/_includes/do-not-localize/email/ai-augmented-create-email.md}}
