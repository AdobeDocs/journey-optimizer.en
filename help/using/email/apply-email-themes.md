---
solution: Journey Optimizer
product: journey optimizer
title: Enhanced Email Authoring Experience
description: Learn how to streamline email creation with reusable themes and modules, ensuring design consistency and efficiency in your campaigns.
badge: label="Limited availability" type="Informative"
feature: Email Design
topic: Content Management
role: User
level: Beginner, Intermediate
keywords: Email Themes, Modules, Reusability, Brand Consistency, Email Design, Custom CSS, Mobile Optimization
exl-id: e81d9634-bbff-44d0-8cd7-e86f85075c06
TQID: https://experienceleague.adobe.com/2zlrBZi84Uq475zZd5jzGki6NZuqTLJABh-G36VwNVA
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
subfeature_v2:
  - id: d595a60b-bcf5-4a63-a189-66a0be755cc7
    internal-label: Templates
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
  - id: cdd65e7e-8839-44a2-bc21-0e03623b5dd1
    internal-label: Optimization
---
# Apply themes to your email content {#apply-email-themes}

>[!BEGINSHADEBOX]

**On this page:** Learn how to create, apply, and reuse themes in the Email Designer to add brand-consistent styling on top of your email content and fragments.

>[!ENDSHADEBOX]

<!-- **When to use this approach:** To apply reusable, brand-consistent styling to your emails and fragments. Compare all methods on the [Start creating content](../../rp_landing_pages/start-creating-content-landing-page.md#choose-method) page. -->

>[!CONTEXTUALHELP]
>id="ajo_use_theme"
>title="Apply a theme to your email"
>abstract="Select a theme for your email to quickly apply a specific styling that fits your brand and design."

>[!AVAILABILITY]
>
>This capability is in Limited Availability. Contact your Adobe representative to gain access.

With themes, non-technical users have the ability to create reusable content that fits a specific brand and design language by adding custom styling on top of the standard templates<!-- to achieve brand specific results-->.

This feature empowers marketers to leverage visually appealing, brand-consistent emails faster and with less effort, while providing advanced customization options for unique design needs.

To compare fragments, templates, and themes, see [Choose between fragments, templates, and themes](fragments-templates-themes.md).

## Guardrails and limitations {#themes-guardrails}

* When creating an email from scratch, you can choose to start building your content using a theme to quickly apply a specific styling that fits your brand and design.

   If you choose the Manual Styling mode, you will not be able to apply any themes unless you reset your email.

* [Fragments](../content-management/fragments.md) are not cross-compatible between the Use Themes and Manual Styling modes.

   * Themed fragments are not available in email contents created without using themes.

   * To leverage a [fragment](../content-management/fragments.md) in a themed content, this fragment must have been created itself using themes. [Learn more](#leverage-themes-fragment)

   * When using a fragment in email content, make sure you are applying a theme that you have defined for this fragment. If the theme does not match, the fragment insertion is blocked. [Learn more](#leverage-themes-fragment)

* If using a content created in HTML, you will be in [compatibility mode](existing-content.md) and you cannot directly apply themes to this content.

   * To apply themes, you must first save the imported content [as a new template](../content-management/create-content-templates.md#save-as-template), then convert this template into a theme-compatible content. You can then use this template to create your email content. Learn how to convert a template created with manual styling in [this section](#theme-convertor).

   * You can also still convert your imported HTML content. [Learn more](existing-content.md)

   <!--To fully leverage all the capabilities of the Email Designer, including themes, you must either create a new content in Use Themes mode, or convert your imported HTML content. [Learn more](existing-content.md)-->

* When using custom web fonts (including Google fonts) in your themes, be aware that many email clients do not support them. Always define appropriate fallback fonts in your theme to ensure readability across all email clients.

   * Gmail and Yahoo! do not load external web fonts and will fall back to system fonts, regardless of the font family specified in your HTML/CSS.
   * The only Google fonts supported by Gmail are Roboto and Google Sans.
   * Email clients that *do* support web fonts include Apple Mail, iOS Mail, Android Mail, Thunderbird, and Outlook for macOS.

<!--If you apply a theme to a content using a [fragment](../content-management/fragments.md) created with Manual Styling mode, the rendering may not be optimal.-->

## Create a theme {#create-and-edit-themes}

To define a theme that you can leverage in your future email contents, follow the steps below.

1. To get started, create a new [content template](../content-management/create-content-templates.md).

1. Select the **[!UICONTROL Create or edit themes]** option.

   ![Create or edit themes option in template creation](assets/theme-create.png)

1. Select an Adobe theme. In this example, select the **[!UICONTROL Default theme]** and click **[!UICONTROL Create]**.

   ![Theme selection screen with Default theme selected](assets/theme-select.png)

1. You can also select a custom template from the **[!UICONTROL My themes]** tab and click **[!UICONTROL Edit]** to update it.

   ![My themes tab with Edit action for a custom theme](assets/theme-edit.png)

1. In the **[!UICONTROL General settings]** tab, start defining your theme by giving it a specific name suiting your brand. You can adjust the default viewport width for your emails and also export the current theme to [share it across sandboxes](../configuration/copy-objects-to-sandbox.md).

   <!--![](assets/theme-general-settings.png)-->

1. Use the rail on the right to navigate through the different tabs and update your design settings.

   ![Right rail tabs for theme design settings](assets/theme-right-pane.png)

1. From the **[!UICONTROL Colors]** tab:

   * Use the **[!UICONTROL Edit]** button to set up a **[!UICONTROL Color palette]** with default colors for your brand. Select a **[!UICONTROL Preset]** to quickly create a color scheme, or adjust each color of your theme individually. You can also use a combination of both.
   
      ![Color palette editor for theme colors](assets/theme-colors.gif)

   * Click **[!UICONTROL Add variant]** to create multiple color variants for your theme, each with its own color palette and nuance controls.

      ![Add variant action in theme color settings](assets/theme-colors-variant.png)

   * For each variant, click the **[!UICONTROL Edit]** icon to edit any individual element. You can use the default palette that you have created, or any custom colors.
   
      ![Edit icon for per-element color variant settings](assets/theme-colors-edit-variant.gif)

1. **Optionally**, turn on the **[!UICONTROL Enable dark mode]** option to make the dark mode view available for all the theme's color variants, through the toggle on the top right of the central canvas. [Learn more on dark mode](dark-mode.md)

   ![Enable dark mode toggle in theme settings](assets/theme-dark-mode-toggle.png)

   Use that toggle to switch to dark mode view. The color palette automatically changes to a default dark version for each variant.

   ![Dark mode preview of theme in canvas](assets/theme-dark-mode-view.png)

   You can further customize each dark mode variant, using either a different color palette or custom colors.
      
   ![Dark mode color customization for theme variant](assets/theme-dark-mode-support.gif)

   >[!CAUTION]
   >
   >The dark mode preview is a simulation and may not exactly match the final result. Send a proof to verify the exact rendering in email clients that support custom dark mode. [Learn more](dark-mode.md#guardrails)

   Dark mode color variants are independent from light mode colors, so color edits in dark mode preview apply only to the dark mode version. However, non-color settings (such as spacing, padding, font size, etc.) are shared with light mode and are also applied there.

   >[!NOTE]
   >
   >To delete a color variant, you must be in light mode. Deleting a variant is not possible while in dark mode view.

1. In the **[!UICONTROL Text settings]**, you can set the global font that you want to use for your entire theme. For more granular control, you can also edit each heading and paragraph type to adjust the font, size, style, and so on.

   ![Text settings panel for fonts and typography](assets/theme-text.png)

   >[!NOTE]
   >
   >When selecting custom web fonts, note that many email clients such as Gmail and Yahoo! do not support external web fonts and will fall back to system fonts. Consider including fallback fonts to ensure your content displays correctly across all email clients. [Learn more](#themes-guardrails)

1. In the **[!UICONTROL Spacing]** tab, select an individual element from the list to properly space it between the different components.

   <!--![](assets/theme-spacing.png)-->

1. Using the other tabs on the right, you can manage separately each button element, divider, additional image formatting, and grid layout spacing for this theme.

   ![Buttons and component style settings in theme editor](assets/theme-buttons.png)

1. Click **[!UICONTROL Save]** to store this theme for future use. It is now displayed in the **[!UICONTROL My themes]** tab.

<!--A little strange upon hitting Save, because once the theme is created, you need to hit Close to go back to Design your template screen, then click Cancel if you don't want to proceed with template creation.-->

## Apply themes to an email content {#apply-themes-email}

To apply default or custom styling themes to a content template or an email, follow the steps below.

1. In [!DNL Journey Optimizer], [add an email](create-email.md) action to a journey or campaign, or create an email [content template](../content-management/create-content-templates.md#create-template-from-scratch), and [edit the email body](get-started-email-design.md#key-steps).

1. You can either select one of the following actions:

   * Select a built-in [email template](use-email-templates.md) to open the Email Designer. A default theme specific to each template is automatically applied.

   * Design a [new content from scratch](content-from-scratch.md) and select **[!UICONTROL Use Themes]** to start with a predefined styling theme.

      ![Use Themes option when starting content from scratch](assets/theme-from-scratch.png)

      >[!CAUTION]
      >
      >If you choose the Manual Styling mode, you will not be able to apply any themes unless you reset your design.
      >
      >To leverage a [fragment](../content-management/fragments.md) in a themed content, this fragment must have been created itself using themes. [Learn more](#leverage-themes-fragment)

1. Once in the Email Designer, click the **[!UICONTROL Themes]** button on the right rail. The default theme or the template's theme is displayed. You can switch between the two color variants for this theme.

   ![Email Designer with default theme applied](assets/theme-default-hero.png)

1. Click the arrow next to the theme currently used. The list of available custom and Adobe themes displays.

   ![Theme dropdown showing available themes](assets/theme-hero-change.png)

1. Click **[!UICONTROL My themes]** and select a theme that you created.

   ![My themes dropdown with a custom theme selected](assets/theme-select-custom.png)

1. Click outside of the drop-down list. The newly selected custom theme automatically applies its styles to all email components. You can toggle between the color variants if any.

1. Switch the toggle to **[!UICONTROL Dark mode]** for the selected theme. The dark mode version of that theme is applied to the email content. Update it as needed - any subsequent color edits and previews reflect the dark mode styling.

   ![Light mode preview of themed email](assets/theme-light-mode.png){width="45%"}   ![Dark mode preview of themed email](assets/theme-dark-mode.png){width="45%"}

   The dark mode version is used when the message is displayed in supported dark mode email clients. [Learn more about dark mode](dark-mode.md)

   >[!NOTE]
   >
   >When you are in dark mode preview, color changes apply only to the dark mode version. However, non-color settings (such as spacing, padding, font size, etc.) are also applied to light mode.

1. When a theme is selected in a content template, you can click the **[!UICONTROL Edit theme]** button to update it. [Learn more](#create-and-edit-themes)

   ![Edit theme button in themed content template](assets/theme-edit-in-template.png){width="40%"}

   >[!NOTE]
   >
   >This option is not available when using themes in email contents.

1. If you leverage a theme using several color variants, you can choose a specific variant for a given structure component. This allows you to define a color variant for the whole content, and use a different variant for just one specific structure.

   >[!NOTE]
   >
   >You cannot perform this action on content components.

   To do this, select a structure component, click the **[!UICONTROL Use specific theme's variant option]** from the **[!UICONTROL Styles]** tab on the right, and apply the desired variant to that structure.

   ![Structure-level specific theme variant option](assets/theme-structure-variant.png)

   In this example, the first color variant of the current theme is applied to the whole email content, but the third color variant is applied to the selected structure. You can see that the body and viewport background colors for that specific structure are different from the rest of the content.

You can switch themes at any time. The email content remains unchanged, but the styles are updated to reflect the new theme.

### Unlocking styles {#unlocking-styles}

When a component is selected, you can unlock its style using the dedicated icon in the **[!UICONTROL Styles]** tab.

![Unlock style icon in the Styles tab of a selected Text component](assets/theme-unlock-style.png){width="90%"}

The selected theme is still applied to that component, but you can override its styling elements. If you change themes, the new theme is only applied to the styling elements that were not overridden.

For example, if you unlock a text component, you can change the font color from black to red:

![Email with the Text component title in red under the Luma Fall theme](assets/theme-unlock-style-ex-white.png){width="80%" align="center" zoomable="yes"}

If you change themes, the font color is still red for that component, but the background color for this component will change with the new theme:

![Email with the Luma November Theme applied and the title still in red](assets/theme-unlock-style-ex-colored.png){width="80%"}

## Leverage themes in a fragment {#leverage-themes-fragment}

To leverage a fragment in a template or email with [themes applied](#apply-themes-email), this fragment must have been created itself using themes. Otherwise, you will not be able to use this fragment in your themed content.

To create a fragment compatible with themes, follow the steps below.

1. In [!DNL Journey Optimizer], create a visual fragment and click **[!UICONTROL Create]** to design the content of your fragment. [Learn how](../content-management/create-fragments.md)

1. Select **[!UICONTROL Use Themes]** to start with a predefined styling theme.

      ![Use Themes option when creating a visual fragment](assets/fragment-use-themes.png){width="100%"}

      >[!CAUTION]
      >
      >If you choose the Manual Styling mode, you will not be able to apply any themes unless you reset your fragment design.

1. Once in the Email Designer, you can start building your fragment.

1. Click the **[!UICONTROL Themes]** button on the right rail. The default theme is displayed. You can switch between the different color variants for this theme.

   ![Fragment editor with default theme applied](assets/fragment-default-theme.png){width="100%" align="center" zoomable="yes"}

1. You can select other themes to preview your fragment content. To do so, select the arrow next to the default theme and click **[!UICONTROL Select themes]**.

   ![Select themes action in fragment theme menu](assets/fragment-select-themes.png){width="40%"}

1. You can navigate between the **[!UICONTROL Adobe themes]** and **[!UICONTROL My themes]** tabs, and select up to five compatible themes (from both tabs) for your fragment.

   >[!NOTE]
   >
   >This limit is enforced for compatibility and performance reasons. The **[!UICONTROL Adobe default theme]** cannot be removed, so you can select up to four additional custom themes.

   ![Compatible themes selection dialog for fragment](assets/fragment-select-compatible-themes.png){width=70%}

   >[!CAUTION]
   >
   >When using this fragment in an email content, the email theme must be one of the themes associated with the fragment. If the theme does not match, the fragment insertion is blocked.

1. Click **[!UICONTROL Close]**.

1. Select again the arrow next to the **[!UICONTROL Default theme]**. You can now toggle between the different themes you just selected to preview each style rendering.

   ![Fragment preview switching across selected themes](assets/fragment-selected-themes.png){width=90%}

1. Click **[!UICONTROL Select themes]** again to add more themes or change your selection.

## Make a template compatible with themes {#theme-convertor}

[!DNL Journey Optimizer] allows you to convert a template that was created using manual styling into a theme-compatible content. This can be particularly useful if you created content templates before themes were introduced into [!DNL Journey Optimizer], or if you are importing external content.

>[!NOTE]
>
> Only **email templates** can be converted to be compatible with themes. Individual emails cannot be converted; you must save your content as a template first.

1. Open an email [content template](../content-management/create-content-templates.md) and edit its content using the Email Designer.

1. Select the **[!UICONTROL Themes]** icon on the right rail and click the **[!UICONTROL Generate theme from content]** button.

   ![Generate theme from content button in Themes panel](assets/generate-theme.png){width=100%}

1. The **[!UICONTROL Create a theme]** window opens. [!DNL Journey Optimizer] automatically detects the styling elements and consolidates them into a new theme.

   ![Create a theme dialog after style detection](assets/generate-theme-create-window.png){width=90% }

1. Provide a name for your theme.

1. Make your own adjustments as needed, just like you do when creating a theme from scratch, such as adding a color variant, editing fonts, etc. [Learn how](#create-and-edit-themes)

   ![Generated theme settings ready for adjustment](assets/generate-theme-colors.png){width=90%}

1. Click **[!UICONTROL Save]** to store this new theme for reuse. You can now apply this theme to your contents such as any other theme. [Learn how](#apply-themes-email)

{{$include /help/_includes/do-not-localize/email/ai-augmented-apply-email-themes.md}}
