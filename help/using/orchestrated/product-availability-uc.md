---
solution: Journey Optimizer
product: journey optimizer
title: Notify users about product availability
description: Notify users about product availability
feature: Use Cases
version: Campaign Orchestration
exl-id: a3b5ff92-fe26-41ad-ad12-b346025e9e0f
TQID: https://experienceleague.adobe.com/OOuzKAv-SCDhIxYSdrrQhtBI8jM4VevcpNj2z0pLUuQ
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: b423a773-0a58-4a77-b65d-3dd4ae6ef841
    internal-label: Campaign Orchestration
  - id: df64005d-8f9a-422e-ba4d-c6f6dc3454b4
    internal-label: Use cases
  - id: b3538224-471e-4c63-a444-9b19d89ae29c
    internal-label: Activities
subfeature_v2:
  - id: b5e335a9-0e5f-4dda-8845-c4ac5dca2be4
    internal-label: Orchestration activities
topic_v2:
  - id: e0eb8757-182f-49f3-94a4-1587d16f5094
    internal-label: Personalization
  - id: e1e0219c-f879-479f-8427-888ed2a6e9c2
    internal-label: Insights
---
# Notify users about product availability {#product-availability-uc}

>[!BEGINSHADEBOX]

**On this page:** Follow this use case to build a back-in-stock Orchestrated campaign that uses multi-level sending to deliver a separate, personalized email for each saved wishlist item when products become available again.

>[!ENDSHADEBOX]

>[!BEGINSHADEBOX]

This use case showcases multi-level sending: generating a distinct email for each wishlist item by using the email address stored with the individual item rather than the recipient record. This enables customers to receive separate notifications for every product on their wishlist even if they use different email addresses for different items.

>[!ENDSHADEBOX]

![Orchestrated campaign flow with Build audience, Change dimension, Email and End activities](assets/notify-6.png){zoomable="yes"}

Design a back-in-stock notification to inform customers when items from their Wishlist become available again. This message helps re-engage interested customers and encourages them to complete their purchase while inventory is replenished.

1. Start by setting up a new campaign specifically aimed at Wishlist re-engagement. This ensures your messaging focuses on customers who have already shown purchase intent by saving products to their wishlist.

    ![Create your campaign dialog with Orchestration - Marketing selected](assets/uc-reengagement-1.png){zoomable="yes"}

1. Fill in your **[!UICONTROL Campaign Settings]** such as the campaign name, description, start and end dates, and relevant tags.

1. Add a **[!UICONTROL Build audience]** activity with Wishlist as **[!UICONTROL Targeting dimension]**.

    ![Activity menu with Build audience selected in the campaign canvas](assets/notify-1.png){zoomable="yes"}

1. Add you condition to only include wishlists created over the last 36 months. 

    ![Create audience rule with a creationDate condition for the last 36 months](assets/notify-2.png){zoomable="yes"}

1. Add a **[!UICONTROL Change dimension]** activity to shift from wishlists back to the respective customer set for targeting.

    ![Change dimension activity and its properties after the Build audience activity](assets/notify-3.png){zoomable="yes"}

1. After starting draft mode, preview the audience with Wishlist details. For deeper insights, click an output result and select **[!UICONTROL Preview results]**.

    Here, the data displays both recipients and their Wishlist items. Some customers have multiple Wishlist items and, through multi-level sending, receive a separate email for each item. In some cases, customers use different email addresses for separate back-in-stock requests.

    ![Preview results listing recipients with several Wishlist items each](assets/notify-4.png){zoomable="yes"}

1. To be able to send a separate email for each item, make sure that [your email configuration](../orchestrated/target-dimension.md) is set with `Recipients - email` as **[!UICONTROL Profile Target Dimension]** and `Wishlistitems` as a **[!UICONTROL Secondary dimension]**. 

    Then, from the **[!UICONTROL Execution Address]** menu, select `wishlist.email` as **[!UICONTROL Secondary dimension]**. Each Wishlist item triggers a separate email, using the email address stored in the Wishlist data as the secondary dimension.

    ![Orchestrated campaign execution details in the email channel configuration](assets/notify-5.png){zoomable="yes"}

1. Add an **[!UICONTROL Email]** activity to create a product availability message. Click **[!UICONTROL Edit content]** to start designing your content.

   ➡️ [Learn more on email personalization](../email/content-from-scratch.md)

    ![Email content screen with a preview of the back-in-stock message](assets/notify-7.png){zoomable="yes"}

1. Once your campaign is tested and ready, click **[!UICONTROL Publish]** to make it live.

With this orchestrated campaign, customer receives a separate email for each of their wishlist items. Each message is sent to the specific email address associated with that wishlist, with personalized content drawn from the details of that particular wishlist item.

{{$include /help/_includes/do-not-localize/orchestrated/ai-augmented-product-availability-uc.md}}
