---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** The redesigned Simulate content variations experience renders your content variants in a scrollable grid, where you can create, manage, select, compare and preview variants and check them for invalid links, with controls on each card and in the bottom action bar.

**Intents:**

* Create variants by selecting Add in the bottom action bar and entering attribute values, by selecting Upload to import a CSV, JSON, or JSONL file where each row or entry becomes a variant, by selecting Generate to auto-generate them with AI, or by selecting the Simulated Users button to use simulated users.
* Manage a variant from its card: name it, run the URL check on its links, copy attributes, duplicate it, show its details to view and edit its attribute values, or remove it.
* Export all current variants, whether added manually, generated with AI, or selected from simulated users, to a CSV file with Export variants in the ... menu of the bottom action bar.
* Select which variants to render from the variant list icon of the bottom action bar, using Select all, the Search variants field and the blue button showing the number of selected variants (for example Show 3 selected).
* Compare variants by switching between them with their numbers or the < > navigation buttons, by displaying them as content previews (eye icon) or variant details (pencil icon), by showing full attribute paths in variant details with the attribute-path toggle, by changing the layout to Side by side, Vertically stacked, or Wrap, and, when device-view controls are available for your content, by switching between desktop and mobile views.
* When simulating email content, use the top bar to run a Spam report, Render email across popular email clients and devices, or Send proof of one or more variants to a set of email recipients.

**Glossary:**

* **Simulate content variations (redesigned experience)** *(product-specific)*: the experience opened by selecting Simulate content from your content, in which variants render in a scrollable grid, with controls available directly on each card and in the bottom action bar.
* **Classic experience** *(product-specific)*: the previous layout of Simulate content variations, opened by selecting Old experience in the bottom action bar.
* **Simulated users** *(product-specific)*: reusable, profile-like test entities that are saved across sessions and can be shared with other users. Unlike manually entered variants, simulated users persist beyond the current browser session. They are created and managed from the journey Simulation feature.
* **Vertically stacked** *(product-specific)*: a layout in which each variant's details and content preview are displayed side by side, so you can compare attribute values with the rendered content.

**Guardrails:**

* You can add up to 30 variants manually or via file upload.
* When using AI generation, up to 40 variants can be created depending on your content's complexity.
* Selecting Generate replaces all existing variants, including any added manually or from a file.
* You can edit the attribute values of a variant created from a simulated user locally for testing, but those changes are not saved back to the simulated user record.
* The View configuration details control of a variant card, which shows the channel and other settings associated with the variant, is for email only.
* Send proof accepts up to 10 recipient addresses.
* The mirror page link is not active in proofs sent for variants. It only activates in the final message.

**Terminology:**

* Canonical name: JSON Lines — Acronym: JSONL
* Canonical name: classic experience — variants: previous layout, Old experience

**FAQ:**

* **How do I access the new experience?** From your content, select Simulate content to open the content simulation screen. If variants are already available, the preview grid is shown immediately; if none exist yet, a blank variant is displayed.
* **Can I go back to the previous layout?** Yes. Select Old experience in the bottom action bar at any time.
* **What happens to my existing variants when I select Generate?** Selecting Generate replaces all existing variants, including any added manually or from a file.
* **How can I identify AI-generated variants?** AI-generated variants can be identified by the sparkle icon displayed on their card.
* **Are unselected variants removed?** No. Unselected variants remain hidden until you show them again. To display every variant again, open the panel and select Show all.
* **Are my edits to a simulated user variant saved to the simulated user?** No. Those changes are not saved back to the simulated user record.

**Troubleshooting:**

* A red invalid-links count is displayed next to the link icon on a variant's card: invalid links were found in that variant. Select the count to open the URL validation failed dialog, which lists each invalid URL and its Reason, such as Malformed URL, and review the reason for each link to identify what needs to be corrected in your content.

**Related pages:**

* For the previous layout: [Simulate content variations (classic experience)](/help/using/test-approve/simulate-sample-input.md)
* For the full procedure to create and manage simulated users: [Create and manage simulated users](/help/using/building-journeys/simulate-journey.md#test-users)
* To analyze your email content against spam filters: [Email spam report](/help/using/content-management/spam-report.md)
* To preview how your email renders across popular email clients and devices: [Test email rendering](/help/using/content-management/rendering.md)
* To send a proof: [Send proofs using test profiles data](/help/using/content-management/proofs.md)
* For the mirror page link: [Add links & track messages](/help/using/email/message-tracking.md#mirror-page)

**Personas:**

* **marketer:** Can add a blank variant with Add, import variants from a CSV, JSON, or JSONL file with Upload, or auto-generate them with Generate. Can select simulated users as variants with the Simulated Users button. Can export all current variants to a CSV file with Export variants. The page states that up to 30 variants can be added manually or via file upload. Where: "Create and manage variants".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** From your content, select Simulate content to open the content simulation screen.
* **Success check:** If variants are already available, the preview grid is shown immediately. If none exist yet, a blank variant is displayed.

+++

<!-- ai-section-version: 1 | source-hash: d4e62091 -->
