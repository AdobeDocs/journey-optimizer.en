---
solution: Journey Optimizer
product: journey optimizer
title: Get started with Orchestrated campaigns
description: Learn how to start with Orchestrated campaigns
short-description: Discover orchestrated campaign key features and use cases.
exl-id: 611dd06d-aa18-4fa3-a477-8a910cec21d8
version: Campaign Orchestration
TQID: 'https://experienceleague.adobe.com/ePbw3PWwBuZl5A3bdBzM0gb4koCEH09WUX0P-g8z3VM'
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: ad78185d-8f79-40ad-9bad-cbde74af74ee
    internal-label: Guardrails and limitations
  - id: b3538224-471e-4c63-a444-9b19d89ae29c
    internal-label: Activities
  - id: b423a773-0a58-4a77-b65d-3dd4ae6ef841
    internal-label: Campaign Orchestration
  - id: d556b755-390a-43f0-be32-a08cf6236126
    internal-label: Configuration
  - id: bb359667-ec7d-4d4b-8663-5850fc219d32
    internal-label: Administration
subfeature_v2:
  - id: b3a93754-a8b8-46eb-9421-7eccaeeb3dff
    internal-label: Best practices
  - id: b5e335a9-0e5f-4dda-8845-c4ac5dca2be4
    internal-label: Orchestration activities
  - id: e30b0a1a-b594-47b8-af94-1e3a2be6df11
    internal-label: Get started
topic_v2:
  - id: aa2f3246-cb95-4b30-8899-fdf7d73550cc
    internal-label: Reporting
  - id: e1e0219c-f879-479f-8427-888ed2a6e9c2
    internal-label: Insights
---
# Get started with Orchestrated campaigns {#orchestrated-camp}

>[!BEGINSHADEBOX]

**On this page:** Discover how Orchestrated campaigns in Adobe Journey Optimizer let you query relational datasets, build audiences with exact counts, and deliver marketing and transactional messages across multiple channels.

>[!ENDSHADEBOX]

Campaign Orchestration in [!DNL Adobe Journey Optimizer] powers sophisticated, brand-initiated campaigns across channels — both **marketing** and **transactional**. Marketing campaigns help you drive engagement, revenue, and customer loyalty at scale. Transactional messages do not require opt-in and are suited for time-sensitive communications such as disruptions, emergencies, or cancellations.

>[!IMPORTANT]
>
>To access Campaign Orchestration, your license must include either the **Journey Optimizer – Campaigns & Journeys** or the **Journey Optimizer - Campaigns** package. Contact your Adobe representative to confirm your license and update if needed.

While cross-channel marketing is essential, Orchestrated campaigns make it seamless. With a visual, drag-and-drop interface, you can design and automate complex marketing workflows, from segmentation to message delivery, across multiple channels. Everything happens in one intuitive environment, built for speed, control, and efficiency.

To view campaign schedules, use the unified **[!UICONTROL Calendar]** menu. [Learn how to use the Calendar](../start/calendar.md).

![Orchestrated campaign canvas with a Fork, audience queries, Union, Exclusion and Email](assets/canvas-example-diagram.png){zoomable="yes"}

➡️ [Discover Orchestrated campaigns in video](#video-oc) 

## Core capabilities

Campaign Orchestration is built around four key pillars:

<table style="table-layout:auto">
<tr style="border: 0;">
<td><img alt="On-demand audiences" src="assets/do-not-localize/icon-audience.svg" width="150px"></a></td><td><b>On-Demand Audiences</b><br/>Instantly query across datasets to create audience segments using any combination of data types and dimensions.</td></tr>
<tr style="border: 0;">
<td><img alt="Multi-entity segmentation & sending" src="assets/do-not-localize/icon-entity.svg" width="150px"></a></td><td><b>Multi-entity segmentation & sending</b><br/>Go beyond person-based campaigns—use entities like product catalogs, store locations, or service data to target with precision.<br/><br/>
Support multi-level sending, where one message is sent per Profile and per associated secondary entity. These secondary entities can include contact addresses, bookings, subscriptions, contracts, or other linked data. For example, this enables campaigns to be sent to all known addresses of a Profile or for each booking associated with that Profile.</td></tr>
<tr style="border: 0;">
<td><img alt="Pre-send visibility & precision" src="assets/do-not-localize/icon-visibility.svg" width="150px"></a></td><td><b>Pre-send visibility & precision</b><br/>Get exact segmentation counts and full campaign scope before launch, ensuring accuracy and confidence.</td></tr>
<tr style="border: 0;">
<td><img alt="Multi-step campaign workflows" src="assets/do-not-localize/icon-multistep.svg" width="150px"></a></td><td><b>Multi-step campaign workflows</b><br/>Design multi-steps campaigns, from daily messages to complex campaigns like seasonal promotions or major product launches.</td></tr>
</table>

>[!NOTE]
>
>For more information on the supported channels, refer to the table in this section: [Channels in journeys & campaigns](../channels/gs-channels.md#channels).
>
>Available channels vary based on your licensing model and add-ons.

## Orchestrated campaigns & journeys

Even though the Orchestrated campaigns visualization has similarities to journeys, it solves different purposes and use cases: 

* **Journeys** - 1 to 1 canvas where each profile travels through the different steps at their own pace. The state of each customer is maintained within its context to trigger real-time actions.

* **Orchestrated campaigns** - Unlike journeys, Orchestrated campaigns operate using a batch canvas that calculates segments. All profiles are processed together at the same time.

Both canvases are optimized for their respective use cases: Journey canvas publishes journey that tend to live for a longer period of time, while Campaign canvas is designed for iterative and incremental runs of a batch campaign.

## What's inside an Orchestrated campaign? {#gs-ms-campaign-inside}

The Orchestrated campaign canvas is a representation of what is supposed to happen. It describes the various tasks to be performed and how they are linked together. 

![Orchestrated campaign canvas with a Fork splitting into SMS and Email branches](assets/canvas-example.png)

Each Orchestrated campaign contains:

* **Activities**: An activity is a task to be performed. The [various activities](activities/about-activities.md) are represented on the canvas by icons. Each activity has specific properties and other properties that are common to all activities.

    In an Orchestrated campaign canvas, a given activity can produce multiple tasks, in particular when there is a loop or recurrent actions.

* **Transitions**: Transitions link a source activity to a destination activity and define their sequence. 

* **Worktables**: The worktable contains all the information carried by the transition. Each Orchestrated campaign uses several worktables. The data conveyed in these tables can be used throughout the Orchestrated campaign's life cycle.

A typical entry-level Orchestrated campaign follows this pattern: **Build audience → Fork → Channel A + Channel B**.

This approach lets you target the same audience with two parallel branches in a single campaign run — for example, one branch using a Marketing email and another using a Transactional email. Each branch is independent and can use a different channel configuration, message content, or category.

➡️ [Learn how to use the Fork activity](activities/fork.md)

➡️ [Understand Marketing vs Transactional messages](activities/channels.md#marketing-vs-transactional)

## Ask Coworker {#coworker}

If you have access to Coworker, you can use it directly within [!DNL Journey Optimizer] to find your Orchestrated campaigns and see their details, history, and activities. Learn more about [Coworker in Journey Optimizer](../start/coworker.md) and its [skill for Orchestrated campaigns](../campaigns/campaigns-coworker-skills.md#orchestrated-campaign-workflow).

## Introduction video {#video-oc}

Learn key concepts and capabilities available with Orchestrated campaigns.


>[!VIDEO](https://video.tv.adobe.com/v/3471538/?learn=on&enablevpops)


## Let's dive deeper

Now that you have an understanding of what orchestrated campaigns are, it's time to dive deeper into these documentation sections to start working with the feature.

<table><tr style="border: 0; text-align: center;">
<td>
<a href="gs-campaign-creation.md">
<img alt="Access and manage campaigns" src="assets/do-not-localize/workflow-access.jpeg">
</a>
<div>
<a href="gs-campaign-creation.md"><strong>Configuration steps</strong></a>
</div>
<p>
</td>
<td>
<a href="create-orchestrated-campaign.md">
<img alt="Create an Orchestrated campaign" src="assets/do-not-localize/workflow-create.jpeg">
</a>
<div><a href="create-orchestrated-campaign.md"><strong>Create an Orchestrated campaign</strong>
</div>
<p>
</td>
<td>
<a href="activities/about-activities.md">
<img alt="Work with activities" src="assets/do-not-localize/workflow-activities.jpeg">
</a>
<div>
<a href="activities/about-activities.md"><strong>Work with activities</strong></a>
</div>
<p></td>
</tr></table>

## Additional resources

* **[Build your first rule](build-query.md)** - Master the rule builder to create targeted queries and segment your audiences with precision using relational data.
* **[Create relational schemas](gs-schemas.md)** - Understand how to set up and configure relational schemas to leverage multi-entity data in your campaigns.
* **[Reporting for Orchestrated campaigns](reporting-campaigns.md)** - Track and analyze your campaign performance with detailed reporting metrics and insights.
* **[Start and monitor campaigns](start-monitor-campaigns.md)** - Learn best practices for launching campaigns and monitoring their execution in real-time.
* **[Guardrails and limitations](guardrails.md)** - Review important guardrails, limitations, and best practices to ensure optimal campaign performance.
* **[Frequently Asked Questions](orchestrated-campaigns-faq.md)** - Find answers to common questions about Orchestrated campaigns features, capabilities, and use cases.
* **[Orchestrated campaign tutorials](https://experienceleague.adobe.com/en/docs/journey-optimizer-learn/tutorials/create-campaigns/orchestrated-campaigns/introduction-to-orchestrated-campaigns){target="_blank"}** - Explore step-by-step video tutorials covering features and best practices.
* **[Engage customers by browsing activity](engage-customers-uc.md)** - Re-engage profiles who browsed but did not purchase, using a multi-step orchestrated campaign.
* **[Notify users about product availability](product-availability-uc.md)** - Alert customers when a product they showed interest in is back in stock.
* **[Send wishlist item updates](wishlist-uc.md)** - Trigger personalized messages when wishlist items go on sale or become available.

{{$include /help/_includes/do-not-localize/orchestrated/ai-augmented-gs-orchestrated-campaigns.md}}
