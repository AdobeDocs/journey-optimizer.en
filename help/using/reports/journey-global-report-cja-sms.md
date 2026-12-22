---
solution: Journey Optimizer
product: journey optimizer
title: Journey report
description: Learn how to use SMS data from the journey report
feature: Reporting, Journeys
topic: Content Management
role: User
level: Intermediate
exl-id: cf50ce33-7934-4e37-a757-08cda14e97ac
TQID: 'https://experienceleague.adobe.com/6qTZDKZCYyZLV-L9kKHy6fwT-ElIAewxLyK2Oz7vPyk'
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: b49ca41f-eb7a-4f4b-abeb-a97c06fd0c04
    internal-label: Track and monitor
  - id: a9f73820-6899-47c2-a597-3fec28ab756a
    internal-label: Reporting
  - id: d998adac-2f81-400b-a669-d07bb196e4eb
    internal-label: Journeys
subfeature_v2:
  - id: d145add9-d5b9-481b-aa8a-e15e6bb7f813
    internal-label: Performance monitoring
  - id: a7289281-9ae4-47b1-b8cf-4028b98af776
    internal-label: Deliverability
  - id: b5afe8bf-bda6-41b5-ba06-922638872d63
    internal-label: Metrics catalog
role_v2:
  - id: b69b2659-1057-424e-8fc5-ed9e016dc554
    internal-label: User
level_v2:
  - id: b5a62a22-46f7-4f0d-b151-3fc640bef588
    internal-label: Intermediate
topic_v2:
  - id: aa2f3246-cb95-4b30-8899-fdf7d73550cc
    internal-label: Reporting
  - id: e1e0219c-f879-479f-8427-888ed2a6e9c2
    internal-label: Insights
---
# SMS journey report{#sms}

>[!BEGINSHADEBOX]

**On this page:** Understand the mobile message metrics in the Adobe Journey Optimizer journey report, including delivery and click trends, tracked links, inbound messages, providers, and bounce, error, and exclusion reasons.

>[!ENDSHADEBOX]

>[!BEGINSHADEBOX]

You can access your mobile message journey report by clicking the **[!UICONTROL View report]** button within your journey. [Learn more](report-gs-cja.md)

![View report button in the top bar of the journey](assets/report-access-jo.png)

>[!ENDSHADEBOX]

## Delivered vs Click trend {#delivered-click-sms}

The **[!UICONTROL Delivered vs Click trend]** graph presents a detailed analysis of your profiles' engagement with your Mobile messages, offering valuable insights into how various domains interact with your content.

+++ Learn more about Delivered vs Click trend metrics

* **[!UICONTROL Delivered]**: Number of Mobile messages successfully sent, in relation to the total number of Mobile messages.

* **[!UICONTROL Clicks]**: Number of times a content was clicked on in your Mobile messages.

+++

## Delivery status {#delivery-status-sms}

The **[!UICONTROL Delivery status]** table offers a detailed account of profile activity related to your Mobile messages. This includes metrics on delivered, clicks, and other relevant engagement indicators, offering a comprehensive view of how profiles interact with your Mobile content.

+++ Learn more about Delivery status metrics

* **[!UICONTROL Delivered]**: Number of Mobile messages successfully sent, in relation to the total number of Mobile messages.

* **[!UICONTROL Bounces]**: Total of errors cumulated during the sending process and automatic return processing in relation to the total number of sent Mobile messages.

* **[!UICONTROL Send errors]**: Total number of errors that occurred preventing it from being sent to profiles.

* **[!UICONTROL Send exclusions]**: Number of profiles which have been excluded by Adobe Journey Optimizer.

+++

## Campaign overview {#campaign-global}

The **[!UICONTROL Campaign overview]** table serves as a dashboard for Mobile performance for each campaign action in your journey. It summarizes targeted profiles, click and click-through metrics (including estimated clicks that exclude bot and non-human interaction traffic), and delivery outcomes such as bounces, send errors, and exclusions.

+++ Learn more about Campaign overview metrics

* **[!UICONTROL People]**: Number of user profiles who qualify as target profiles for your messages.

* **[!UICONTROL Click through rate]**: Percentage of users who interacted with the message.

* **[!UICONTROL Clicks]**: Number of times a content was clicked on in your message.

* **[!UICONTROL Unique Clicks]**: Number of unique profiles who clicked on at least one piece of content in the mobile message.

* **[!UICONTROL Estimated Clicks]**: Number of times a content was clicked on in your message, excluding identified bot and non-human interaction (NHI) traffic.

* **[!UICONTROL Delivered]**: Number of emails successfully sent, in relation to the total number of sent messages.

* **[!UICONTROL Bounces]**: Total number of errors cumulated during the sending process and automatic return processing in relation to the total number of sent messages.

* **[!UICONTROL Send errors]**: Total number of errors that occurred during the sending process preventing it from being sent to profiles.

* **[!UICONTROL Send Exclusions]**: Number of profiles which have been excluded by Adobe Journey Optimizer. [Learn more about how exclusions are counted](exclusion-list.md#exclusion-list).

+++

## Tracked labels {#track-label-sms}

The **[!UICONTROL Tracked labels]** table offers a comprehensive overview of the link labels within your Mobile messages, highlighting those that generate the highest visitor traffic. This feature empowers you to identify and prioritize the most popular links.

![Tracked Labels table of clicked link labels in mobile messages](assets/journey_sms_tracked_labels.png)

+++ Learn more about Tracked link labels metrics

* **[!UICONTROL Clicks]**: Number of times a content was clicked on in your Mobile messages.

* **[!UICONTROL Estimated Clicks]**: Number of times a content was clicked on in your message, excluding identified bot and non-human interaction (NHI) traffic.

* **[!UICONTROL Unique Clicks]**: Number of unique profiles who clicked on at least one piece of content in the mobile message.

+++

## Tracked link URLs {#track-link-url-sms}

The **[!UICONTROL Tracked link URLs]** table provides a comprehensive overview of the URLs within your Mobile messages that attract the highest visitor traffic. This enables you to identify and prioritize the most popular links, enhancing your understanding of profile engagement with specific content in your Mobile messages.

![Tracked Link Urls table of clicked URLs in mobile messages](assets/journey_sms_tracked_urls.png)

+++ Learn more about Tracked link URLs metrics

* **[!UICONTROL Unique Clicks]**: Number of unique profiles who clicked on at least one piece of content in the mobile message.

* **[!UICONTROL Clicks]**: Number of times a content was clicked on in your Mobile messages.

* **[!UICONTROL Displays]**: Number of times the message was opened.

* **[!UICONTROL Unique displays]**: Number of times the message was opened, multiple interactions of one profile are not taken into account.

+++

## SMS inbound message {#sms-inbound}

The **[!UICONTROL SMS inbound message]** table presents a thorough overview of which Mobile messages have attracted the highest visitor traffic. This resource offers valuable insights into audience engagement dynamics.

+++ Learn more about SMS inbound message metrics

* **[!UICONTROL People]**: Number of user profiles who qualify as target profiles for your Mobile messages.

+++

## SMS Message type {#sms-message-type}

The **[!UICONTROL SMS Message type]** table presents a thorough overview of which Mobile message type has attracted the highest visitor traffic. This resource offers valuable insights into audience engagement dynamics.

+++ Learn more about SMS Message type metrics

* **[!UICONTROL People]**: Number of user profiles who qualify as target profiles for your Mobile messages.

+++

## SMS providers {#sms-providers}

The **[!UICONTROL SMS providers]** table presents a thorough overview of which SMS providers have attracted the highest visitor traffic. This resource offers valuable insights into audience engagement dynamics.

+++ Learn more about SMS providers metrics

* **[!UICONTROL People]**: Number of user profiles who qualify as target profiles for your Mobile messages.

+++

## Bounce reasons {#bounce-reasons-sms}

The **[!UICONTROL Bounces Reasons]** table provides a comprehensive overview of data related to bounced Mobile messages, delivering valuable insights into the specific reasons behind instances of Mobile message bounces.

### Error reasons {#error-reasons-sms}

The **[!UICONTROL Error Reasons]** table allows you to identify the specific errors that occurred during the sending process of your Mobile messages, facilitating a thorough analysis of any issues encountered.

### Exclude reasons {#excluded-reasons-sms}

The **[!UICONTROL Exclude Reasons]** table visually depicts the diverse factors that led to the exclusion of user profiles from the targeted audience, preventing them from receiving your Mobile messages.

Refer to [this page](exclusion-list.md) for the comprehensive list of exclusion reasons.

{{$include /help/_includes/do-not-localize/reports/ai-augmented-journey-global-report-cja-sms.md}}
