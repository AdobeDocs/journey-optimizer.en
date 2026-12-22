---
title: Brand alignment
description: Learn how to create, validate, and manage on-brand content using brand score.
topic: Content Management, Artificial Intelligence
role: User
level: Beginner, Intermediate
exl-id: 01e74670-7431-4791-b98c-12278e6d3332
TQID: https://experienceleague.adobe.com/hs1F6tz-XHYH6u8jO4kspRcX-ftY-SwilqMfcaLhTfg
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: dc22c819-3f29-4e91-8b7d-5c6719831141
    internal-label: Content management
  - id: fe338112-e2ce-4876-8989-fc4d497613f1
    internal-label: Email
subfeature_v2:
  - id: ea4139d9-3405-4b34-ad6e-c3ca120cc269
    internal-label: Multilingual content
  - id: ee5bb250-0884-4d71-86eb-d8489e8bcadd
    internal-label: Email design
  - id: fb9a80eb-bebc-492f-a0e9-584595621ebb
    internal-label: Publish
role_v2:
  - id: b69b2659-1057-424e-8fc5-ed9e016dc554
    internal-label: User
level_v2:
  - id: b5a62a22-46f7-4f0d-b151-3fc640bef588
    internal-label: Intermediate
  - id: e8ccd51f-da0d-4e3b-939b-e30d5ebb1ea5
    internal-label: Beginner
topic_v2:
  - id: bbbea26f-9621-49eb-9ab8-e06fb3bbce8c
    internal-label: Artificial intelligence
  - id: e1e0219c-f879-479f-8427-888ed2a6e9c2
    internal-label: Insights
---
# Brand alignment {#brands-score}

>[!BEGINSHADEBOX]

**On this page:** Learn how to validate your email content against your brand guidelines and assess overall content quality using brand alignment scores in Adobe Journey Optimizer.

>[!ENDSHADEBOX]

>[!CONTEXTUALHELP]
>id="ajo_brand_score"
>title="Brand Alignment score"
>abstract="Your Brand Alignment score measures how well your content adheres to your brand's guidelines, ensuring consistency in colors, fonts, logo, imagery and writing style."

>[!CONTEXTUALHELP]
>id="ajo_brand_colors"
>title="Colors score"
>abstract="Colors score"

>[!CONTEXTUALHELP]
>id="ajo_brand_fonts"
>title="Fonts score"
>abstract="Fonts score"

>[!CONTEXTUALHELP]
>id="ajo_brand_logos"
>title="Logos score"
>abstract="Logos score"

>[!AVAILABILITY]
>
>You must agree to the [user agreement](https://www.adobe.com/legal/licenses-terms/adobe-dx-gen-ai-user-guidelines.html){target="_blank"} before you can use Generate Content in Adobe Journey Optimizer. For more information, contact your Adobe representative.

The Brand Alignment feature helps you create, review, and manage content that adheres to your brand guidelines. It ensures consistency in tone, messaging, and visual identity across your email campaigns, while also serving as a quality check before your content goes live.

## Validate your content with brand alignment {#validate-content}

Once [your brand is set up and published](brands.md), assess your brand alignment score directly within your email campaign to ensure your content aligns with your brand guidelines:

1. Create your [email campaign](../campaigns/create-campaign.md).

1. Open the **[!UICONTROL Brand Alignment]** menu in the Email Designer.
    
    Your content is automatically evaluated against your default brand. [Learn how to assign a default brand](brands.md).

    ![Brand alignment button in the Email Designer right-hand menu](assets/brand-score-1.png)

1. To evaluate using a different brand, select it from the **[!UICONTROL Brand]** drop-down menu and click **[!UICONTROL Evaluate score]**.

    ![Content review pane with the Brand drop-down and Evaluate scores button](assets/brand-score-2.png)

1. Browse through the **[!UICONTROL Writing style]** or **[!UICONTROL Visual content]** to see more insights into your score.

    ![Brand alignment and Content quality scores in the Content review pane](assets/brand-score-3.png)

1. Click the ![Full screen icon for detailed insights](assets/do-not-localize/Smock_FullScreen_18_N.svg "Full screen") icon to see more insights into your score.

    ![Fullscreen button in the Writing style alignment score pane](assets/brand-score-5.png)

1. Select any flagged guideline to view specific feedback and suggestions. Brand alignment evaluates the following categories:

    * **[!UICONTROL Writing style]**:
        * **[!UICONTROL Brand communication style]**: Defines the personality and emotional tone to ensure consistent brand voice across all channels.
        * **[!UICONTROL Brand messaging standards]**: Structural and formatting rules for effective marketing and promotional text.
        * **[!UICONTROL Legal compliance standards]**: Ensures all communications comply with legal requirements, including text placement and compliance checklists.

    * **[!UICONTROL Visual content]**:
        * **[!UICONTROL Photography standards]**: Requirements for photographic content, including resolution, composition, lighting, and file formats.
        * **[!UICONTROL Illustration standards]**: Style parameters, line weights, color usage, and file format requirements for illustrations.
        * **[!UICONTROL Icon standards]**: Specifications for icon design, including grid systems, stroke weights, and sizing for uniformity.
        * **[!UICONTROL Usage guidelines]**: Best practices for image selection, placement, and context to maintain brand identity.



    ![Brands dialog with specific feedback on a selected guideline and the email preview](assets/brand-score-4.png)

1. Edit your content based on the recommendations to improve brand alignment.

1. Manually re-evaluate the content after making changes to refresh your alignment score.

## Validate your content quality {#validate-quality}

>[!NOTE]
>
>Content quality evaluation is independent of brand guidelines. Even if a brand is selected in the drop-down menu, its guidelines are not applied to the quality check. The brand selection is only relevant for brand alignment scoring.

In addition to brand alignment, you can assess general content quality to identify potential issues with readability, content cohesiveness, and effectiveness, independent of your brand guidelines.

To evaluate your content quality:

1. Create your [email campaign](../campaigns/create-campaign.md).

1. Open the **[!UICONTROL Brand Alignment]** menu in the Email Designer.

    ![Brand alignment button in the Email Designer right-hand menu](assets/brand-score-1.png)

1. Click **[!UICONTROL Evaluate score]** to generate both brand alignment and content quality scores.

    ![Content review pane with the Brand drop-down and Evaluate scores button](assets/brand-score-2.png)

1. Navigate to the **[!UICONTROL Overall quality]** tab to review your content quality insights and recommendations.

    ![Overall quality entry in the Content quality section of the Content review pane](assets/brand-score-6.png)

1. Click the ![Full screen icon for detailed insights](assets/do-not-localize/Smock_FullScreen_18_N.svg "Full screen") icon for a detailed view of your quality score.

    ![Fullscreen button in the Content quality alignment score pane](assets/brand-score-7.png)

1. Select any flagged item to view specific feedback and actionable suggestions for improvement. Scores are based on the following categories:

    * **[!UICONTROL CTA effectiveness]**: Evaluates how well your call-to-action motivates readers to take the desired action.
    * **[!UICONTROL Subject Line]**: Assesses clarity, relevance, and attention-grabbing quality to encourage email opens.
    * **[!UICONTROL Readability]**: Measures how easy and engaging your content is for readers to understand.
    * **[!UICONTROL Spam Check]**: Identifies common spam triggers that may impact deliverability.
    * **[!UICONTROL Content Cohesiveness]**: Ensures your content flows smoothly and stays on topic.
    * **[!UICONTROL Proofreading]**: Checks for spelling, grammar, and clarity issues.

    ![Brands dialog with Content quality categories and feedback on a flagged text](assets/brand-score-8.png)

1. Edit your content based on the recommendations to enhance readability, content cohesiveness, and overall quality.

1. Click **[!UICONTROL Re-evaluate score]** after making changes to refresh your quality score.

>[!BEGINSHADEBOX]

![Coworker icon](../start/assets/coworker-icon.png){width="20"} **Ask Coworker** - If you have access to Coworker, you can also check content for brand voice, editorial quality, accessibility, and compliance with the **Check Content Readiness** skill.

Try this prompt: *Is this email copy ready to send? Check brand voice, clarity, accessibility, and compliance.*

[Explore Coworker skills for content management](content-management-coworker-skills.md#ce-channel-content)

>[!ENDSHADEBOX]

## How-to video {#video}

The video below shows how to create and customize your own brands to clearly define your visual and verbal identity across communications.

+++ See video

>[!VIDEO](https://video.tv.adobe.com/v/3470544/?learn=on)

+++

{{$include /help/_includes/do-not-localize/content-management/ai-augmented-brands-score.md}}
