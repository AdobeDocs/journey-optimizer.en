---
solution: Journey Optimizer
product: journey optimizer
title: Activate High throughput mode for API-triggered campaigns
description: Learn how to activate the High throughput mode for API-triggered campaigns.
feature: Campaigns, API
topic: Content Management
role: Developer
level: Experienced
keywords: campaigns, API-triggered, REST, optimizer, messages
exl-id: 2b3e87dc-097a-4d05-873c-f421d11338c3
TQID: 'https://experienceleague.adobe.com/SwmK1epuhZUf4EWnaLRHTBH-eE1hEV02Z8nqXGtMb6U'
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: d556b755-390a-43f0-be32-a08cf6236126
    internal-label: Configuration
  - id: a653cc2e-bc85-4353-a306-399e5b247978
    internal-label: Journey Optimizer campaigns
  - id: 629f438c-ea49-5ade-aa39-c2a256ff3036
    internal-label: API
subfeature_v2:
  - id: f7479fa1-474b-479d-8c98-f6cee5865a38
    internal-label: API triggered campaigns
  - id: ee67bd4a-25ee-4cdd-9eab-0d7549fde0c6
    internal-label: Campaign management
role_v2:
  - id: ff6a42d2-313e-452e-93a6-792e4fad9ff8
    internal-label: Developer
level_v2:
  - id: d378ca77-2da1-4f39-ad92-1917fe974a38
    internal-label: Experienced
topic_v2:
  - id: e0eb8757-182f-49f3-94a4-1587d16f5094
    internal-label: Personalization
---
# Activate High throughput mode for API-triggered campaigns {#high-throughput}

>[!BEGINSHADEBOX]

**On this page:** Activate High throughput mode for API-triggered campaigns so you can send very large-scale, real-time transactional messages (email and push) at up to 5000 transactions per second without relying on profiles.

>[!ENDSHADEBOX]

High throughput mode is designed for organizations that need **very large-scale, real-time transactional messaging** (up to 5000 transactions per second). Unlike regular API-triggered campaigns, High throughput campaigns operate independently of Adobe Profiles and require a different configuration model.  

This page explains how High throughput campaigns differ from standard API-triggered campaigns, setup requirements, and when to choose each mode.  

## Guardrails & limitations {#guardrails}

* **Access** - Available across all regions except Switzerland for organizations licensed with the High throughput transactional messaging add-on.

* **Channels**: Email and push notifications.

* **Personalization in High throughput campaigns**:  

  * All personalization must be included in the API payload as **contextual data**. [Learn how to personalize content using contextual data](../campaigns/api-triggered-campaign-content.md#contextual) 
  * Profile-based personalization is **not** supported. If profile variables are used, validation errors will occur.  

* **Personalization in High throughput channel configurations** - High throughput channel configurations do **not** support contextual or profile-based personalization.

* **Matching resources** - High throughput campaigns, channel configurations, and IP pools can only be used with each other. Standard and High throughput resources cannot be mixed.

* **API endpoint** - High throughput campaigns use a different endpoint than standard API-triggered campaigns. For details, see [Execute an API triggered campaign](../campaigns/trigger-campaigns.md#trigger).

* **Campaign exclusivity** - High throughput campaigns do not use Adobe Profiles. Messages are delivered whether or not a profile exists.

  Moreover, a campaign cannot be used for both profile-enabled and non-profile use cases. If you need both, create two separate campaigns, and ensure the calling system decides which one to trigger based on the context.

* **Datasets for feedback and tracking** - Feedback and tracking data for High throughput campaigns are stored in dedicated datasets that are not enabled for profiles. As a result, these events are not stitched to profiles, even if a matching profile exists.

  The datasets used are: 

  * **AJO Message Feedback Event Dataset - Non Profile** — used for both email and push feedback.
  * **AJO Email Tracking Experience Event Dataset - Non Profile** — used for email tracking only. A dedicated non-profile tracking dataset for push is not yet available.

* **Throughput allocation** - The throughput provisioned under the High throughput add-on is exclusively reserved for High throughput campaigns. There is no sharing of throughput between standard and High throughput API-triggered campaigns.

* **Unsupported features**:

  * [Message Export](../configuration/message-export.md) and [dynamic subdomains](../email/surface-personalization.md#dynamic-subdomains) are not supported for High throughput.

  * **Personalized PDF attachments** - Not supported when High throughput traffic is routed through the secondary region. [Learn more about personalized PDF attachments](../email/pdf-attachments.md#personalized-attachments)

* **Push notifications**:

  * **Web push** — High throughput web push campaigns run on shared infrastructure and do not benefit from the dedicated capacity reserved for High throughput mobile push.
  * **Payload size** — The maximum payload size is 5 KB.
  * **Denylist behavior** — When a message hits a denylist, delivery feedback is retained but no profile-update feedback is produced. This means denylist responses do not trigger profile updates or token invalidation in Adobe Experience Platform.

For other guardrails and limitations, see [API triggered campaign guardrails](api-triggered-campaigns.md#guardrails).

## Choosing between standard vs. High throughput campaigns

Use this table to decide which API-triggered campaign type fits your use case:  

| Feature / Requirement | Standard API-triggered campaign | High throughput campaign |
| ------------------------ | --------------------------------- | --------------------------- |
| **Availability** | Included in base offering | Requires High throughput transactional messaging add-on. |
| **Throughput** | Up to 500 transactions per second | Up to 5000 transactions per second |
| **Channels** | Email, Mobile message, Push | Email, Push |
| **Personalization** | Profile + contextual in the API payload | Contextual in the API payload only |
| **Profile & stitching** | Exists or gets created with events stitched to profile | No profile |
| **Message volume** | Standard entitlement & message packs | Separate tiered message volumes |
| **Infrastructure** | Standard | Enhanced |
| **Uptime** | 99,9% | 99,99% |
| **Health check API** | Yes | Yes |

In other words:

* Choose **Standard API-triggered** campaigns if:  
  * You do not have High throughput contracted.  
  * Your throughput needs are <500 TPS.  
  * You require personalization based on Adobe Profiles.  
  * You want campaign data stitched to profiles for future targeting.
  * You want to use another channel than Email or Push.

* Choose **High throughput** campaigns if:  
  * You need throughput >500 TPS.  
  * You do not require profile stitching.  
  * You can pass all personalization in the API payload.  
  * You want to use the Email or Push channel.

## Configure High throughput API-triggered campaigns {#configure-high-throughput}

Once the [prerequisite](#prerequisite) is met, you can set up High throughput yourself in the product UI for both channels:

* **Email**: create a dedicated High throughput IP pool, then a High throughput email channel configuration that uses it. [Learn more](#setup-guidelines)
* **Push**: create a High throughput push channel configuration. [Learn more](#setup-push)

>[!CAUTION]
>
>High throughput channel configurations (and, for email, IP pools) can only be used with High throughput API-triggered campaigns. Their type cannot be changed after creation: a standard resource cannot be converted to High throughput, and vice versa.

### Prerequisite {#prerequisite}

After purchasing the **High throughput transactional messaging** add-on, contact Adobe Customer Care or your Adobe representative so that the required backend activation <!--and one-time setup -->can be completed.

>[!NOTE]
>
>You only need to do this once, not for each channel configuration.

## Set up High throughput API-triggered email campaigns {#setup-guidelines}

To configure High throughput email campaigns, follow the steps below.

### Create a dedicated IP pool {#create-ip-pool}

High throughput requires a dedicated IP pool because it is built to maintain high availability and performance across two regions.

When you purchase the High throughput add-on, sending IPs are provisioned in a secondary region, in addition to the IPs allocated to you in your primary region.

* **Failover** - If the primary region becomes unavailable, all High throughput traffic automatically switches to the secondary region, so your transactional messages keep being delivered.
* **IP warm-up** - To make sure the secondary region IPs are ready when needed, part of your High throughput traffic is routed through the secondary region on an ongoing basis. This keeps these IPs warm. Sending from IPs with no sending history could cause internet service providers (ISPs) to reject your emails.

Create the IP pool as follows.

1. Create an IP pool. [Learn how](../configuration/ip-pools.md)

1. Select the **[!UICONTROL Enable high-throughput]** option. 

1. Select one or more secondary region IPs for the dedicated IP pool. This ensures high availability for your High throughput traffic.

    ![IP pool creation screen with the Enable high-throughput option selected](../configuration/assets/ip-pool-high-throughput.png)

The dedicated IP pool is now ready for use with High throughput channel configurations.

### Create a High throughput email channel configuration {#configuration-guidelines}

To prepare an email channel configuration for High throughput campaigns, follow these steps:

1. Create an **email** channel configuration. [Learn how](../configuration/channel-surfaces.md)

1. Select the **[!UICONTROL Transactional]** email type in the **[!UICONTROL Email settings]**.

1. Enable the **[!UICONTROL Create as a High throughput configuration]** toggle.

    ![High throughput email channel configuration](assets/high-throughput-email-config.png)

1. In the **[!UICONTROL IP pool details]** section, select the High throughput IP pool you created. Only High throughput IP pools are listed.

1. Submit the channel configuration.

Your High throughput email channel configuration is now ready for use in a High throughput API-triggered campaign.

>[!NOTE]
>
>When you create a High throughput API-triggered email campaign, only High throughput channel configurations are available for selection.

## Set up High throughput push campaigns {#setup-push}

As with email, you can set up High throughput for push yourself, directly in the interface. To do so, follow the steps below.

1. Create a **push** channel configuration. [Learn how](../push/push-configuration.md#message-preset)

1. Enable the **[!UICONTROL Create as a High throughput configuration]** toggle.

    ![High throughput push channel configuration](assets/high-throughput-push-config.png){width=80%}

1. Select the platform(s) and corresponding App id(s) for your push configuration.

    >[!NOTE]
    >
    >When the High throughput toggle is enabled, [push App id personalization](../push/push-configuration.md#app-id-personalization) is not available.

1. Submit the channel configuration.

Your High throughput push channel configuration is now ready for use in a High throughput API-triggered campaign.

>[!NOTE]
>
>When you create a High throughput API-triggered push campaign, only High throughput channel configurations are available for selection.

{{$include /help/_includes/do-not-localize/campaigns/ai-augmented-api-triggered-high-throughput.md}}
