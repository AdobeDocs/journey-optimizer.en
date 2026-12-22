---
solution: Journey Optimizer
product: journey optimizer
title: Get started with Generate Content in Journey Optimizer
description: Learn to access and work with Generate Content in Journey Optimizer
feature: Content Assistant
topic: Content Management, Artificial Intelligence
role: User
level: Beginner
mini-toc-levels: 1
exl-id: 6e291ce3-f324-4e5d-975b-5229dea4d581
TQID: 'https://experienceleague.adobe.com/lACM3Joa-M9aAfD0YOX4jOndjrcoiLMDAEBdFxgjt8o'
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: ad78185d-8f79-40ad-9bad-cbde74af74ee
    internal-label: Guardrails and limitations
  - id: dc22c819-3f29-4e91-8b7d-5c6719831141
    internal-label: Content management
  - id: fe338112-e2ce-4876-8989-fc4d497613f1
    internal-label: Email
  - id: bb359667-ec7d-4d4b-8663-5850fc219d32
    internal-label: Administration
subfeature_v2:
  - id: fb9a80eb-bebc-492f-a0e9-584595621ebb
    internal-label: Publish
  - id: d6e0d39b-5df3-4c72-8263-fd834397ee97
    internal-label: AI content generation
  - id: e30b0a1a-b594-47b8-af94-1e3a2be6df11
    internal-label: Get started
  - id: f659587f-8bf8-5d99-be43-652c46ebaa44
    internal-label: Content Assistant
role_v2:
  - id: b69b2659-1057-424e-8fc5-ed9e016dc554
    internal-label: User
level_v2:
  - id: e8ccd51f-da0d-4e3b-939b-e30d5ebb1ea5
    internal-label: Beginner
topic_v2:
  - id: bbbea26f-9621-49eb-9ab8-e06fb3bbce8c
    internal-label: Artificial intelligence
  - id: bcc5edb5-84c3-4940-9f84-ed88b6c16274
    internal-label: Experimentation
---
# Get started with Generate Content {#gs-content-assistant}

>[!BEGINSHADEBOX]

**On this page:** Learn how to access Generate Content in Adobe Journey Optimizer, set up the required permissions, and understand the guardrails for generating text and image content.

>[!ENDSHADEBOX]

>[!CONTEXTUALHELP]
>id="ajo_ai_generation_settings"
>title="Generate Content in Journey Optimizer"
>abstract="Once you have crafted and personalized your delivery, you can use AI to edit and refine your content. This feature simplifies the process of personalization and content improvement by allowing you to fine-tune the content by describing what you want to generate."

>[!CONTEXTUALHELP]
>id="ajo_ai_generation_context"
>title="Upload brand asset"
>abstract="The Upload brand asset menu enables you to add any brand asset containing content that can provide additional context for Generate Content in Journey Optimizer, or to select a previously uploaded asset. This option ensures that Generate Content has access to all necessary materials to enhance its functionality and relevance."

>[!CONTEXTUALHELP]
>id="ajo_ai_generation_start"
>title="Adobe Generative AI terms"
>abstract="Access to this feature is subject to your agreement to the Adobe Experience Cloud Generative AI User Guidelines. Please review any output from this feature for accuracy and ensure it is appropriate for your use case."
>additional-url="https://www.adobe.com/legal/licenses-terms/adobe-dx-gen-ai-user-guidelines.html" text="Adobe Generative AI User Guidelines"

>[!INFO]
>
>Immerse yourself in a hands-on experience with [our live feature preview](https://experienceleague.adobe.com/en/apps/journey-optimizer/ai-assistant-content-accelerator){target="_blank"}, designed to let you explore its features firsthand and fully understand its capabilities.


Generate Content in Adobe Journey Optimizer, powered by Microsoft Azure OpenAI and Adobe Firefly, brings proactive content variation suggestions for text and images. This new capability provides a **prompt based text and image generation**. Image generation is managed with Adobe Firefly.

Generate Content supports generation **in multiple languages** enabling you to reach and engage diverse global audiences. Generate Content is available in the following languages:

<table style="table-layout:fixed; margin-top: 0px; margin-bottom: 0px;">
  <tbody>
    <tr style="border: 0;background-color: #FFFFFF;">
      <td>
        <ul>
          <li>Chinese (Hong Kong)</li>
          <li>Chinese (Simplified)</li>
          <li>Chinese (Taiwan)</li>
          <li>Dutch</li>
        </ul>
      </td>
      <td>
        <ul>
          <li>French</li>
          <li>German</li>
          <li>Italian</li>
          <li>Japanese</li>
        </ul>
      </td>
      <td>
        <ul>
          <li>Norwegian</li>
          <li>Portuguese</li>
          <li>Spanish</li>
          <li>Swedish</li>
        </ul>
      </td>
    </tr>
  </tbody>
</table>

Use AI to optimize your message's impact by experimenting with different main titles and images. Generate multiple variants and build an experiment to compare them. Leveraging **Journey Optimizer Content Experiment**, you can define multiple message treatments in order to measure which one performs best for your target audience. You can choose to vary the delivery content, or subject. The message audience is randomly allocated to each treatment to determine which one works best in terms of the specified metric. Learn more about Content Experiment in [this section](../content-management/content-experiment.md).

>[!IMPORTANT]
>
>* Before you start using this capability, read the related [Guardrails and limitations](#generative-guardrails).
>
>
>* You must agree to a [user agreement](https://www.adobe.com/legal/licenses-terms/adobe-dx-gen-ai-user-guidelines.html){target="_blank"} before you can use Generate Content in Adobe Journey Optimizer. For more information, contact your Adobe representative.

## Access Generate Content {#generative-access}

To access Generate Content in Adobe Journey Optimizer, users need to be granted the **Generate Content** permission. [Learn more](../administration/permissions.md)

+++  Learn how to assign Content generation related permissions

To grant a role access to content generation features, follow these steps:

1. In the **Permissions** product, go to the **Roles** tab and select the desired **Role**.

1. Click **Edit** to modify the permissions.

1. Add the **AI Assistant** resource, then select **Generate Content** from the drop-down menu.

    ![AI Assistant resource set to Generate Content in the role editor](assets/gen-ai-role.png){zoomable="yes"}

1. Click **Save** to apply changes.

    Any users already assigned to this role will have their permissions automatically updated.

1. To assign this role to new users, navigate to the **Users** tab within the **Roles** dashboard and click **Add User**.

1. Enter the user's name, email address, or choose from the list, then click **Save**.

1. If the user was not previously created, refer to [this documentation](https://experienceleague.adobe.com/en/docs/experience-platform/access-control/abac/permissions-ui/users).

The user will receive an email with instructions to access your instance.

+++

## Guardrails and limitations {#generative-guardrails}

General guidelines for using Generate Content in Adobe Journey Optimizer for email generation are listed below:

### Supported channels

* Only available for the email, push, web and mobile channels.

### Content quality, prompts, and feedback

* The quality of the generated content is strongly impacted by the marketing objective / prompt you define. Use well defined prompt for the GenAI model to accurately interpret. 
* GenAI content might not always be accurate: please share your feedback so that our engineers can refine the models.
* Make sure to report any problematic outputs using the thumb up, thumb down or flag icons when selecting variants.

### Brand assets

* Upload brand asset to have accurate, on brand content. Else, content is based on publicly available info. The uploaded content can be in the following formats: PDF, JPEG, PNG, or ZIP files (with supported file formats).
* The maximum size for uploaded brand asset is 50MB. Larger files or lots of images can work but the processing time is increased.
* You may upload multiple brand assets, but can leverage only one for a specific generation.

### Email templates and imagery

* Use brand specific or custom template to create your email content using Generate Content in Adobe Journey Optimizer. Email templates with up to 8-10 images are recommended.

### Legal use and transparency

* Your use of Generate Content is subject to the Adobe Experience Cloud Generative AI User Guidelines. [Learn more](https://www.adobe.com/legal/licenses-terms/adobe-dx-gen-ai-user-guidelines.html)
* As part of Adobe's commitment to promote transparency in the use of generative AI tools in media creation, Adobe will apply Content Credentials when content or a project that included a Firefly generated asset is downloaded or exported. [Learn more](https://helpx.adobe.com/firefly/using/content-credentials.html)
<!--* See [Content Credentials in AI Assistant](generative-content-credentials.md) for details on which actions attach Content Credentials and what happens as your content moves.-->

### Generate content for personalization expressions {#ai-assistant-personalization-editor-guardrails}

The following guardrails apply to [Generate content for personalization expressions](generative-personalization-expressions.md) in the [!UICONTROL Personalization Editor] and in the Email Designer.

* **Offer and Experience Decisioning** — Not supported.
* **Favorites** — Not supported.
* **Saved conditions** — Not supported.
* **Adobe Experience Manager Content Fragments** — Not supported.

## Generate content capabilities {#generative-features}

<table style="table-layout:fixed"><tr style="border: 0;">
<td>
<a href="generative-full-content.md">
<img alt="Full content generation" src="assets/do-not-localize/email-genai.jpeg">
</a>
<div>
<a href="generative-full-content.md"><strong>Generate full content</strong></a>
</div>
<p>
</td>
<td>
<a href="generative-text.md">
<img alt="Text generation" src="assets/do-not-localize/text-genai.jpeg">
</a>
<div><a href="generative-text.md"><strong>Generate text</strong></a>
</div>
<p>
</td>
<td>
<a href="generative-image.md">
<img alt="Image generation" src="assets/do-not-localize/image-genai.jpeg">
</a>
<div>
<a href="generative-image.md"><strong>Generate images</strong></a>
</div>
<p></td>
</tr></table>

>[!BEGINSHADEBOX]

![Coworker icon](../start/assets/coworker-icon.png){width="20"} **Ask Coworker** - If you have access to Coworker, you can also generate content for your journey messages with the **Channel Content Create** skill.

Try this prompt: *Generate coordinated email, push, and mobile content for my event-triggered journey.*

[Explore Coworker skills for journeys](../building-journeys/journeys-coworker-skills.md#channel-content-create)

>[!ENDSHADEBOX]

## Additional resources

* **[Generate content use cases](generative-uc.md)** - Learn through use cases how to use Generate Content
* **[Generate content tutorials](https://experienceleague.adobe.com/en/docs/journey-optimizer-learn/tutorials/introduction-to-journey-optimizer/ai-assistant){target="_blank"}** - Explore step-by-step video tutorials on Generate Content features and best practices.

{{$include /help/_includes/do-not-localize/content-management/ai-augmented-gs-generative.md}}
