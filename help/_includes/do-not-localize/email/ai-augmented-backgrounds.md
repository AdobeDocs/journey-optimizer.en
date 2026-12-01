---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** The page explains how to set background colors and images at the body, viewport, structure, and column levels of an email in the Email Designer.

**Intents:**

* Set a Background color for the whole email by selecting Body in the Navigation tree.
* Set a Viewport color to apply the same background color across all structure components.
* Set a specific background color for a single structure component or for a single column.
* Set a Background image for the content of a structure or column component.
* Use the Image placement dropdown to control how a background image fills the structure or column.

**Glossary:**

* **Viewport color** *(product-specific)*: A background color applied across all structure components, independently of the body's background color.
* **Image placement** *(product-specific)*: The dropdown that controls how a background image fills the structure or column, once a background image is set.
* **Scale to fill, centered options**: Fit stretches the image to fill the container on both axes, without preserving its aspect ratio. Full Width scales the image proportionally to the container's width and centers it vertically. Full Height scales the image proportionally to the container's height and centers it horizontally.
* **Scale to fill, anchored to an edge options**: Full Width - Top and Full Width - Bottom are the same as Full Width, anchored to the top or to the bottom of the container, with overflow cropped at the opposite edge. Full Height - Left and Full Height - Right are the same as Full Height, anchored to the left or to the right of the container, with overflow cropped on the opposite side. Compared to the centered options, the edge-anchored options give you more control over which part of the image stays in view when it does not match the structure's proportions.
* **Tile option**: Repeat tiles the image at its original size to fill the container.
* **Position without scaling options**: Left, Right, Center, Top and Bottom position the image at its original size, anchored to the corresponding edge or center of the container.

**Guardrails:**

* Some email programs do not support background images. When not supported, the row background color is used instead.
* If a theme is applied to your email, you cannot directly override the background color set by the theme for a given component. You must first unlock that style using the dedicated icon in the Styles tab.

**Terminology:**

* Canonical name: Viewport color — variants: viewport background color
* Canonical name: Email Designer — variants: editor
* Do not confuse: "Viewport color" (applied across all structure components) ≠ "Background color" set on the Body (for the whole email)

**FAQ:**

* **How do I set a background color for the whole email?** Select Body in the Navigation tree accessible from the left palette and use the dedicated Background color option from the Styles tab on the right.
* **How do I set a background color for a single structure component?** Select the structure directly in the canvas or from the left palette, and set a specific color for that structure.
* **What happens when an email program does not support background images?** The row background color is used instead.
* **Can I override the background color set by a theme?** Not directly. You must first unlock that style using the dedicated icon in the Styles tab.
* **At which level should I set background colors?** Prefer setting background colors at the column level whenever possible.
* **Which Image placement option tiles the image?** Repeat tiles the image at its original size to fill the container.

**Best practices:**

* Apply a background color to the body only if your design requires it.
* Prefer setting background colors at the column level whenever possible. Setting a background color at the column level is the most common use case and a best practice, since it gives you more flexibility when editing the rest of your email content.
* Avoid using background colors on image or text components, as they are harder to manage.
* When you set a structure background color, make sure you do not set a viewport background color, as it may hide the structure background colors.
* Make sure you select an appropriate fallback background color in case the background image cannot be displayed.
* Test background images across actual email clients before sending, not just in the Email Designer preview. The same image and placement can render correctly in the editor but appear stretched or cropped differently in some clients, such as Outlook on iOS.

**Related pages:**

* To unlock a style set by a theme before overriding its background color: [Apply themes to your email content](/help/using/email/apply-email-themes.md)

**Personas:**

* **marketer:** Can set a Background color for the whole email by selecting Body in the Navigation tree and using the dedicated option from the Styles tab. Can set a Viewport color to apply the same background color across all structure components, independently of the body's background color. Can set a specific background color for a single structure component or for a single column. Can set a Background image for the content of a structure or column component and use the Image placement dropdown to control how the image fills it. The page states that some email programs do not support background images, and the row background color is used instead. Where: "Set a background color".

**Onboarding:**

* **Level:** Beginner, Intermediate
* **First minimal step:** Select Body in the Navigation tree accessible from the left palette and use the Background color option from the Styles tab on the right.

+++

<!-- ai-section-version: 1 | source-hash: 3b6c4d08 -->
