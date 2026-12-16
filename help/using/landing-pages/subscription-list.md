---
solution: Journey Optimizer
product: journey optimizer
title: Create a subscription list
description: Learn how to set up a subscription list in Journey Optimizer
feature: Subscriptions
topic: Content Management
role: User
level: Beginner
keywords: landing, landing page, list, subscription, service
exl-id: 5e5419a0-5121-4aa7-a975-b1f08e2918c9
TQID: 'https://experienceleague.adobe.com/NgCn1-WZaoBA73hleiFJGucgUSzfmEF43eEWZhGJnj0'
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: dc22c819-3f29-4e91-8b7d-5c6719831141
    internal-label: Content management
  - id: fe338112-e2ce-4876-8989-fc4d497613f1
    internal-label: Email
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
  - id: e8ccd51f-da0d-4e3b-939b-e30d5ebb1ea5
    internal-label: Beginner
topic_v2:
  - id: aa2f3246-cb95-4b30-8899-fdf7d73550cc
    internal-label: Reporting
  - id: e0eb8757-182f-49f3-94a4-1587d16f5094
    internal-label: Personalization
  - id: e1e0219c-f879-479f-8427-888ed2a6e9c2
    internal-label: Insights
---
# Subscription lists {#create-subscription-list}

>[!BEGINSHADEBOX]

**On this page:** Subscription lists gather the profiles who opt in to a newsletter, event, or interest, giving you an audience to target, message, and report on.

>[!ENDSHADEBOX]

>[!CONTEXTUALHELP]
>id="ajo_subscription_list"
>title="Set up a subscription list"
>abstract="Create a subscription list to gather profiles who have opted in to receive communications on a specific subject or event. "
>additional-url="https://experienceleague.adobe.com/docs/journey-optimizer/using/content-management/landing-pages/subscription-list.html#define-subscription-list" text="Create a subscription list"

A subscription service refers to marketing goods and services provided to customers who have opted in to receive communications on a specific subject/event/interest/etc. on an ongoing basis. In [!DNL Journey Optimizer], these opted-in customers are gathered into a subscription list.

A subscription service can be used for:

* a newsletter, for example: "Running series"
* an event, for example: "Summit 2021"
* a webinar, for example: "Learn more about crypto"
* an interest on a particular product/sport/service/etc., for example: "Interested to buy a house in the next 12 months"
* a preference on how to be notified, for example: "Receive new song notifications on email"

The profiles can be added to a subscription list through a [landing page](create-lp.md). An example is presented in [this section](lp-use-cases.md#subscription-to-a-service).

## Create a subscription list {#define-subscription-list}

>[!NOTE]
>
>When you create a subscription list, an associated streaming segment is automatically generated in Adobe Experience Platform. For the streaming segment to be created successfully, the merge policy must have the **Active-On-Edge** option enabled. Learn more about streaming segment eligibility criteria in the [Adobe Experience Platform documentation](https://experienceleague.adobe.com/en/docs/experience-platform/segmentation/methods/streaming-segmentation).

To create a subscription list, follow the steps below.

1. To access the subscription lists, select **[!UICONTROL Customer]** > **[!UICONTROL Subscription list]**.

    ![Subscription lists page with the Customer section highlighted in the left menu and Subscription lists selected, beside a list with Name, Status, Tags, Start date, End date and Last modified columns.](assets/lp_subscription-lists.png)

1. Select the **[!UICONTROL Create subscription list]** button.

    ![Subscription lists page with the Create subscription list button highlighted at the top right of the list.](assets/lp_create-subscription-list.png)

1. Add a title and a description. These fields are mandatory.

    ![Create subscription list screen with the Title and Description fields filled in and highlighted, above the Date range and Tags fields.](assets/lp_subscription-list-name.png)

    >[!CAUTION]
    >
    >Currently you cannot use spacing or enter a name that already exists for another subscription list in the **[!UICONTROL Title]** field.

1. You can define a start date and end date.

    ![Create subscription list screen with the Date range calendar open on August 2023 and a range from the 1st to the 31st selected.](assets/lp_subscription-list-dates.png)

1. Select or create Adobe Experience Platform tags from the **[!UICONTROL Tags]** field to categorize your landing page for improved search. [Learn more](../start/search-filter-categorize.md#tags)

1. Click **[!UICONTROL Save]**.

## Use a subscription list {#use-subscription-lists}

 Once the subscription list is created, you can:

* Add profiles to the subscription list

   You can invite persons to **join the list**, by subscribing to a newsletter, or registering to an event. You can also **send personalized messages** to the subscribers.

    For example, to invite an audience to register to an event or subscribe to a newsletter, you can send them a message with a link to a landing page for them to join the event or subscribe. Profiles who opt in through the landing page form are added to the subscription list that you created for this purpose. 

* Send messages to subscribers

    You can also use subscription lists as audiences when building journeys, and adding personalization.

    For example, when a customer subscribes to a streaming service, it can trigger the immediate dispatch of a welcome email series, encouraging them to log into the app for the first time and set their viewing preferences. 

Learn how to use your subscription list in [this use case](lp-use-cases.md#subscription-to-a-service).

>[!NOTE]
>
>Each subscription list can be used only once on the primary page of a landing page. [Learn more](lp-content.md#use-form-component)

## Browse your subscription lists {#browse-subscription-lists}

The list displays all the subscription lists created. You can filter them based on the creation date or modification date, and their status.

![Subscription lists page with the filters panel highlighted, showing Created between, Last modified between, Status and Tags filters, and the filtered list on the right.](assets/lp_subscription-filters.png)

The possible statuses are as follows:

* **[!UICONTROL Not started]**: You defined a start date that is later than the current day. The subscribed profiles will not receive communications yet relating to this subscription list.
* **[!UICONTROL Live]**: The current day is comprised between the subscription list start date and end date, or you did not define end/start dates, which means the subscription list is always live.
* **[!UICONTROL Expired]**: The end date has passed, thus the subscription list is not valid anymore. Any subscribed profile will not receive any more communications relating to this subscription list.


## Monitor your subscription lists {#monitor-subscription-lists}

You can monitor your subscription list impacts through dedicated reports. You can access two types of reports:

* Subscription list Live report 

    Live reports, accessible from the Last 24 hrs tab, display events that took place within the past 24 hours, with a minimum time interval of two minutes from the event occurrence. [Learn more](../reports/subscription-report-live.md)

* Subscription list All time reports, with Customer Journey Analytics

    These reports focus on events that occurred at least two hours ago and cover events over a selected time period. The **Subscription report** offers essential insights into profiles' subscriptions and unsubscriptions associated with particular lists, helping you understand the effectiveness of different subscription campaigns and initiatives in driving engagement and conversions. [Learn more](../reports/subscription-report-global-cja.md)

{{$include /help/_includes/do-not-localize/landing-pages/ai-augmented-subscription-list.md}}
