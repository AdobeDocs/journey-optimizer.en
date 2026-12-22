---
title: Test email rendering
description: Learn how to test email rendering.
feature: Preview
role: User
level: Beginner
exl-id: fe077a8b-9788-4723-a1e7-32816a879af9
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: dc22c819-3f29-4e91-8b7d-5c6719831141
    internal-label: Content management
subfeature_v2:
  - id: f8d2e9f0-69c9-40cd-890f-71336c8dfff7
    internal-label: Preview
role_v2:
  - id: b69b2659-1057-424e-8fc5-ed9e016dc554
    internal-label: User
level_v2:
  - id: e8ccd51f-da0d-4e3b-939b-e30d5ebb1ea5
    internal-label: Beginner
---
# Test email rendering {#email-rendering}

>[!BEGINSHADEBOX]

**On this page:** Learn how to connect your Litmus account to Adobe Journey Optimizer to test email rendering across popular desktop, mobile, and web-based clients.

>[!ENDSHADEBOX]

You can leverage your **Litmus** account into [!DNL Journey Optimizer] to instantly preview your **email rendering** in popular email clients. You can then ensure your email content looks great and works properly in every inbox.

To check email rendering, follow these steps:

1. From the edit content screen of your message or in the Email Designer, select **[!UICONTROL Simulate content]**. To check rendering with test profiles, select **[!UICONTROL Simulate content (AEP profiles)]** from the dropdown.

1. Select the **[!UICONTROL Render email]** button.

    ![Render email button in the Simulate screen](../email/assets/email-rendering-button.png)

1. Click **Connect your Litmus account** on the upper right section.

    ![Connect your Litmus account link in the Email rendering tab](../email/assets/email-rendering-litmus.png)

1. Enter your credentials and sign in.

    ![Sign in to your Litmus account form in the Email rendering tab](../email/assets/email-rendering-credentials.png)

1. Click the **Run test** button to generate email previews.

1. Check your email content in popular desktop, mobile and web-based clients.

    ![Litmus email previews for popular desktop email clients](../email/assets/email-rendering-previews.png)

>[!CAUTION]
>
>When connecting your **Litmus** account with [!DNL Journey Optimizer], you agree that test messages are sent to Litmus: once sent, these emails are no longer managed by Adobe. As a consequence, Litmus data retention email policy applies to these emails, including personalization data that may be included in these test messages.

{{$include /help/_includes/do-not-localize/content-management/ai-augmented-rendering.md}}
