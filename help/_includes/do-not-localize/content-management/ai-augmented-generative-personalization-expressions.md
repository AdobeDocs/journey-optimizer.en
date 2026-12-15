---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** Generate Content helps you generate, explain, and fix personalization expressions from plain language, in the Personalization Editor or from the Add expression control of the Email Designer toolbar.

**Intents:**

* Generate a new personalization expression from a plain-language prompt in the Personalization Editor.
* Refine the same expression step by step in a multi-turn conversation.
* Explain or fix existing personalization code, or ask for other changes to it.
* Check how an expression evaluates against a sample profile before applying it.
* Generate and insert an expression from the Email Designer contextual toolbar without opening the full Personalization Editor first.
* Write prompts that define the data source, condition, output, and fallback of an expression.

**Glossary:**

* **Generate Content** *(product-specific)*: the capability that generates new personalization from plain language, explains what existing expressions do, and fixes issues in selected code.
* **Personalization Editor** *(product-specific)*: the editor that opens from the subject line, body, and other fields across channels; it is the general path for AI-assisted personalization.
* **Add expression** *(product-specific)*: the control in the Email Designer contextual toolbar that opens the expression generator in a toolbox.
* **Quick Prompts** *(product-specific)*: a section of ready-to-use prompts in Generate Content.
* **New session** *(product-specific)*: the button that starts over in Generate Content in the Personalization Editor.
* **Add explanation** *(product-specific)*: the button that adds inline documentation explaining what the expression does.
* **Preview** (button, Personalization Editor) *(product-specific)*: shows how the expression evaluates against a sample profile and the associated payload as JSON.
* **Apply** *(product-specific)*: inserts the output at the cursor location in the Personalization Editor, or replaces the code you had selected when you edit existing code.
* **Edit with Generate Content** *(product-specific)*: the right-click option on selected code that makes Generate Content use your selection as context.
* **Explain** and **Fix** *(product-specific)*: buttons available in Generate Content when it opens on selected code.
* **Show fix details** *(product-specific)*: shows an explanation of the fix and a line-by-line before and after preview.
* **Preview** (tab, Email Designer toolbox) *(product-specific)*: validates the expression output with one sample value.
* **Regenerate** *(product-specific)*: generates another suggestion from the same prompt in the Email Designer toolbox.
* **Reset** *(product-specific)*: clears the discussion and starts over in the Email Designer toolbox.
* **Insert** *(product-specific)*: adds the expression to your email content from the Email Designer toolbox.
* **Fallback**: what to display when the data is missing or the condition is not met.

**Guardrails:**

* Generate Content keeps context from your prompts only while it stays open in that session. Closing Generate Content or the editor clears the conversation; the next time you open it, you start a new conversation.
* The Preview control in the Personalization Editor is intentionally limited to one sample evaluation for a quick code check. Asking for an unrealistically large set of previews may cause the request to fail.
* Generate Content works with what the editor exposes and does not create data sources for you.

**Prerequisites and permissions:**

* You must agree to a user agreement before you can use Generate Content in Journey Optimizer. For more information, contact your Adobe representative.
* The underlying data must be configured and available, because Generate Content generates expressions from the resources the Personalization Editor already exposes.

**Applicability:**

* Personalization Editor path: applies wherever the editor is available across channels (subject line, body, and other fields that open it).
* Email Designer toolbar path (Add expression): applies only when you edit email content in the Email Designer. It is not available outside email authoring; for other channels, use the Personalization Editor.

**Terminology:**

* Canonical name: Generate Content. Variants on the page: "Generate content for personalization expressions" (label used in the Email Designer section), "expression generator" (what Add expression opens).
* Canonical name: Personalization Editor. Variants: "personalization editor", "the editor".
* Canonical name: Adobe Journey Optimizer. Acronym: AJO. Variants: Journey Optimizer.
* Do not confuse: "New session" (Personalization Editor) ≠ "Reset" (Email Designer toolbox). Both start over, in different entry points.
* Do not confuse: "Apply" (Personalization Editor, inserts at the cursor or replaces the selected code) ≠ "Insert" (Email Designer toolbox, adds the expression to your content).
* Do not confuse: the Preview control (one sample evaluation, quick code check) ≠ your usual simulation flow (complete validation of the experience).
* Do not confuse: prompts for personalization expressions (template logic that resolves against profile and contextual data) ≠ content-generation prompts (tone, style, and brand).

**FAQ:**

* **Where can I use Generate Content for personalization expressions?** In the Personalization Editor, wherever it is available across channels, and in the Email Designer toolbar through Add expression when you author emails.
* **Does Generate Content remember my previous prompts?** Only while it stays open in that session. Closing Generate Content or the editor clears the conversation.
* **How do I replace code that is already in the editor?** Select that code in the editor first, then use Edit with Generate Content, and select Apply to replace the code you had selected.
* **What happens when I apply an explanation of my code?** Applying adds comments in the expression that describe what it does.
* **Can the Preview control show several profiles?** No. It is intentionally limited to one sample evaluation. To adjust the sample, describe what you need in the discussion and include the keyword preview in your prompt.
* **Does Generate Content create data sources for me?** No. It works with what the editor exposes and does not create data sources for you.

**Troubleshooting:**

* **Out-of-scope error:** any unrelated prompt or question returns an out-of-scope error. Adjust your prompt and ask a relevant question about the personalization you need.
* **A prompt does not return a usable expression:** confirm that the field you referenced belongs to a schema that is active in your environment, any fragment you want to reuse is published, any dataset used for a lookup is enabled for lookups, and your request relates to template personalization rather than another task. When the setup is correct, refine the prompt by clarifying the data source, condition, output, and fallback, then generate again.

**Examples:**

* Quick Prompts include ready-to-use prompts such as personalized greeting and promo code generation.
* Exact field path in a prompt: `profile.person.name.firstName`.
* Effective prompt: take the customer's renewal date, add one year, format it as MM/dd/yy, and display nothing when the renewal date is missing. It provides a data source, a transformation, an output format, and a fallback.

**Best practices:**

* An effective prompt generally defines four elements: data source, condition, output, and fallback. Include the exact field path when you know it, and any required output format.
* Start from the customer experience you want to deliver, then express it in terms Generate Content can translate into an expression.
* Keep each prompt focused on a single personalization rule rather than combining several unrelated rules in one request.
* Reference only fields, fragments, offers, and datasets that exist in your environment.
* Describe fallback behavior for optional or potentially missing data, so the expression resolves gracefully for every profile.
* State the expected output structure explicitly when it matters, for example the keys an offer payload must return as JSON.
* When you edit existing code, provide only the relevant expression as context instead of an entire message, and use Explain to understand code before you apply a Fix or other change.

**Related pages:**

* Before you start using this capability (Guardrails and Limitations), and for broader Generate Content setup and languages: [Get started with Generate Content](/help/using/content-management/gs-generative.md)
* For where and how to open the Personalization Editor: [Add personalization](/help/using/personalization/personalization-build-expressions.md)
* For personalization concepts: [Get started with personalization](/help/using/personalization/personalize.md)
* For content-generation prompt ideas (tone, style, brand): [Generate content prompt best practices](/help/using/content-management/ai-assistant-prompting-guide.md)
* For complete validation of the experience with your usual simulation flow: [Learn how to preview & test your content](/help/using/content-management/preview-test.md)

**Personas:**

* **marketer:** Can generate, explain and fix personalization expressions from plain language in the Personalization Editor or with Add expression in the Email Designer toolbar. The page states that closing Generate Content or the editor clears the conversation. Where: "Overview".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Open the Personalization Editor, place your cursor where you want the generated code inserted, then select the Generate Content button.
* **Success check:** When you select Apply, the output is inserted at the cursor location in the Personalization Editor.
* **Previous:** Before starting using this capability, read the related guardrails and limitations: [Guardrails and Limitations](/help/using/content-management/gs-generative.md); For where and how to open the Personalization Editor: [Add personalization](/help/using/personalization/personalization-build-expressions.md)
* **Next:** For complete validation of the experience, use your usual simulation flow: [Learn how to preview & test your content](/help/using/content-management/preview-test.md)

+++

<!-- ai-section-version: 1 | source-hash: f358c16f -->
