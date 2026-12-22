---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to generate and refine a dedicated version of your email in the Email Designer so that AI-assisted inbox clients ground their summaries and answers in your offers and calls to action, and describes the risks and limitations of third-party inbox AI.

**Intents:**

* Generate a version of an email optimized for AI inboxes by selecting the Optimize for AI Inbox button in the Email Designer.
* Make manual changes to the automatically generated content after selecting the Enable edit toggle in the AI Inbox Optimizer window.
* Confirm the generated version with the Optimize Email button, or generate a new version with the Re-optimize button.
* Access again or edit an optimized version with the Optimized for AI Inbox button, and from the displayed optimized version select Remove optimization or Re-optimize.
* Understand the risks and limitations of third-party inbox AI before using the Optimize email for AI inboxes capability.

**Glossary:**

* **Optimize email for AI inboxes** *(product-specific)*: An email-channel capability of Journey Optimizer that creates an additional specific version of your messages so that coupons, discount ranges, calls to action, and other priorities appear up front in clear linear copy.
* **AI-assisted inbox experiences**: AI features of inbox clients, such as Apple Intelligence and Google Gemini in Gmail, that answer questions and summarize mail based on your content.
* **Optimize for AI Inbox** *(product-specific)*: The button in the Email Designer that generates an improved version that highlights key information for AI-assisted reading and summarization.
* **AI Inbox Optimizer** *(product-specific)*: The window in which the generated version is displayed.
* **Optimized for AI Inbox** *(product-specific)*: The button in the Email Designer to access again or edit the optimized version of an email that is optimized for AI inboxes.

**Guardrails:**

* Exact AI-assistant behaviors depend on the inbox provider and model version.
* The Optimize email for AI inboxes capability only generates a dedicated version in Journey Optimizer; it does not guarantee how a third-party assistant will interpret or display the message.
* The Optimize email for AI inboxes capability does not control mailbox providers' products. Once a message is delivered, any AI features in Gmail, Apple Mail, Outlook, or other clients operate under their terms, models, and policies, not Adobe's.
* Summaries, notification blurbs, and conversational answers can omit offers, misstate prices or dates, merge content with unrelated web results, or paraphrase in ways that no longer match your approved copy. This behavior can change when vendors update models or UI without notice.
* Recipients who rely on previews or assistant answers may never see your full HTML design, images, or legal footers.
* Inbox AI may process message content on provider infrastructure subject to that provider's privacy policy, retention, and regional rules. Organizations in regulated industries should assess whether recipient use of such features affects their obligations.
* Incorrect or incomplete AI summaries can still create customer confusion or disputes about promotions, terms, or opt-out language. Journey Optimizer does not ensure that a third party's model will reproduce the optimized version of your email faithfully.
* If you make changes to the original HTML content, you need to re-optimize the generated version for AI inboxes so that it is consistent with the new content.

**Prerequisites and permissions:**

* To access the Optimize email for AI inboxes capability, you must agree to a user agreement which displays the first time you use Generative AI in Journey Optimizer.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Do not confuse: "Optimize for AI Inbox" (the authoring-time control in the Email Designer) ≠ end-user inbox assistants.
* Do not confuse: the optimized version ≠ the HTML and text views of your email. The optimized version does not change your design, layout, or images.

**FAQ:**

* **Does the optimized version change my email design?** No. The optimized version is different from the HTML and text views of your email and does not change your design, layout, or images.
* **What happens the first time I use this capability?** If this is the first time you are using Generative AI in Journey Optimizer, you are asked to agree to the user agreement. Select Agree to continue.
* **What do I do after changing the original HTML content of an optimized email?** You need to re-optimize the generated version for AI inboxes so that it is consistent with the new content.
* **Does the Optimize email for AI inboxes capability guarantee how inbox assistants present my email?** No. It only generates a dedicated version in Journey Optimizer. After your email is delivered, answers and summaries provided by external AI clients can be wrong, incomplete, or mixed with web results.
* **Why can AI assistant answers omit objectives the marketer cared about?** The assistants are inferring from whatever text they effectively see, not necessarily the full story you intended.
* **Where is the generated version displayed?** In the AI Inbox Optimizer window. After you confirm with the Optimize Email button, you are redirected to the HTML view, and the Optimized for AI Inbox button gives access to the optimized version again.

**Examples:**

* Typical questions recipients may ask in AI-assisted inbox experiences are "What is this email about?" or "What are these offers?".
* An AI assistant answer may be a short summary, for example that the message is promotional, mentions VIP early access and a sale, and includes links to product categories.

**Best practices:**

* Recommended use case, dense or fragmented content: when the content of the email is hard to scan, optimization can produce a clearer linear narrative with explicit offers and links.
* Recommended use case, controlling inbox Q&A: when you expect recipients to ask assistants what the email is about or what the offers are, a strong optimized for AI version reduces partial summaries and avoids reliance on web-supplemented answers that are not tied to your approved copy.
* Always review generated content before send.

**Related pages:**

* To open your email for optimization: [Email Designer](/help/using/email/content-from-scratch.md)
* For email design: [Get started with email design](/help/using/email/get-started-email-design.md)
* For Adobe generative features more broadly: [Get started with Generate Content](/help/using/content-management/gs-generative.md)

**Personas:**

* **marketer:** Can generate a version of an email optimized for AI inboxes by selecting the Optimize for AI Inbox button in the Email Designer. Can select the Enable edit toggle in the AI Inbox Optimizer window to make manual changes, then confirm with the Optimize Email button. Can access again or edit the optimized version with the Optimized for AI Inbox button, then select Remove optimization or Re-optimize. The page states that after changes to the original HTML content, the generated version for AI inboxes needs to be re-optimized. Where: "Optimize for AI inbox experiences".

**Onboarding:**

* **Level:** Beginner, Intermediate
* **First minimal step:** Open your email in the Email Designer and select the Optimize for AI Inbox button.
* **Success check:** You are redirected to the HTML view and your email is now successfully optimized for AI inboxes.

+++

<!-- ai-section-version: 1 | source-hash: fdc55028 -->
