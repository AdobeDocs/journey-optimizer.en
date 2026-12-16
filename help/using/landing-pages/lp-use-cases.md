---
solution: Journey Optimizer
product: journey optimizer
title: Landing page use cases
description: Discover the most common use cases with landing pages in Journey Optimizer
feature: Landing Pages, Subscriptions, Use Cases
topic: Content Management
role: User
level: Intermediate
keywords: landing, landing page, use case
exl-id: 8c00d783-54a3-45d9-bd8f-4dc58804d922
TQID: 'https://experienceleague.adobe.com/2NYDW7eFKVVHVzD-GFZkylilJp6AvzEm0r2Conlecss'
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: dc22c819-3f29-4e91-8b7d-5c6719831141
    internal-label: Content management
  - id: fe338112-e2ce-4876-8989-fc4d497613f1
    internal-label: Email
  - id: df64005d-8f9a-422e-ba4d-c6f6dc3454b4
    internal-label: Use cases
  - id: af6bcde9-4f08-5a7a-9651-da0a28d11b0a
    internal-label: Subscriptions
subfeature_v2:
  - id: b19d9237-76be-466d-a869-aacf2d72205f
    internal-label: Landing pages
  - id: fb9a80eb-bebc-492f-a0e9-584595621ebb
    internal-label: Publish
role_v2:
  - id: b69b2659-1057-424e-8fc5-ed9e016dc554
    internal-label: User
level_v2:
  - id: b5a62a22-46f7-4f0d-b151-3fc640bef588
    internal-label: Intermediate
topic_v2:
  - id: f4e6943a-c91a-4134-a2c7-f4f20cfff2f0
    internal-label: Privacy
---
# Landing page use cases {#lp-use-cases}

>[!BEGINSHADEBOX]

**On this page:** Walk through practical examples that use landing pages to drive subscriptions, capture opt-outs, and trigger follow-up journeys from form submissions.

>[!ENDSHADEBOX]

Below are some examples of how you can use [!DNL Journey Optimizer] landing pages to have your customers opt in/out from receiving some or all of your communications.

## Subscribe to a service {#subscription-to-a-service}

One of the most common use cases consists in inviting your customers to [subscribe to a service](subscription-list.md) (such as a newsletter or an event) through a landing page. The main steps are presented on the graph below:

![Diagram of the subscription flow: create a subscription list, landing page, email and journey, then the user clicks the link, the list is updated and a report is generated.](assets/lp_subscription-uc.png)

For example, let us say you organize an event next month and you want to launch an event registration campaign<!--to keep your customers that are interested updated on that event-->. To do this, you are going to send an email including a link to a landing page that will enable your recipients to register for this event. The users who register will be added to the subscription list that you created for this purpose.

### Set up a landing page {#set-up-lp}

To set up a landing page for event registration, you will create a subscription list, design the landing page with a registration form, and configure the necessary pages and settings. Follow these steps:

1. Create the event registration's subscription list, which will store the registered users. Learn how to create a subscription list [here](subscription-list.md#define-subscription-list).

    ![Create subscription list screen with the Details section showing the Name, Description and Start - end date fields filled in, and the Cancel and Save buttons at the top.](assets/lp_subscription-uc-list.png)

1. [Create a landing page](create-lp.md) to enable your recipients to register for your event.

    ![Create landing page screen with the Landing page details section showing the Title, Description, Access management labels, Tags and Preset fields, and the Create button not yet active.](assets/lp_create-lp-details.png)

1. Configure the registration [primary landing page](create-lp.md#configure-primary-page).

1. When designing the [landing page content](design-lp.md), select the subscription list that you created to update it with the profiles who select the registration checkbox.

    ![Primary page in the landing page designer with the first form checkbox highlighted, and the update options, with Opt in if checked selected, and the Subscription list field highlighted in the Form pane.](assets/lp_subscription-uc-lp-list.png)

    >[!NOTE]
    >
    >Each subscription list can be used only once on a primary page: do not select the same list for another checkbox or for the additional update of the form button. [Learn more](lp-content.md#use-form-component)

1. Create a 'thank you' page that will be displayed to your recipients once they submit the registration form. Learn how to configure landing subpages [here](create-lp.md#configure-subpages).

    ![Thank you page in the landing page designer showing a flower image and the text Thanks for registering, with the Body Styles settings in the right pane.](assets/lp_subscription-uc-thanks.png)

1. [Publish](create-lp.md#publish-landing-page) the landing page.

1. In a [journey](../building-journeys/journey.md), add an **Email** activity to drive traffic to the registration landing page.

    ![Journey canvas with a Read audience activity connected to an Email activity and an End step, with the Events, Orchestration and Actions categories in the left pane.](assets/lp_subscription-uc-journey.png)

1. [Design the email](../email/get-started-email-design.md) to announce that registration is now open for your event.

1. [Insert a link](../email/message-tracking.md#insert-links) into your message content. Select **[!UICONTROL Landing page]** as the **[!UICONTROL Link type]** and choose the [landing page](create-lp.md#configure-primary-page) that you created for registration.

    ![Email Designer with a Register Now button selected and its link settings showing Landing page as the Type, a Label, the Landing page field and the Target set to Blank.](assets/lp_subscription-uc-link.png)

    >[!NOTE]
    >
    >To be able to send your message, make sure the landing page you select is not expired yet. Learn how to update the expiry date [in this section](create-lp.md#configure-primary-page).

    Once they receive the email, if your recipients click the link to the landing page, they will be directed to the 'thank you' page and they will be added to the subscription list.

### Send a confirmation email {#send-confirmation-email}

Additionally, you can send a confirmation email to the recipients who registered for your event. To do so, follow the steps below.

1. Create another [journey](../building-journeys/journey.md). You can do it directly from the landing page by clicking the **[!UICONTROL Create journey]** button. [Learn more](create-lp.md#configure-primary-page)

    ![Primary page tab of a landing page with the Confirmation journey section highlighted and the Create journey button at the bottom of the right pane, below the subscription list.](assets/lp_subscription-uc-create-journey.png)

1. Unfold the **[!UICONTROL Events]** category and drop an **[!UICONTROL Audience Qualification]** activity into your canvas. [Learn more](../building-journeys/audience-qualification-events.md)

1. Click in the **[!UICONTROL Audience]** field and select the subscription list that you created.

    ![Journey canvas with the Audience Qualification event selected, and its pane showing the Label, Audience, Behaviour and Namespace fields with a subscription list chosen as the audience.](assets/lp_subscription-uc-confirm-journey.png)

1. Add a confirmation email of your choice and send it through the journey.

    ![Journey canvas with an Email action added after the Audience Qualification event, and the Actions: Email pane showing the Label, Description, Category and Email surface fields.](assets/lp_subscription-uc-confirm-email.png)

All the users who registered for your event will receive the confirmation email.

<!--The event registration's subscription list tracks the profiles who registered and you can send them targeted event updates.-->

## Opt-out landing page {#opt-out}

To enable your recipients to unsubscribe from your communications, you can include a link to an opt-out landing page into your emails.

>[!NOTE]
>
>Learn more about managing your recipients' consent and why this is important in [this section](../privacy/opt-out.md).

### Opt-out management {#opt-out-management}

Providing the capability to recipients to unsubscribe from receiving communications from a brand is a legal requirement. Learn more about the applicable legislation in the [Experience Platform documentation](https://experienceleague.adobe.com/docs/experience-platform/privacy/regulations/overview.html#regulations){target="_blank"}.

Therefore, you must always include an **unsubscribe link** in every email sent out to recipients:

* Upon clicking this link, the recipients will be directed to a landing page including a button to confirm opting out.
* Upon clicking the opt-out button, the profile data will be updated with this information.

### Configure email opt-out {#configure-opt-out}

To enable the recipients of an email to unsubscribe from your communications through a landing page, follow the steps below:

1. Create your landing page. [Learn more](create-lp.md)

1. Define the primary page. [Learn more](create-lp.md#configure-primary-page)

1. [Design](design-lp.md) the primary page content: use the landing page-specific **[!UICONTROL Form]** component, define an **[!UICONTROL Opt-out]** checkbox and choose to update **[!UICONTROL Channel (email)]**: the profile that checks the opt-out box on your landing page will be opted out from all your communications.

    ![Primary page in the landing page designer with a form checkbox and a Register button, and the update options, with Opt out if checked selected, and the Channel field highlighted in the Form pane.](assets/lp_opt-out-primary-lp.png)

    <!--You can also build your own landing page and host it on the third-party system of your choice.-->

1. Add a confirmation [subpage](create-lp.md#configure-subpages) that will be displayed to the users who submit the form.

    ![Landing page with the Confirmation subpage tab selected, showing a Thank you message, the Page Name and Content settings with an Open Designer button, and the Access settings.](assets/lp_opt-out-subpage.png)

    >[!NOTE]
    >
    >Make sure you reference the subpage in the primary page's **[!UICONTROL Call to action]** section of the **[!UICONTROL Form]** component. [Learn more](design-lp.md)

1. Once you have configured and defined the content of your pages, [publish](create-lp.md#publish-landing-page) the landing page.

1. [Create an email message](../email/get-started-email-design.md) in a journey.

1. Select text in your content and [insert a link](../email/message-tracking.md#insert-links) using the contextual toolbar. You can also use a link on a button.

1. Select **[!UICONTROL Landing page]** from the **[!UICONTROL Link type]** drop-down list and select the [landing page](create-lp.md#configure-primary-page) that you created for opting out.

    ![Email Designer with the Unsubscribe link of the footer selected, and its link settings showing Landing page as the Type, a Label, the Landing page field and the Target set to Blank.](assets/lp_opt-out-landing-page.png)

    >[!NOTE]
    >
    >To be able to send your message, make sure the landing page you select is not expired yet. Learn how to update the expiry date [in this section](create-lp.md#configure-primary-page).

1. Publish and run the journey. [Learn more](../building-journeys/journey.md).

1. Once the message is received, if a recipient clicks the unsubscribe link in the email, your landing page is displayed.

    ![Unsubscribe landing page showing a heading, the text Please check the box to confirm your choice, an unchecked opt-out checkbox with the pointer on it and a Submit button.](assets/lp_opt-out-submit-form.png)

    >[!WARNING]
    >
    >Clicking the unsubscribe link in the email only opens the landing page. The recipient must **submit the form by clicking the opt-out button in the landing page** to complete the unsubscription and update their profile consent.

    If the recipient checks the box and submits the form:

    * The opted-out recipient is redirected to the confirmation message screen.

    * The profile data is updated and will not receive communications from your brand unless subscribed again.

To check that the corresponding profile's choice has been updated, go to Experience Platform and access the profile by selecting an identity namespace and a corresponding identity value. Learn more in the [Experience Platform documentation](https://experienceleague.adobe.com/docs/experience-platform/profile/ui/user-guide.html#getting-started){target="_blank"}.

![Profile Attributes tab listing attributes, values and paths, with the choice attribute set to no and its consents.marketing.email.val path highlighted.](assets/lp_opt-out-profile-choice.png)

In the **[!UICONTROL Attributes]** tab, you can see that the value for **[!UICONTROL choice]** has changed to **[!UICONTROL no]**.

The opt-out information is stored in the **Consent Service Dataset**. [Learn more about datasets](../data/get-started-datasets.md). For the fields, see the [Adobe Journey Optimizer Schema Reference](https://experienceleague.adobe.com/en/tools/ajo-schemas){target="_blank"}.

>[!NOTE]
>
>If the merge method for your default [Adobe Experience Platform](https://experienceleague.adobe.com/docs/experience-platform/profile/home.html){target="_blank"} **[!UICONTROL Profiles]** merge policy is **[!UICONTROL Dataset Precedence]**, make sure to enable the **[!UICONTROL AJO Consent Service Dataset]** and to prioritize it in the merge policy. [Learn more](https://experienceleague.adobe.com/docs/experience-platform/profile/merge-policies/ui-guide.html#dataset-precedence-profile){target="_blank"}
>
>Even if no batches have been added to this dataset, it will still contain the opt-in/opt-out information.

**See also:**

* [One-click opt-out](../email/email-opt-out.md#one-click-opt-out)
* [Opt-out link in the email header](../email/email-opt-out.md#unsubscribe-header)

<!--
### Other ways to opt out

You can also enable your recipients to unsubscribe whithout using landing pages.

* **One-click opt-out**

    You can add a one-click opt-out link into your email content. This will enable your recipients to quickly unsubscribe from your communications, without being redirected to a landing page where they need to confirm opting out. [Learn more](../privacy/opt-out.md#opt-out-personalization)

* **Unsubscribe link in header**

    If the recipients' email client supports displaying an unsubscribe link in the email header, emails sent with [!DNL Journey Optimizer] automatically include this link. [Learn more](../email/email-opt-out.md#unsubscribe-header)
-->

## Leverage landing page submission event {#leverage-lp-event}

You can use information that was submitted on a landing page to perform further actions. For example, if a user subscribes to a given subscription list, you can leverage that information to send an email recommending other subscription lists to that user.

To do this, you need to create a [rule-based unitary event](../event/about-creating.md) based on the **[!UICONTROL AJO Email Tracking Experience Event Schema]** containing the submission information and [use this event in a journey](../building-journeys/general-events.md).

>[!NOTE]
>
>When working with landing page submission events, be aware that the event `interactionType` field may not always precisely reflect the specific user action. To accurately determine whether a user has opted out, subscribed, or performed another action, always verify the actual profile attributes (such as consent preferences) or form field values rather than relying solely on the event `interactionType`.

<!--
DETAILED STEPS TBC:

Follow the steps below.

1. Go to **[!UICONTROL Administration]** > **[!UICONTROL Configurations]**, and in the **[!UICONTROL Events]** section, select **[!UICONTROL Manage]**.

    ![Admin Controls dashboard with the Configurations menu item highlighted in the left navigation and the Manage button of the Events card highlighted.](assets/lp_subscription-uc-configurations.png)

1. The list of events displays. Select **[!UICONTROL Create Event]**.

    ![Events list with the Create Event button highlighted at the top right of the page.](assets/lp_subscription-uc-create-event.png)

1. The event configuration pane opens on the right side of the screen. Configure a rule-based unitary event. [Learn more](../event/about-creating.md)

1. Define the schema: select **[!UICONTROL AJO Email Tracking Experience Event Schema v.1]** (available by default in [!DNL Journey Optimizer]).

    ![Events screen with the Edit event pane open and the schema drop-down list displayed, with AJO Email Tracking Experience Event Schema v.1 highlighted.](assets/lp_subscription-uc-event-schema.png)

1. In the **[!UICONTROL Fields]** section, select the following elements:

    * **[!UICONTROL _experience]** > **[!UICONTROL customerJourneyManagement]** > **[!UICONTROL messageInteraction]** > **[!UICONTROL Interaction Type]**
    
    * **[!UICONTROL _experience]** > **[!UICONTROL customerJourneyManagement]** > **[!UICONTROL messageInteraction]** > **[!UICONTROL Landing Page Details]** > **[!UICONTROL Landing Page ID]**

    ![Fields dialog with the messageInteraction folder expanded, the Interaction Type and Landing Page ID fields selected, and the Ok button at the bottom.](assets/lp_subscription-uc-event-fields.png)

1. Click inside the **[!UICONTROL Event ID condition]** field. Using the simple personalization editor, define the condition for the **[!UICONTROL Interaction Type]** and **[!UICONTROL Landing Page ID]** fields. This will be used by the system to identify the events that will trigger your journey.

    ![Add an event id condition dialog with the Interaction Type and Landing Page ID fields highlighted in the field tree, and their conditions defined on the right with submit selected.](assets/lp_subscription-uc-event-id-condition.png)

    >[!NOTE]
    >
    >To find the landing page ID, you can insert the landing page as a link into an email and select the source code from the contextual toolbar to display the landing page information.
    >
    >![Email Designer with the HTML source code of a landing page link open and the data-landingpage-id attribute highlighted.](assets/lp_subscription-uc-lp-id.png)

1. Save your changes.

1. Create a [journey](../building-journeys/journey.md). You can do it directly from the landing page by clicking the **[!UICONTROL Create journey]** button. Learn more [here](create-lp.md#configure-primary-page)

    ![Primary page tab of a landing page with the Confirmation journey section highlighted and the Create journey button at the bottom of the right pane.](assets/lp_subscription-uc-event-create-journey.png)

1. In the journey, unfold the **[!UICONTROL Events]** category and drop the event that you created into the canvas. Learn more [here](../building-journeys/audience-qualification-events.md)

    ![Journey canvas with the Events category open in the left pane, filtered on landing, and a landing page event dropped after the Start step.](assets/lp_subscription-uc-journey-event.png)

1. Unfold the **[!UICONTROL Actions]** category and drop an email action into the canvas.

    ![Journey canvas with the Actions category open in the left pane and an Email action dropped after the landing page event.](assets/lp_subscription-uc-journey-email.png)

///How do you use the information from the event to send an email to the users? 
-->

{{$include /help/_includes/do-not-localize/landing-pages/ai-augmented-lp-use-cases.md}}
