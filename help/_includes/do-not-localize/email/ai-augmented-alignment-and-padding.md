---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to adjust the vertical alignment and padding of columns in a structure component in the Email Designer, and how to identify and edit leftover padding in fragments for correct mobile alignment.

**Intents:**

* Select a structure component directly in the email or using the Navigation tree available in the left-hand menu.
* Select the column to edit from the toolbar with Select a column, or from the structure tree, to display its editable parameters in the Styles tab.
* Set the vertical alignment of a column to Top, Middle or Bottom under Alignment.
* Define the padding of a column for all sides under Padding, or select Different padding for each side to fine tune the padding.
* Identify and edit leftover padding in a fragment by selecting each parent structure or column of the fragment and reviewing its Padding settings in the Styles tab.

**Glossary:**

* **Residual padding:** Hidden or leftover padding in a fragment in the Email Designer that affects mobile rendering differently than desktop. Leftover styling can remain in the underlying column or text components of the fragment.
* **Different padding for each side** *(product-specific)*: A setting under Padding that you select if you want to fine tune the padding.

**Terminology:**

* Canonical name: structure component — variants: structure
* Canonical name: vertical alignment — variants: Alignment

**FAQ:**

* **How do I change the vertical alignment of a column in a structure component?** Select the column, then under Alignment, select Top, Middle or Bottom.
* **Can I define a different padding for each side of a column?** Yes. Under Padding, select Different padding for each side if you want to fine tune the padding, and select the lock icon to break synchronization.
* **When is hidden or residual padding common in fragments?** It is particularly common when fragments have been unlocked or when inheritance has been broken, as leftover styling can remain in the underlying column or text components. This behavior is also expected when fragments are repeatedly inserted and removed, as styling rules can accumulate.
* **Where do I review the padding of an element selected in a fragment?** In the Styles tab on the right, review the Padding settings and remove or readjust the padding as needed to achieve correct mobile alignment.
* **What do I do if alignment issues persist when reusing fragments?** Repeat the process for other columns or text components within the fragment.

**Best practices:**

* When designing email content for Gmail on Android devices, ensure that images and dividers use column padding rather than large, fixed margins. Gmail on Android often renders oversized images and margins incorrectly, causing layout overflow or reduced divider lines. Use a smaller image width or rely on column-based padding for consistent display.
* Always verify padding values in fragments using the breadcrumb navigation, especially when targeting mobile devices.
* To position a button, use the button Margin setting rather than the container margin. Container margin on a button can render inconsistently in some email clients, such as Gmail mobile.

**Related pages:**

* For fragments in the Email Designer: [Get started with fragments](/help/using/content-management/fragments.md)
* For fragments whose inheritance has been broken: [Use visual fragments](/help/using/email/use-visual-fragments.md)

**Personas:**

* **marketer:** Can select a column of a structure component with Select a column and set its vertical alignment to Top, Middle or Bottom under Alignment. Can define the padding for all sides under Padding, or select Different padding for each side to fine tune the padding. Can remove or readjust the Padding settings of each parent structure or column of a fragment in the Styles tab. Where: "Intents".

**Onboarding:**

* **Level:** Beginner, Intermediate
* **First minimal step:** Select the structure component directly in the email or using the Navigation tree available in the left-hand menu.

+++

<!-- ai-section-version: 1 | source-hash: f4d0d007 -->
