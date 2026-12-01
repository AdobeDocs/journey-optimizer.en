---
title: Send email proofs
description: Learn how to send email proofs.
feature: Preview, Proofs
role: User
level: Beginner
exl-id: e742c04e-2987-4466-84af-bdaf4d714552
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: dc22c819-3f29-4e91-8b7d-5c6719831141
    internal-label: Content management
subfeature_v2:
  - id: a5683ded-e5d5-4ec6-b9fd-e1b56a94ab96
    internal-label: Proofs
  - id: f8d2e9f0-69c9-40cd-890f-71336c8dfff7
    internal-label: Preview
role_v2:
  - id: b69b2659-1057-424e-8fc5-ed9e016dc554
    internal-label: User
level_v2:
  - id: e8ccd51f-da0d-4e3b-939b-e30d5ebb1ea5
    internal-label: Beginner
---
# Send proofs using test profiles data {#send-proofs}

>[!BEGINSHADEBOX]

**On this page:** Learn how to send email proofs using test profile data so recipients can review rendering, content, and personalization before the message goes to your main audience.

>[!ENDSHADEBOX]

A proof is a specific message that allows you to test a message before sending it to the main audience. Recipients of the proof are in charge of approving the message: rendering, content, personalization settings, configuration.

You can send proofs using either simulation method:

* Click **[!UICONTROL Simulate content]**, then select **[!UICONTROL Simulate content (AEP profiles)]** from the dropdown to send proofs with test profiles.
* Click **[!UICONTROL Simulate content]** to send proofs for content variations created with sample input data or AI auto-generation. [Learn how to send proofs for content variations](../test-approve/simulate-content-variations.md#email-capabilities)

For API-triggered and Action (scheduled) campaigns, you can also send proofs programmatically using the [Simulations API](https://developer.adobe.com/journey-optimizer-apis/references/simulations){target="_blank"}. This is not supported for Orchestrated campaigns.

## Must-read {#must-read}

**Frequency capping rules** - All existing frequency capping rules apply to proofs. If you have set [frequency capping rules](../conflict-prioritization/channel-capping.md) (e.g., maximum sends per profile), these limits also apply when sending proofs. If a test profile has already reached the frequency cap limit, proofs will show as finished but no email will be delivered. For repeated testing, consider using unique test profiles or adjusting frequency caps for proofing scenarios as needed.

**Mirror page** - The link to the mirror page in a proof is not active. Proofs let you review email rendering, content, personalization, and content variations, but not mirror page navigation, since the link only activates once the final message is sent. To confirm mirror page rendering before launch, send the final message to a small, controlled internal audience rather than to your live customer list. [Learn more about mirror pages](../email/message-tracking.md#mirror-page).

**Assets** - Assets and images have specific accessibility rules:

* Assets/Images are accessible in delivered content or proof content for up to 2 years (730 days) since their first publication in any fragment/inline message.
* Re-publishing is required after this expiry period (any time after 730 days) to keep them accessible for another 2 years.
* Any re-publication done within 730 days of the first publication will not extend the expiry of assets/images to the next 730 days.

## Send proofs {#send-proofs-steps}

To send email proofs using test profiles data, you must first select [test profiles](test-profiles.md). Then, follow these steps:

1. In the **[!UICONTROL Simulate]** screen, click the **[!UICONTROL Send proof]** button.

    ![Send proof button in the simulate screen](../email/assets/send-proof-button.png)

1. From the **[!UICONTROL Send proof]** window, type in your recipient's email and click **[!UICONTROL Add]** to send the proof to yourself or members of your organization.

    Note that you can add up to ten recipients for your proof delivery.

    ![Add recipients to the proof delivery](../email/assets/send-proof-add.png)

1. Select the **Test profiles** to use to personalize the message content.

    Each recipient of the proof receives as many messages as the number of selected test profiles. For example, if you added five recipient emails and selected ten test profiles, you will send fifty proof messages. Each recipient will receive ten of them.

1. You can add a prefix to the subject line of the proof if needed. Only alphanumeric characters and special characters such as . - _ ( ) [ ] are allowed as prefix to the subject line.

1. Click **[!UICONTROL Send proof]**.

    ![Select test profiles and send the proof](../email/assets/send-proof-select.png)

1. Back in the **[!UICONTROL Simulate]** screen, click the **[!UICONTROL View proofs]** button to check status.

    ![View proofs button to check delivery status](../email/assets/send-proof-view.png)

It is recommended to send proofs after each modification to the message content.

If sending a proof returns an error code, see [Proof and simulation errors](proof-simulation-errors.md).

{{$include /help/_includes/do-not-localize/content-management/ai-augmented-proofs.md}}
