---
solution: Journey Optimizer
product: journey optimizer
title: Manage brand
description: Learn how to create and manage your generative models
topic: Content Management
role: User
level: Beginner, Intermediate
exl-id: 9ef6b02c-0a17-4b46-bcd3-8e922eef059a
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: dc22c819-3f29-4e91-8b7d-5c6719831141
    internal-label: Content management
subfeature_v2:
  - id: d6e0d39b-5df3-4c72-8263-fd834397ee97
    internal-label: AI content generation
role_v2:
  - id: b69b2659-1057-424e-8fc5-ed9e016dc554
    internal-label: User
level_v2:
  - id: e8ccd51f-da0d-4e3b-939b-e30d5ebb1ea5
    internal-label: Beginner
  - id: b5a62a22-46f7-4f0d-b151-3fc640bef588
    internal-label: Intermediate
---
# Create and manage generative models {#generative-models}

>[!BEGINSHADEBOX]

**On this page:** Learn how to add, configure, and manage the built-in, partner, and custom Firefly generative models used for AI image generation in Adobe Journey Optimizer.

>[!ENDSHADEBOX]

Expand your AI image creation capabilities with built-in models, custom Firefly models, and third-party image generation providers to meet your specific needs and improve brand alignment.

Choose the right model for your needs:

- **[!UICONTROL Adobe model]**, powered by Firefly Image Model 4, is provided out of the box and ready to use for immediate image generation without additional setup.
- **[!UICONTROL Partner model]**, powered by Gemini 2.5 Flash, offers specialized capabilities for specific use cases. For a step-by-step workflow that uses **Gemini** with **text overlays** on images in Generate Content, see [Use Gemini as generative model for text-overlay image](generative-uc.md#generative-gemini).
- **[!UICONTROL Custom models]** are brand-specific models trained on your own assets and added by your organization.

    Learn more on **[!UICONTROL Custom models]** in [Adobe Firefly documentation](https://helpx.adobe.com/firefly/web/work-with-enterprise-features/train-custom-models/custom-models-overview.html).

Once configured, you can select any of your generative models when creating images in your content. [Learn more about generating images](generative-image.md).

## Manage generative models

Manage your generative models from a centralized location. View all available models, filter and search to find specific ones, and configure their settings for your brands.

1. From the **[!UICONTROL Brands]** menu, select the **[!UICONTROL Generative models]** tab.

    ![Generative models tab of the Brands page with the list of models](assets/gen-model-manage-1.png){zoomable="yes"}

1. Click the ![Filter](assets/do-not-localize/Smock_Filter_18_N.svg) icon to access the filter menu. Filter models by **[!UICONTROL Type]** or **[!UICONTROL Status]**.

    ![Filter menu on the Generative models tab of the Brands page](assets/gen-model-manage-2.png){zoomable="yes"}

1. Use the search bar to find a specific generative model by name.

1. Click the ![More actions](assets/do-not-localize/Smock_More_18_N.svg) icon to access the advanced menu, where you can enable or disable your model, or delete it.

    Note that only **[!UICONTROL Custom models]** can be deleted.

    ![Advanced menu for a custom model in the Generative models list](assets/gen-model-manage-6.png){zoomable="yes"}

1. Click **[!UICONTROL Add model]** to create a new generative model from scratch.

You can now select any of your generative models when creating images in your content. [Learn more about generating images](generative-image.md).

## Add a generative model

>[!IMPORTANT]
>
>Creating custom Firefly models requires a Firefly ETLA agreement. 

Custom Firefly models are brand-specific AI models trained on your own assets, enabling you to generate images that align precisely with your brand identity, style, and visual guidelines. 

By creating custom Firefly model providers, you can expand your AI capabilities beyond the default models and ensure that generated content consistently reflects your brand's unique aesthetic and requirements.

➡️ [Learn how to train your custom model](https://helpx.adobe.com/firefly/web/work-with-enterprise-features/train-custom-models/train-firefly-custom-models.html)

1. From the **[!UICONTROL Brands]** menu, access the **[!UICONTROL Generative Models]** tab and click **[!UICONTROL Add model]**.

    ![Add model button on the Generative models tab of the Brands page](assets/gen-model-manage-4.png){zoomable="yes"}

1. Enter a **[!UICONTROL Name]** for your model.

1. Enter your **[!UICONTROL Model ID]**.

    +++ Find your Firefly model ID

    1. Access the Firefly website and navigate to your trained models.
    1. Access the [Preview & test](https://helpx.adobe.com/firefly/web/work-with-enterprise-features/train-custom-models/train-firefly-custom-models.html#preview-and-test) menu.
    1. In the URL, locate the value after `customModelId=`. Copy this value to use as your model ID.

    For more information, refer to the [Firefly custom models documentation](https://helpx.adobe.com/firefly/web/work-with-enterprise-features/train-custom-models/manage-custom-models.html). 
    
    ![Firefly Text to Image Preview and Test page with the custom model ID in the URL](assets/gen-model-manage-10.png){zoomable="yes"}

    +++

    <br/>

    ![Model id field in the Model details form of the Add model page](assets/gen-model-manage-5.png){zoomable="yes"}

1. Optionally, enter a **[!UICONTROL Description]** to help identify the model.

1. Click **[!UICONTROL Test connection]** to verify the model configuration.

1. Once the connection test is successful, click **[!UICONTROL Save]** to save your model configuration.

     ![Add model page with successful connection test message and the Save button](assets/gen-model-manage-7.png){zoomable="yes"}

1. After saving, your custom model is added to your models list. You can disable or delete it at any time.

     ![Delete and Disable buttons on the details page of a custom model](assets/gen-model-manage-8.png){zoomable="yes"}

<!--
1. Once the connection test is successful, choose whether to enable the model for selected brands.

1. Enable or disable the option to connect the model to all brands.

    If disabled, select which brands this model should be applied to.
-->

Once configured, you can select any of your custom generative models when creating images in your content. [Learn more about generating images](generative-image.md).

![Generative model dropdown in the Image settings with a custom model selected](assets/gen-model-manage-9.png){zoomable="yes"}

{{$include /help/_includes/do-not-localize/content-management/ai-augmented-generative-models.md}}
