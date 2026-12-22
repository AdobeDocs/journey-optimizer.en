---
solution: Journey Optimizer
product: journey optimizer
title: Coworker for content management
description: Discover the CX Enterprise Coworker content management tools available to discover, create, and manage Journey Optimizer content assets, with in-depth guidance and sample prompts.
feature: Overview
topic: Artificial Intelligence
role: User
level: Beginner
mini-toc-levels: 1
exl-id: 9f23a6f5-7221-4f87-95cd-047955ca33d5
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: dc22c819-3f29-4e91-8b7d-5c6719831141
    internal-label: Content management
  - id: bb359667-ec7d-4d4b-8663-5850fc219d32
    internal-label: Administration
subfeature_v2:
  - id: d595a60b-bcf5-4a63-a189-66a0be755cc7
    internal-label: Templates
  - id: fdac7813-bd56-47ae-9f6d-fa94ad1c5dee
    internal-label: Overview
role_v2:
  - id: b69b2659-1057-424e-8fc5-ed9e016dc554
    internal-label: User
level_v2:
  - id: e8ccd51f-da0d-4e3b-939b-e30d5ebb1ea5
    internal-label: Beginner
---

# Coworker for content management {#content-management-coworker-skills}

>[!BEGINSHADEBOX]

**On this page:** See what Coworker can do for your content, with prompts to try for each skill.

>[!ENDSHADEBOX]

Ask Coworker to find, create, or update your templates, fragments, and landing pages. Coworker also plans, writes, and reviews on-brand copy and images for your channels, then saves the result in Journey Optimizer. New to Coworker? Start with [Use Coworker in Journey Optimizer](../start/coworker.md).

| Skill | What it does |
| --- | --- |
| [Content Management tools](#content-management) | Finds, creates, and updates templates, fragments, landing pages, and inline message content. |
| [Channel Content](#ce-channel-content) | Plans, writes, reviews, and saves on-brand copy and images across channels. |

## Content Management tools {#content-management}

>[!AVAILABILITY]
>
>Content Management is available for all customers who have access to Coworker.

Find and manage your content templates, fragments, landing pages, and the inline message content of journey and campaign actions, from "tell me about my content" to "go build, update, and publish it", without leaving the conversation.

| You want to | Ask Coworker |
| --- | --- |
| Browse your content | *List my email content templates.* |
| Inspect an asset | *Get the details of landing page page-123.* |
| See the content of a campaign or journey action | *What content is configured for the email variant of the action node in campaign camp-789?* |
| Create a template | *Create an email template named Summer Sale with this HTML content.* |
| Replace the content of a template | *Update template abc-123 with this new HTML body.* |
| Create a fragment | *Create an HTML fragment named Promo Banner with this markup.* |
| Clone a fragment | *Clone fragment abc-123 as Promo Banner - Summer (Variant B).* |
| Publish a fragment | *Publish fragment frag-456.* |
| Update the message of a campaign or journey action | *Update the email variant of the action node in campaign camp-789 with this new content.* |

>[!BEGINSHADEBOX]

**Good to know:**

* **Tips**: give the ID of the template, fragment, landing page, campaign, or journey when you ask to get, update, clone, or publish a specific asset. When you create a template or fragment, say which channel or content type you want: email, HTML fragment, or expression fragment.
* Update operations replace the content in full, so include the complete HTML body or variant content in your prompt.
* Review a fragment's content after you create or update it, before you ask Coworker to publish it.
* Content Management is powered by 15 read and write-capable MCP tools for Journey Optimizer content.
* For the manual steps, see [Access content templates](access-content-templates.md#access), [Create template from scratch](create-content-templates.md#create-template-from-scratch), [Edit and delete content templates](access-content-templates.md#edit), [Access fragments](manage-fragments.md#access-fragments), [Create a fragment](create-fragments.md), [Edit a fragment](manage-fragments.md#edit-fragments), [Access landing pages](../landing-pages/manage-lp.md#access-landing-pages), [Edit the Action campaign content](../campaigns/campaign-content.md), and [Add a built-in channel action to a journey](../building-journeys/journey-action.md#add-action).

>[!ENDSHADEBOX]

## Channel Content {#ce-channel-content}

>[!AVAILABILITY]
>
>Channel Content is available for all customers who have access to CX Coworker. Generating images with a custom, brand-trained model requires production access to Firefly Services.

Give Coworker a brief, a journey, a campaign, or a prompt: it turns it into planned, on-brand copy and images across channels, locales, audiences, and variants, including final, accessible, assembled email HTML. Coworker can also explore the strategy, check the content for readiness, revise it, and save it back to Journey Optimizer or another supported activation solution.

| You want to | Ask Coworker |
| --- | --- |
| Run the whole authoring process | *Run full content authoring for our Fall Sale email campaign from this brief, then review and save the final HTML.* |
| Explore campaign directions | *Give me three campaign directions for this launch before we choose one.* |
| Turn a brief into writing requirements | *Turn this brief into writing requirements for a warm winback email to lapsed US subscribers: 20% off through Sunday, with CTR as the KPI.* |
| Write a first draft | *Write three subject-line options and preview text for our spring promotion email.* |
| Check that content is ready to send | *Is this email copy ready to send? Check brand voice, clarity, accessibility, and compliance.* |
| Change existing content | *Make the tone warmer while preserving the approved offer and CTA.* |
| Create or adapt an image | *Generate a premium hero image for this spring-sale email using the approved brand direction.* |
| Check how content looks | *How does this email look visually? Check hierarchy, spacing, density, imagery, and the CTA.* |
| Save the approved content | *Save this approved email copy as a solution draft.* |
| Build an email from a Figma design | *Build the final email HTML from this Figma frame; the copy in the design is what should ship.* |
| Apply your brand guidelines | *Pull the writing and visual guidelines for our Acme brand.* |

>[!BEGINSHADEBOX]

**Good to know:**

* Channel Content groups these skills: Orchestrate Content Authoring, Explore Content Strategy, Content Brief, Generate Content, Check Content Readiness, Revise and Regenerate Content, Generate Image, Assess Content Design, Save Channel Content, Build Email from Figma, and Brand Lookup.
* Generate Content creates first drafts only, one message or copy variant for one channel at a time. To change existing content, such as fixing a review finding, adjusting the tone, translating, or swapping a subject line or CTA, ask for a revision.
* Generate Image confirms the plan before applying it. Build Email from Figma is for frames whose copy, layout, and imagery should ship unchanged.
* **Tips**: start with the campaign objective, audience, and channels, and name the touchpoints, locales, audiences, and variants you want in the content plan. Reference your brand kit or voice guidelines, and give the channel character limits.
* Ask for brand, compliance, design, and accessibility reviews before treating content as send-ready, and review generated content before you ask Coworker to save it.
* For the manual steps, see [Generate full content with AI](generative-full-content.md), [Generate text with AI](generative-text.md), [Refine and finalize](generative-text.md#refine-finalize), [Generate images with AI](generative-image.md), [Brand alignment](brands-score.md), [Design accessible content](../email/accessible-content.md#test), [Save content as content template](create-content-templates.md#save-as-template), and [Create & manage your brands](brands.md).

>[!ENDSHADEBOX]

### Before you build emails from Figma {#build-email-from-figma}

To use Build Email from Figma, add a Figma personal access token to your Coworker secrets:

1. Sign in to Coworker and go to **[!UICONTROL Settings]** > **[!UICONTROL Secrets]**.

    ![Coworker Settings dialog with the Secrets tab selected](assets/coworker-1.png){zoomable="yes"}

1. Under **[!UICONTROL Your secrets]**, click **[!UICONTROL Add]**.
1. In **[!UICONTROL Name]**, enter `FIGMA_ACCESS_TOKEN`.
1. Generate a Figma Personal Access Token with at least the **File content: Read-only** scope. [Learn how to generate a Figma personal access token](https://help.figma.com/hc/en-us/articles/8085703771159-Manage-personal-access-tokens#h_01JHJXYMB9CREBR8PB5VJ1Q5ME){target="_blank"}
1. Paste the token into **[!UICONTROL Value]**, then click **[!UICONTROL Save]**.

{{$include /help/_includes/do-not-localize/content-management/ai-augmented-content-management-coworker-skills.md}}
