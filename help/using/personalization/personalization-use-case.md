---
solution: Journey Optimizer
product: journey optimizer
title: Personalization use case&colon; order status notification
description: Learn how to personalize a message with profile, offer decision, and context information.
feature: Personalization, Use Cases
topic: Personalization
role: Developer
level: Intermediate
keywords: expression, editor, use case, personalization
exl-id: 7d9c3d31-af57-4f41-aa23-6efa5b785260
TQID: 'https://experienceleague.adobe.com/TzGxWPRUHz4Hf-Acni4-LjNTpAYTjZBBt-GMxlNXQHM'
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: fda7be7c-b81e-42c0-95a9-616e5b893c03
    internal-label: Build expressions
  - id: df64005d-8f9a-422e-ba4d-c6f6dc3454b4
    internal-label: Use cases
  - id: e27fbada-1278-56f5-ac8f-e77b392cb15b
    internal-label: Personalization
subfeature_v2:
  - id: cb09dcb7-3367-4b63-b02c-8a1356eb876e
    internal-label: Main functions
  - id: a757b957-83f3-4a4d-9775-a93854f84f77
    internal-label: Conditional instruction
role_v2:
  - id: ff6a42d2-313e-452e-93a6-792e4fad9ff8
    internal-label: Developer
level_v2:
  - id: b5a62a22-46f7-4f0d-b151-3fc640bef588
    internal-label: Intermediate
topic_v2:
  - id: e0eb8757-182f-49f3-94a4-1587d16f5094
    internal-label: Personalization
---
# Personalization use case: order status notification {#personalization-use-case}

>[!BEGINSHADEBOX]

**On this page:** Follow an order status use case that combines profile, offer decision, and contextual journey data to personalize a push notification in Adobe Journey Optimizer.

>[!ENDSHADEBOX]

In this use case, you will see how to use multiple types of personalization in a single push notification message. Three types of personalization will be used:

* **Profile**: message personalization based on a profile field
* **Offer decision**: personalization based on decision management variables
* **Context**: personalization based on contextual data from the journey

The goal of this example is to push an event to [!DNL Journey Optimizer] every time a customer order is updated. A push notification is then sent to the customer with information on the order and a personalized offer.

For this use case, the following prerequisites are needed:

* configure an order event including the order number, status and item name. Refer to this [section](../event/about-events.md).
* create a decision. Refer to this [section](../offers/offer-activities/create-offer-activities.md).

➡️ [Discover a similar use case in video](#video) 

## Step 1 - Create the journey {#create-journey}

To create the journey that delivers your personalized push notification, follow these steps:

1. Click the **[!UICONTROL Journeys]** menu and create a new journey.

   ![Create Journey button on the Journeys list](assets/perso-uc4.png)

1. Add your entry event, and a **Push** action activity.

   ![Journey canvas with an entry event followed by a Push action](assets/perso-uc5.png)

1. Configure and design your push notification message. Refer to this [section](../push/create-push.md).

## Step 2 - Add personalization on profile {#add-perso}

To personalize your push notification with profile attributes, follow these steps:

1. In the **Push** activity, click **Edit content**.

1. Click the **Title** field.

   ![Title field in the Compose Message section of the push notification](assets/perso-uc2.png)

1. Enter the subject and add profile personalization. Use the search bar to find the profile's first name field. In the subject text, place the cursor where you want to insert the personalization field, and click the **+** icon. Click **Save**.

   ![Title personalization editor with a first name search and the attribute inserted](assets/perso-uc3.png)

## Step 3 - Add personalization on contextual data {#add-perso-contextual-data}

To personalize your push notification with data from the triggering event, follow these steps:

1. In the **Push** activity, click **Edit content** and click the **Title** field.

   ![Push notification Title field already containing the first name expression](assets/perso-uc9.png)

1. Select the **Contextual attributes** menu. Contextual attributes are only available if a journey has passed contextual data to the message. Click **Journey Orchestration**. The following contextual information appears:

   * **Events**: this category regroups all fields from the event(s) placed before the channel action activity in the journey.
   * **Journey Properties**: the technical fields related to the journey for a given profile, for example the journey ID or the specific errors encountered. Learn more in [Journey Orchestration documentation](../building-journeys/expression/journey-properties.md).

   ![Contextual attributes pane for Journey Orchestration in the Title editor](assets/perso-uc10.png)

1. Expand the **Events** item, and look for the order number field related to your event. You can also use the search box. Click the **+** icon to insert the personalization field in the subject text. Click **Save**.

   ![Event fields in the Contextual attributes pane with one inserted in the Title](assets/perso-uc11.png)

1. Now click the **Body** field.

   ![Body field in the Compose Message section of the push notification](assets/perso-uc12.png)

1. Type the message and insert, from the **[!UICONTROL Contextual attributes]** menu, the order item name and the order progress. 

   ![Contextual attributes pane with order item and order progress inserted in the text](assets/perso-uc13.png)

1. From the left menu, select **Offer decisions** to insert a decisioning variable. Select the placement and click the **+** icon next to the decision to add it to the body.  

   ![Offer decisions pane with a placement selected and a decision inserted in the text](assets/perso-uc14.png)

1. Click validate to make sure that there are no errors, and click **Save**.

   ![Validate button and the no errors message in the Body editor](assets/perso-uc15.png)

## Step 4 - Test and publish the journey {#test-publish}

To test the personalized push notification and publish your journey, follow these steps:

1. Click the **Test** button, then click **Trigger an event**.

   ![Trigger an event button in the Test mode panel of the journey](assets/perso-uc17.png)

1. Enter the different values to pass in the test. Test mode only works with test profiles. The profile identifier needs to correspond to a test profile. Click **Send**.

   ![Event configuration dialog with test values and the Send button](assets/perso-uc18.png)

   The push notification is sent and displayed on the test profile's mobile phone.

    ![Push notification with order status received on a mobile phone](assets/perso-uc19.png)

1. Verify that there is no error and publish the journey.

## How-to video {#video}

The video below shows a similar use case leveraging contextual data from a journey to personalize an email.

>[!VIDEO](https://video.tv.adobe.com/v/3425027?quality=12)

{{$include /help/_includes/do-not-localize/personalization/ai-augmented-personalization-use-case.md}}
