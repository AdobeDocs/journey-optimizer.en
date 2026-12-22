---
solution: Journey Optimizer
product: journey optimizer
title: Retries
description: Learn how retries are performed before sending an address to the suppression list
feature: Deliverability, Channel Configuration
topic: Administration
role: Admin
level: Experienced
keywords: retries, bounce, soft, optimizer, error
exl-id: 05564a99-da50-4837-8dfb-bb1d3e0f1097
TQID: 'https://experienceleague.adobe.com/msEFNW2-wJiuhGNuJYWWETQC18j1ihcDdmMmJGUMraA'
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: bb359667-ec7d-4d4b-8663-5850fc219d32
    internal-label: Administration
  - id: d556b755-390a-43f0-be32-a08cf6236126
    internal-label: Configuration
  - id: fe338112-e2ce-4876-8989-fc4d497613f1
    internal-label: Email
  - id: b49ca41f-eb7a-4f4b-abeb-a97c06fd0c04
    internal-label: Track and monitor
subfeature_v2:
  - id: cf64c7f6-7428-4ae5-b158-8df9771f38f4
    internal-label: Channel configurations
  - id: a7289281-9ae4-47b1-b8cf-4028b98af776
    internal-label: Deliverability
  - id: 3c5473a1-8c61-58ed-83fe-e928ccbe0743
    internal-label: Channel Configuration
role_v2:
  - id: c66ffd68-0f65-42bb-aa23-b4020f12e0bd
    internal-label: Admin
level_v2:
  - id: d378ca77-2da1-4f39-ad92-1917fe974a38
    internal-label: Experienced
topic_v2:
  - id: eddd9b14-83bd-4ff4-9072-54a4a484abb7
    internal-label: Administration
---
# Retries {#retries}

>[!BEGINSHADEBOX]

**On this page:** Learn how Adobe Journey Optimizer retries soft-bounced email messages, how the error threshold and retry time period work, and how to adjust them before an address is added to the suppression list.

>[!ENDSHADEBOX]

When an email message fails due to a temporary **Soft bounce** error for a given address, several retries are performed. Each error increments an error counter. When this counter reaches the limit threshold, the email address is added to the suppression list.

>[!NOTE]
>
>Learn more about the types of errors in the [Delivery failure types](../reports/suppression-list.md#delivery-failures) section.

In the default configuration, the threshold is set to 5 errors.

* For the same delivery, at the fifth encountered error within the [retry time period](#retry-duration), the address is suppressed.

* If there are different deliveries and two errors occur at least 24 hours apart, the error counter is incremented upon each error and the address is also suppressed at the fifth attempt. Errors are cumulative for each address.

If a delivery is successful after a retry, the error counter of the address is reinitialized.

For example:

* You send an email on Monday with a retry time period set to 24 hours. The `emma.jones@mail.com` address fails to be delivered. The email is retried up to three times, and stops retrying upon reaching the 24-hour retry period.

* You send another email on Wednesday. The `emma.jones@mail.com` address, which already has a three-error count, is also targeted, and again fails to be delivered - twice. Two more errors are accounted for.

Provided no other delivery was attempted and successful between those two emails, the `emma.jones@mail.com` address is added to the suppression list given the cumulative impact of 3 + 2 errors.

## Retry threshold edition {#edit-retry-threshold}

>[!CONTEXTUALHELP]
>id="ajo_admin_suppression_list_bounces"
>title="Update the retry threshold"
>abstract="If the default value does not suit your needs, you can modify the allowed number of consecutive soft bounces. When the retry counter reaches the error threshold for a specific email address, this address is added to the suppression list."
<!--
>additional-url="https://experienceleague.adobe.com/docs/journey-optimizer/using/reporting/deliverability/suppression-list.html" text="Understand the suppresion list"
-->

In case the default value of 5 does not suit your needs, you can modify the error threshold following the steps below.

1. Go to **[!UICONTROL Channels]** > **[!UICONTROL Email settings]** > **[!UICONTROL Suppression list]**.

1. Select the **[!UICONTROL Edit suppression rules]** button.

    ![Edit suppression rules button on the Suppression List page](assets/suppression-list-edit-retries.png)

1. Edit the allowed number of consecutive soft bounces according to your needs.

    ![Number of soft bounces field in the Edit suppression rules page](assets/suppression-list-edit-soft-bounces.png)

    You must enter an integer value between 1 and 20, meaning that the minimum number of retries is 1 and the maximum number is 20.

    >[!CAUTION]
    >
    >Any value higher than 10 may cause deliverability reputation issues, as well as IP throttling or blocklisting by ISPs. [Learn more about deliverability](../reports/deliverability.md)

## Retry time period {#retry-duration}

The **retry time period** is the timeframe in which any email message of the delivery that encountered a temporary error or soft bounce will be retried.

By default, retries will be performed for **3.5 days** (or **84 hours**) from the time the message was added to the email queue.

However, to ensure that retry attempts are not performed anymore when no longer needed, you can change this setting according to your needs when creating or editing a [channel configuration](channel-surfaces.md) applying to the email channel.

For example, you may set the retry period to 24 hours for a transactional email relating to password reset and containing a link valid for only a day. Similarly, for a midnight sale, you may want to define a retry period of 6 hours.

>[!NOTE]
>
>The retry period cannot exceed 84 hours. The minimum retry period is 6 hours for marketing emails and 10 minutes for transactional emails.

Learn how to adjust the email retry parameters when creating a channel configuration in [this section](../email/email-settings.md#email-retry).

{{$include /help/_includes/do-not-localize/configuration/ai-augmented-retries.md}}
