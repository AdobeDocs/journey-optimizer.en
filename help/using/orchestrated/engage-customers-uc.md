---
solution: Journey Optimizer
product: journey optimizer
title: Engage customers by browsing activity
description: Engage customers by browsing activity
feature: Use Cases
version: Campaign Orchestration
exl-id: 915ebafe-935b-49b6-8b8c-0e7a8bf546a4
TQID: https://experienceleague.adobe.com/q30GcOzIEJ0HUjEauFfp1CaP-oQdSGiBFSRcfNgdap8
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
topic_v2:
  - id: aa2f3246-cb95-4b30-8899-fdf7d73550cc
    internal-label: Reporting
  - id: e1e0219c-f879-479f-8427-888ed2a6e9c2
    internal-label: Insights
subfeature_v2:
  - id: b5e335a9-0e5f-4dda-8845-c4ac5dca2be4
    internal-label: Orchestration activities
---
# Engage customers by browsing activity {#engage-customers-uc}

>[!BEGINSHADEBOX]

**On this page:** Follow an Orchestrated campaign use case that re-engages customers based on their browsing activity by reading an audience, deduplicating it, splitting it by churn risk, and sending personalized follow-up messages.

>[!ENDSHADEBOX]

>[!BEGINSHADEBOX]

Note that this use case starts with an audience that already exists in Experience Platform, specifically, a real-time web behavior audience that collects browsing activity as it occurs. [Learn more in Adobe Experience Platform](https://experienceleague.adobe.com/en/docs/experience-platform/rtcdp/intro/rtcdp-intro/get-started#audiences)

**Schemas needed for this use case:**

* **Recipients**: used as the targeting dimension, with fields: `email`, `churnprop`
* **Wishlist**: with fields: `description`, `priceref`, `imageurl`

➡️ [Learn how to configure relational schemas](gs-schemas.md)

>[!ENDSHADEBOX]

![Orchestrated campaign canvas with churn split, wishlist email and SMS or push follow-ups](assets/uc-interest-14.png){zoomable="yes"}

This campaign targets customers who have browsed the exercise equipment category. The audience is deduplicated and segmented by churn risk, how likely someone is to stop engaging or buying.

High-risk customers are gathered into a separate new audience which will later be used for a specific communication, while low and mediumrisk customers go through a multi-step journey with personalized emails and follow-ups.

1. Start by setting up a new campaign specifically aimed at **Wishlist re-engagement**. This ensures your messaging focuses on customers who have already shown purchase intent by saving products to their wishlist.

    ![Create your campaign dialog with Orchestration - Marketing selected](assets/uc-reengagement-1.png){zoomable="yes"}

1. Fill in your **[!UICONTROL Campaign Settings]** such as the Campaign name, description, start and end dates, and relevant tags.

1. Add a **[!UICONTROL Read audience]** activity to select a pre-defined audience from Adobe Experience Platform, here, customers who have browsed the exercise equipment category on your website.

    Recipients are identified with their email addresses selected from the **[!UICONTROL Entity]** field.

    ![Read audience activity configuration pane in the campaign canvas](assets/uc-interest-1.png){zoomable="yes"}

1. Add a **[!UICONTROL Deduplication]** activity to remove duplicate email addresses from your audience, ensuring that each customer receives only one message.

1. Click **[!UICONTROL Add attribute]** and select email as the attribute for deduplication.

    ![Deduplication activity configuration with email as the deduplication attribute](assets/uc-interest-2.png){zoomable="yes"}

1. Next, add a **[!UICONTROL Split]** activity to segment customers by their likelihood of churn, allowing you to deliver personalized experiences tailored to each customer group.

    ![Activities menu with Split in the Targeting activities list](assets/uc-interest-3.png){zoomable="yes"}

1. Click **[!UICONTROL Add segment]** to create three groups:

    * Low risk

    * Medium risk

    * High risk

    ![Add segment button in the Split activity pane with risk segments](assets/uc-interest-5.png){zoomable="yes"}

1. Click **[!UICONTROL Create filter]** to define the churn probability for each group.

    Use the **Condition editor** to set the specific values that determine each customer's churn risk.

    ![Edit filter dialog with the condition churnprop equal to 1](assets/uc-interest-6.png){zoomable="yes"}

1. Each segment are handled differently:

    * [Low/medium risk](#low-medium-risk)
    * [High risk](#high-risk)

1. Once your campaign is tested and ready, click **[!UICONTROL Publish]** to make it live.

After the campaign has run, explore the reporting dashboard to review performance metrics and key insights.

➡️ [Learn more on reporting](../reports/campaign-global-report-cja.md)

## High risk segments {#high-risk}

For customers identified as having a high risk of churn, create a dedicated audience segment. This audience is later used for separate, targeted communication.

1. Add a **[!UICONTROL Save Audience]**.

    ![Activities menu on the High risk branch with Save Audience in Targeting activities](assets/uc-interest-7.png){zoomable="yes"}

1. Add a **[!UICONTROL Label]** to your audience and choose the **[!UICONTROL Profile mapping field]**, here **recipients-email**.

    ![Save Audience activity pane with Profile mapping field set to Recipients - email](assets/uc-interest-8.png){zoomable="yes"}

This audience is then saved in [!DNL Adobe Experience Platform], where it can later be used for a specific targeted campaign.

## Low/medium risk segments {#low-medium-risk}

For customers at low and medium risk of churn, set up a multi-step campaign aimed at strengthening engagement:

1. Combine both Low and Medium risks with a **[!UICONTROL Union]** activity.

    ![Combine activity pane with the Union option selected](assets/uc-interest-9.png){zoomable="yes"}

1. Add an **[!UICONTROL Enrichment]** activity to personalize the campaign with Wishlist and product information.  

1. Click **[!UICONTROL Add attribute]** to create following three attributes:

    * `Wishlist > description`
    * `Wishlist > priceref`
    * `Wishlist > imageurl`

    This enriches the message with detailed wishlist information.

    ![Enrichment activity pane with the WishlistItems enrichment data](assets/uc-interest-10.png){zoomable="yes"}

1. Create a new audience for retargeting based on engagement with emails.

    Here we create an audience based on email click events, to retarget all of the people who interacted with a previously sent email, and more specifically, clicked on a link within that message.

    ![Edit audience dialog with Interaction Type equal to Message link clicked](assets/uc-interest-11.png){zoomable="yes"}

1. Divide engagement evenly to send a follow-up through mobile messages or push notifications to encourage conversions.

    ![Split by channel preference activity with a 50 percent limit on the Push segment](assets/uc-interest-12.png){zoomable="yes"}

1. Create the message content for each channel including profile attributes, such as the recipient's name, along with enrichment data like Wishlist items, to personalize each message.

    ![Split by channel preference followed by SMS and Push follow-up activities](assets/uc-interest-13.png){zoomable="yes"}

{{$include /help/_includes/do-not-localize/orchestrated/ai-augmented-engage-customers-uc.md}}
