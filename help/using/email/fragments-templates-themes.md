---
solution: Journey Optimizer
product: journey optimizer
title: Choose between fragments, templates, and themes
description: Compare visual fragments, content templates, and email themes to decide which one to use in Journey Optimizer
feature: Email Design
topic: Content Management
role: User
level: Beginner
keywords: email, fragments, templates, themes, reuse
hide: true
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: dc22c819-3f29-4e91-8b7d-5c6719831141
    internal-label: Content management
  - id: fe338112-e2ce-4876-8989-fc4d497613f1
    internal-label: Email
subfeature_v2:
  - id: ee5bb250-0884-4d71-86eb-d8489e8bcadd
    internal-label: Email design
role_v2:
  - id: b69b2659-1057-424e-8fc5-ed9e016dc554
    internal-label: User
level_v2:
  - id: e8ccd51f-da0d-4e3b-939b-e30d5ebb1ea5
    internal-label: Beginner
---
# Choose between fragments, templates, and themes {#fragments-templates-themes}

>[!BEGINSHADEBOX]

**On this page:** Learn how visual fragments, content templates, and email themes differ, which one to choose for what you want to reuse, and how they work together.

>[!ENDSHADEBOX]

Visual fragments, content templates, and email themes each help you reuse something across your emails. Choose based on what you want to reuse.

## Which one should I use? {#which-one}

| If you want to | Use |
|---|---|
| Reuse a content block and have updates reach every email that uses it | A [visual fragment](use-visual-fragments.md) |
| Start a new email from a ready-made design | A [content template](use-email-templates.md) |
| Apply the same brand styling to your emails | An [email theme](apply-email-themes.md) |

## Compare the three {#compare}

| | Visual fragment | Content template | Email theme |
|---|---|---|---|
| What it is | A reusable content block that you can reference in one or more emails, campaigns, journeys, or content templates. | A sample or saved design that you select from the **[!UICONTROL Create your email]** screen. | Reusable styling that you add on top of your email content and fragments. |
| Where it comes from | You [create a fragment](../content-management/create-fragments.md). | You choose one of the 20 out-of-the-box sample templates, or a saved template that you created from the **[!UICONTROL Content templates]** menu or saved from an email with **[!UICONTROL Save as content template]**. | You create a content template and select the **[!UICONTROL Create or edit themes]** option. |

## Know the key points {#key-points}

### Visual fragments {#key-points-fragments}

You insert a fragment from the **[!UICONTROL Fragments]** pane in the left rail of the Email Designer.

![Fragments pane opened from the left rail of the Email Designer](assets/fragments-in-designer.png)

* A fragment is synchronized with the original by default. Changes to the original are propagated to all draft or live journeys, campaigns, and content templates that contain it.
* You can break inheritance. The content of the fragment is then copied into the current design, and later changes to the original are no longer synchronized. You cannot break inheritance on a fragment that its author locked. [Learn more](use-visual-fragments.md#break-inheritance)

    ![Unlock icon used to break fragment inheritance](assets/fragment-break-inheritance.png)

* You can add up to 60 unique fragments per variant, and up to 120 distinct fragments across all variants of a multilingual message. Fragments can only be nested up to 1 level.
* You cannot activate a journey or campaign that uses a fragment with the Draft status.

### Content templates {#key-points-templates}

* From the **[!UICONTROL Create your email]** screen, the **[!UICONTROL Sample templates]** tab is selected by default, and your own templates are in the **[!UICONTROL Saved templates]** tab.

    ![Select design template section with the Sample templates tab](assets/email_designer-templates.png)

* When you save a message as a content template, its PDF attachment is not retained. Attach the file again when you create an email from the template. [Learn more](pdf-attachments.md)

### Email themes {#key-points-themes}

* This capability is in Limited Availability. Contact your Adobe representative to gain access. [Learn more about feature availability](../start/ajo-features-availability.md)
* If you choose the Manual Styling mode, you cannot apply a theme unless you reset your email.
* Content created in HTML opens in Compatibility mode, and you cannot apply a theme to it directly. [Learn more](apply-email-themes.md#themes-guardrails)

To create a theme, create a content template and select the **[!UICONTROL Create or edit themes]** option.

![Create or edit themes option in template creation](assets/theme-create.png)

## Use them together {#use-together}

* A theme styles both your email content and your fragments.
* To use a fragment in a template or an email with a theme applied, create the fragment itself with themes. If the theme does not match, the fragment insertion is blocked. [Learn how to create a fragment with themes](apply-email-themes.md#leverage-themes-fragment)

    ![Use Themes option when creating a visual fragment](assets/fragment-use-themes.png)

* Fragments are not cross-compatible between the Use Themes and Manual Styling modes.
* To use a theme with a template created with manual styling, convert the template to be theme-compatible. Only email templates can be converted. To convert an email, save it as a template first. [Learn how to make a template compatible with themes](apply-email-themes.md#theme-convertor)

## Related pages {#related}

* [Add visual fragments to your emails](use-visual-fragments.md)
* [Use email templates](use-email-templates.md)
* [Apply themes to your email content](apply-email-themes.md)
* [Create content templates](../content-management/create-content-templates.md)

{{$include /help/_includes/do-not-localize/email/ai-augmented-fragments-templates-themes.md}}
