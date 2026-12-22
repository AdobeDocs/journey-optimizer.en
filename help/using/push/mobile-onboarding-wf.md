---
solution: Journey Optimizer
product: journey optimizer
title: Mobile onboarding quick start workflow
description: Learn how to use the Mobile onboarding quick start workflow
topic: Mobile
feature: Push
role: Admin
level: Intermediate
badge: label="Beta" type="Informative"
exl-id: 364ef926-3f92-4297-acbd-a283668106ac
TQID: 'https://experienceleague.adobe.com/bqHcFNTpsuA6--8RiSjygD-8wsx4uwLeWqw9MBtby-4'
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: d0a62d3c-b79e-47e4-929e-40ef3cffa037
    internal-label: Communication channels
  - id: a984631b-2bae-4860-9b15-69c41a799dcb
    internal-label: APIs and SDKs
  - id: 66e1fd99-672d-5d64-aa58-eca107f0fbae
    internal-label: Push
subfeature_v2:
  - id: c96d2aa5-76a2-443d-8d23-5de95577c909
    internal-label: Mobile SDK
role_v2:
  - id: c66ffd68-0f65-42bb-aa23-b4020f12e0bd
    internal-label: Admin
level_v2:
  - id: b5a62a22-46f7-4f0d-b151-3fc640bef588
    internal-label: Intermediate
topic_v2:
  - id: aa2f3246-cb95-4b30-8899-fdf7d73550cc
    internal-label: Reporting
  - id: b5ce8718-c3af-4fdb-a1a9-fca32f83a87c
    internal-label: Implementation
  - id: d3cdead0-685a-4489-9250-4bb709942f66
    internal-label: Data collection
---
# Mobile onboarding quick start workflow {#mobile-wf}

>[!BEGINSHADEBOX]

**On this page:** Learn how to use the mobile onboarding quick start workflow to rapidly configure the Adobe Experience Platform Mobile SDK, collect and validate mobile event data, and send push notifications.

>[!ENDSHADEBOX]

The new **mobile onboarding quick start workflow** is a new product feature to rapidly configure the Adobe Experience Platform Mobile SDK, start collecting and validating mobile event data, and send push notifications with [!DNL Journey Optimizer]. 

This capability is accessible via the **[!DNL Adobe Experience Platform Data Collection]** home page to all customers as a public Beta.

## Get started{#gs-mobile-wf}

This new workflow automates Data Collection setup by reducing the total clicks and accelerating the mobile configuration for Journey Optimizer. This quick start workflow takes you through four easy steps to [set up](#gs-mobile-wf), [implement](#implement-mobile-wf), [validate](#valid-mobile-wf), and [review](#review-mobile-wf) your mobile configuration. 

To access the new mobile onboarding quick start workflow, browse to **[!DNL Data Collection]** from the solution switcher. Then select the **[!DNL Start Collecting Mobile Data]** card on the home page.

![Data Collection home page with the Start Collecting Mobile Data card](assets/mobile-wf-home.png)

Below are a few additional features:
 
* Easy four-step workflow and user interface.
* Delivers a basic setup to start collecting mobile event data via the [Adobe Experience Platform Mobile SDK](https://developer.adobe.com/client-sdks/documentation){target="_blank"} in minutes.
* Ability to test and validate a basic mobile push event leveraging [Adobe Experience Platform Assurance](https://experienceleague.adobe.com/docs/experience-platform/assurance/home.html){target="_blank"}.
* Auto creates and configures all necessary Data Collection and Journey Optimizer assets. 
* In-product guidance and tooltips.
* Provides a natural transition for more advanced implementation if needed.

## Set up {#setup-mobile-wf}

The first step of this workflow auto creates and configures all necessary Data Collection and Journey Optimizer assets, such as Mobile Properties, Mobile Extensions, Journey Optimizer Extension, Rules, Data Elements, etc.

After accepting Beta Terms & Conditions, enter the name of your mobile app and click **[!DNL Next]**.

![Setup step with the progress of the Mobile Property creation](assets/mobile-wf-setup.png)

Provide information for iOS and Android platforms, including your App ID and authentication keys or key file.

## Implement{#implement-mobile-wf}

The next step provides step-by-step guidance to install the code to your mobile app.

![Implement step with the Add Code to Your App instructions for iOS](assets/mobile-wf-add-code.png)


## Validate{#valid-mobile-wf}

Review and check the implementation to validate it. You can send a test push notification.

![Validate step with the Send Test Push tab and test results](assets/mobile-wf-valid.png)


## Review {#review-mobile-wf}

Automated setup is done. You can now visit your tag mobile property and configure your rules or data element, and start sending push notifications with Adobe Journey Optimizer.

![Review step with Next Steps for the completed mobile setup](assets/mobile-wf-done.png)


**Related topics**

* [Get started with push notification](../../rp_landing_pages/push-landing-page.md)
* [Push notification data flow and components](push-gs.md)
* [Configure the push channel](push-configuration.md)
* [Push notification report](../reports/journey-global-report-cja-push.md#track-link-url-push)
* [Create a push notification](create-push.md)

{{$include /help/_includes/do-not-localize/push/ai-augmented-mobile-onboarding-wf.md}}
