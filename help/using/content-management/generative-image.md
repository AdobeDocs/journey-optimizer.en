---
solution: Journey Optimizer
product: journey optimizer
title: Generate images with AI
description: Learn how to generate images with Generate Content in Journey Optimizer.
feature: Content Assistant
topic: Content Management, Artificial Intelligence
role: User
level: Beginner
exl-id: f0585411-c862-45f2-9a10-d8a72497c533
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: dc22c819-3f29-4e91-8b7d-5c6719831141
    internal-label: Content management
subfeature_v2:
  - id: d6e0d39b-5df3-4c72-8263-fd834397ee97
    internal-label: AI content generation
  - id: f659587f-8bf8-5d99-be43-652c46ebaa44
    internal-label: Content Assistant
role_v2:
  - id: b69b2659-1057-424e-8fc5-ed9e016dc554
    internal-label: User
level_v2:
  - id: e8ccd51f-da0d-4e3b-939b-e30d5ebb1ea5
    internal-label: Beginner
---
# Generate images with AI {#generative-image}

>[!BEGINSHADEBOX]

**On this page:** Learn how to use AI in Adobe Journey Optimizer to generate, refine, and select on-brand images for your email, web, landing page, and push notification content.

>[!ENDSHADEBOX]

>[!IMPORTANT]
>
>Before you start using this capability, read our related [Guardrails and Limitations](gs-generative.md#generative-guardrails).
><br/>
>
>You must agree to a [user agreement](https://www.adobe.com/legal/licenses-terms/adobe-dx-gen-ai-user-guidelines.html) before you can use Generate Content in Journey Optimizer. For more information, contact your Adobe representative.

Use AI to generate compelling visual content that enhances your messages across email, web, landing pages, and push notifications. Generate Content helps you optimize and improve your assets, ensuring a more user-friendly and engaging experience for your audience.

## For Email and Web Channels {#email-web-channels}

Generate Content can generate complete visual experiences for your email campaigns, web experiences, and landing pages. This capability allows you to produce on-brand, attention-grabbing images that resonate with your audience across digital touchpoints.

### Access and configure {#access-configure}

To start generating images with Generate Content, first set up your campaign or journey and open the content editor. Follow the steps below to prepare your workspace and access the Generate Content panel.

1. Create and configure your campaign or journey:
   * **Email**: After creating and configuring your email campaign, click **[!UICONTROL Edit content]**. [Learn more](../email/create-email.md)
   * **Web**: After creating and configuring your web page, click **[!UICONTROL Edit web page]**. [Learn more](../web/create-web.md)
   * **Landing Page**: After creating and configuring your landing page, click **[!UICONTROL Open designer]**. [Learn more](../landing-pages/create-lp.md)

1. Select the asset you want to change with Generate Content.

1. From the right-hand menu, select **[!UICONTROL Generate Content]** (or **[!UICONTROL Show Content Assistant]** for web).

    ![Image asset selected and Generate Content panel opened](assets/image-genai-1.png){zoomable="yes"}

### Generate image {#generate-content}

Learn how to craft effective prompts and configure image settings to generate visually compelling images with Generate Content. Customize parameters such as aspect ratio, visual intensity, and lighting to create images that align with your brand and campaign objectives.

1. Enable the **[!UICONTROL Reference style]** option for Generate Content to personalize new content based on the reference content. You can also upload an image to add context to your variation.

1. Select your **[!UICONTROL Brand]** to ensure AI-generated content aligns with your brand specifications. [Learn more](brands.md) on Brands.

1. Fine tune the content by describing what you want to generate in the **[!UICONTROL Prompt]** field. 

    If you are looking for assistance in crafting your prompt, access the **[!UICONTROL Prompt Library]** which provides a diverse range of prompt ideas to improve your campaigns.

    ![Generate Content image generation panel with options](assets/image-genai-2.png){zoomable="yes"}

1. Tailor your prompt with the **[!UICONTROL Image settings]** option:

    * **[!UICONTROL Mode]**: How images are sourced from your Digital Asset Management library and reference content. [Learn more](generative-uc.md#image-mode)
        * **[!UICONTROL Assets]**: Uses matching images from the Digital Asset Management as reference content, otherwise add reference content manually.
        * **[!UICONTROL Balanced]**: Reference content first, then AI if needed.
        * **[!UICONTROL Creative]**: Generative AI without relying directly on the Digital Asset Management.
    * **[!UICONTROL Generative model]**: Select from the ready-to-use **[!UICONTROL Adobe model]**, the **[!UICONTROL Partner model]** for specialized capabilities, or **[!UICONTROL Custom models]** trained on your brand assets. [Learn more](generative-models.md). To use the partner (**Gemini**) model with **text overlays** on generated images, see [Use Gemini as generative model for text-overlay image](generative-uc.md#generative-gemini).
    * **[!UICONTROL Aspect ratio]**: This determines the width and height of the asset. You have the option to choose from common ratios such as 16:9, 4:3, 3:2, or 1:1, or you can enter a custom size.
    * **[!UICONTROL Content type]**: This categorizes the nature of the visual element, distinguishing between different forms of visual representation such as photos, graphics, or art.
    * **[!UICONTROL Visual intensity]**: You can control the image's impact by adjusting its intensity. A lower setting (2) will create a softer, more restrained appearance, while a higher setting (10) will make the image more vibrant and visually powerful.
    * **[!UICONTROL Color & tone]**: The overall appearance of the colors within an image and the mood or atmosphere it conveys.
    * **[!UICONTROL Lighting]**: This refers to the lightning present in an image, which shapes its atmosphere and highlights specific elements.
    * **[!UICONTROL Composition]**: This refers to the arrangement of elements within the frame of an image

        ![Image settings panel with controls](assets/image-genai-4.png){zoomable="yes"}

1. From the **[!UICONTROL Reference content]** menu, click **[!UICONTROL Upload file]** to add any brand asset which contains content that can provide additional context to Generate Content or select a previously uploaded one.

    Previously uploaded files are available in the **[!UICONTROL Uploaded reference content]** drop-down. Simply toggle the assets you wish to include in your generation.

1. Once you are satisfied with your prompt configuration, click **[!UICONTROL Generate]**.

### Refine and finalize {#refine-finalize}

After generating image variations, you can review the results, check brand alignment, edit in Adobe Express, and select the best option for your content.

1. Browse the **[!UICONTROL Variation suggestions]** to find the desired asset.

1. Click the percentage icon to view your **[!UICONTROL Brand Alignment Score]** and identify any misalignments with your brand.

    Learn more on [Brand alignment score](brands-score.md).

    ![Brand alignment score for variations](assets/image-genai-6.png){zoomable="yes"}

1. Click **[!UICONTROL Preview]** to view a full-screen version of the selected variation or **[!UICONTROL Apply]** to replace your current content.

1. Navigate to the **[!UICONTROL Refine]** option within the **[!UICONTROL Preview]** window to access additional customization features:

    * **[!UICONTROL Generate Similar]** to view related images to this variant.
    * **[!UICONTROL Edit in Adobe Express]** to further customize your asset. 

        [Learn more on Adobe Express integration](../integrations/express.md)

    * **[!UICONTROL Save]** to store the assets for later access.

        ![Refine options showing available actions](assets/image-genai-5.png){zoomable="yes"}

1. Click **[!UICONTROL Select]** once you found the appropriate content.

1. After defining your message content, use either simulation method to control the rendering and check personalization settings: click **[!UICONTROL Simulate content]** to test content variations with sample input data or AI auto-generation, or click **[!UICONTROL Simulate content]**, then select **[!UICONTROL Simulate content (AEP profiles)]** from the dropdown to preview with test profiles. [Learn more](../content-management/preview-test.md)

1. Review and activate your content:
   * **Email**: When you have defined your content, audience and schedule, you are ready to prepare your email campaign. [Learn more](../campaigns/review-activate-campaign.md)
   * **Web**: Once you defined your web campaign settings and edited your content as desired, you can review and activate your web campaign. [Learn more](../web/create-web.md#activate-web-campaign)
   * **Landing Page**: Once your landing page is ready, you can publish it to make it available for use in a message. [Learn more](../landing-pages/create-lp.md#publish-landing-page)

## For mobile channels {#mobile-channels}

Generate Content enables you to generate engaging images for push notifications, helping you create visually compelling mobile communications that capture attention and resonate with your audience.

### Access and configure {#mobile-access-configure}

To use Generate Content for push notifications, you will need to set up your push delivery and navigate to the content editor. These steps will guide you through creating your delivery and accessing the Generate Content features.

1. After creating and configuring your push notification delivery, click **[!UICONTROL Edit content]**.

    For more information on configuring your push delivery, refer to [this page](../push/create-push.md).

1. Personalize your push notification as needed. [Learn more](../push/design-push.md)

1. Access the **[!UICONTROL Show Generate Content]** menu.

    ![Show AI Assistant button in the Content tab of a push notification](assets/push-genai-1.png){zoomable="yes"}

### Generate image {#mobile-generate-content}

After accessing Generate Content, you can adjust the generation settings to create images that align with your brand and support your push notification objectives. Configure the prompt and image parameters to generate visuals optimized for mobile displays.

1. Select your **[!UICONTROL Brand]** to ensure AI-generated content aligns with your brand specifications. [Learn more](brands.md) on Brands.

1. Fine tune the content by describing what you want to generate in the **[!UICONTROL Prompt]** field. 

    If you are looking for assistance in crafting your prompt, access the **[!UICONTROL Prompt Library]** which provides a diverse range of prompt ideas to improve your campaigns.
    
    ![Generate Content image generation for push](assets/push-gen-img.png){zoomable="yes"}

1. Select **[!UICONTROL Image]** as the field to generate.

1. Choose your **[!UICONTROL Image settings]**:

    * **[!UICONTROL Mode]**: How images are sourced from your Digital Asset Management library and reference content. [Learn more](generative-uc.md#image-mode)
        * **[!UICONTROL Assets]**: Uses matching images from the Digital Asset Management as reference content, otherwise add reference content manually.
        * **[!UICONTROL Balanced]**: Reference content first, then AI if needed.
        * **[!UICONTROL Creative]**: Generative AI without relying directly on the Digital Asset Management.
    * **[!UICONTROL Generative model]**: Select from the ready-to-use **[!UICONTROL Adobe model]**, the **[!UICONTROL Partner model]** for specialized capabilities, or **[!UICONTROL Custom models]** trained on your brand assets. [Learn more](generative-models.md). To use the partner (**Gemini**) model with **text overlays** on generated images, see [Use Gemini as generative model for text-overlay image](generative-uc.md#generative-gemini).
    * **[!UICONTROL Content type]**: This categorizes the nature of the visual element, distinguishing between different forms of visual representation such as photos, graphics, or art.
    * **[!UICONTROL Visual intensity]**: You can control the image's impact by adjusting its intensity. A lower setting (2) will create a softer, more restrained appearance, while a higher setting (10) will make the image more vibrant and visually powerful.
    * **[!UICONTROL Color & tone]**: The overall appearance of the colors within an image and the mood or atmosphere it conveys.
    * **[!UICONTROL Lighting]**: This refers to the lightning present in an image, which shapes its atmosphere and highlights specific elements.
    * **[!UICONTROL Composition]**: This refers to the arrangement of elements within the frame of an image

        ![Generate Content image generation for push](assets/push-gen-img-3.png){zoomable="yes"}

1. From the **[!UICONTROL Reference content]** menu, click **[!UICONTROL Upload file]** to add any brand asset which contains content that can provide additional context to Generate Content or select a previously uploaded one.

    Previously uploaded files are available in the **[!UICONTROL Uploaded reference content]** drop-down. Simply toggle the assets you wish to include in your generation.

1. Once your prompt is ready, click **[!UICONTROL Generate]**.

### Refine and finalize {#mobile-refine-finalize}

After generating image variations for your push notifications, you can fine-tune the results to ensure they meet your exact requirements. Review the brand alignment, edit in Adobe Express if needed, and select the best image for your mobile campaign.

1. Browse through the generated **[!UICONTROL Variations]**.

1. Click the percentage icon to view your **[!UICONTROL Brand Alignment Score]** and identify any misalignments with your brand.

    Learn more on [Brand alignment score](brands-score.md).

    ![Brand alignment score for variations](assets/push-gen-img-2.png){zoomable="yes"}

1. Click **[!UICONTROL Preview]** to view a full-screen version of the selected variation or **[!UICONTROL Apply]** to replace your current content.

1. Open the **[!UICONTROL Brand Alignment]** tab to see how your content aligns with your [brand guidelines](brands.md).

1. Click **[!UICONTROL Select]** once you found the appropriate content.

When you have defined your content, audience and schedule, you are ready to prepare your push campaign. [Learn more](../campaigns/review-activate-campaign.md)

>[!BEGINSHADEBOX]

![Coworker icon](../start/assets/coworker-icon.png){width="20"} **Ask Coworker** - If you have access to Coworker, you can also generate and adjust images with the **Generate Image** skill.

Try this prompt: *Generate a premium hero image for this spring-sale email using the approved brand direction.*

[Explore Coworker skills for content management](content-management-coworker-skills.md#ce-channel-content)

>[!ENDSHADEBOX]

{{$include /help/_includes/do-not-localize/content-management/ai-augmented-generative-image.md}}
