---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page presents the Coworker capabilities in Adobe Journey Optimizer, Content Management and Channel Content, with their use cases, skills, sample prompts, and prompting best practices.

**Intents:**

* Browse and inspect content templates, fragments, landing pages, and the inline message content of a journey or campaign action node with Coworker.
* Create or update content templates, and create, update, clone, and publish fragments using natural language prompts.
* Update one channel variant of the inline message on a campaign or journey action node.
* Plan, generate, check, revise, and save on-brand copy and images with the Channel Content skills.
* Build final email HTML from a live Figma frame with the build-email-from-figma skill.
* Write effective prompts for Content Management and Channel Content.

**Glossary:**

* **Coworker** *(product-specific)*: Used with natural language prompts in Adobe Journey Optimizer to manage content assets and create channel-ready marketing content.
* **Content Management** *(product-specific)*: Coworker tools to discover and manage content templates, fragments, landing pages, and journey or campaign inline message content. Powered by 15 read and write-capable MCP tools for Journey Optimizer content.
* **Channel Content** *(product-specific)*: The Coworker plugin that turns a brief, journey, campaign, or prompt into planned, on-brand copy and images across channels, locales, audiences, and variants, including final, accessible, assembled email HTML.
* **Inline message content** *(product-specific)*: The message content configured on a journey or campaign action node, made of channel variants.
* **HTML fragment / expression fragment** *(product-specific)*: The two fragment types that Content Management can create.
* **orchestrate-content-authoring** *(product-specific)*: Runs the full authoring lifecycle from a brief, journey, campaign, or prompt: ideating, generating, reviewing, and saving content, with compliance, accessibility, and fidelity checks.
* **explore-content-strategy** *(product-specific)*: Works out what a campaign or message should say before copy is written: message maps and touchpoint sequencing for a campaign, section order, emphasis, and CTA for a message.
* **content-brief** *(product-specific)*: Turns an approved campaign direction into concrete writing requirements (tone, key messages, offer, must-say points, channel, locale, variants) plus a plan for producing the content.
* **generate-content** *(product-specific)*: Drafts a net-new marketing message or copy variant based on a stated audience, offer, tone, CTA, and length.
* **check-content-readiness** *(product-specific)*: Assesses existing content, including an assembled email, for brand voice, editorial quality, accessibility, and compliance, and surfaces explainable blockers and next steps.
* **revise-regenerate-content** *(product-specific)*: Applies a specific, confirmed change to existing content, such as fixing a review finding, adjusting tone, translating, or swapping a subject line or CTA, while preserving the artifact.
* **generate-image** *(product-specific)*: Produces and manipulates visuals for an approved placement (hero images, crops, overlays, variations, signed assets), confirming the plan before applying it.
* **assess-content-design** *(product-specific)*: Evaluates how content renders (hierarchy, spacing, imagery, CTA placement, responsiveness) and recommends copy or image changes to close the gaps.
* **save-channel-content** *(product-specific)*: Saves approved campaign content as a draft asset or fills it into its source template in Adobe Journey Optimizer or another supported solution.
* **build-email-from-figma** *(product-specific)*: Builds final email HTML directly from a live Figma frame when its copy, layout, and imagery are what should ship unchanged, with no separate layout plan involved.
* **brand-lookup** *(product-specific)*: Finds, resolves, and applies approved brand guidelines, including voice, imagery, and legal, ahead of any workflow that generates or evaluates on-brand content.

**Guardrails:**

* Content Management update operations replace content in full: a template update fully replaces the content of the existing template, and an inline message update replaces one channel variant.
* generate-content drafts a single message or copy variant for one channel and is first-draft creation only.

**Prerequisites and permissions:**

* Content Management: access to Coworker.
* Channel Content: access to CX Coworker.
* Generating images with a custom, brand-trained model: production access to Firefly Services.
* build-email-from-figma: the page's steps add a secret named `FIGMA_ACCESS_TOKEN` in Coworker (Settings > Secrets > Add), whose value is a Figma Personal Access Token with at least the File content: Read-only scope.

**Terminology:**

* Canonical name: Coworker — variants: CX Coworker.
* Canonical name: Adobe Journey Optimizer — Acronym: AJO.
* Do not confuse: Content Management (discovers templates, fragments, and landing pages, creates or updates supported assets and journey or campaign inline content, and submits draft fragments for publication) ≠ Channel Content (plans, authors, evaluates, revises, and saves channel content).

**FAQ:**

* **Which content assets can Content Management handle?** Content templates, fragments, landing pages, and journey or campaign inline message content.
* **Can I publish a fragment with Coworker?** Yes. Content Management can submit a draft fragment for publication. Review the fragment's content before asking Coworker to publish it.
* **What happens when I update a template?** The update fully replaces the content of the existing template, so include the complete HTML body in your prompt.
* **Where does Channel Content save content?** save-channel-content saves approved content as a draft asset or fills it into its source template in Adobe Journey Optimizer or another supported solution.
* **Do I need Firefly Services?** Generating images with a custom, brand-trained model requires production access to Firefly Services.
* **What does build-email-from-figma need?** A secret named `FIGMA_ACCESS_TOKEN` in Coworker, holding a Figma Personal Access Token with at least the File content: Read-only scope.

**Examples:**

* Content Management, browse and inspect: "List my email content templates." or "Get the details of landing page page-123."
* Content Management, inline message content: "What content is configured for the email variant of the action node in campaign camp-789?"
* Content Management, templates: "Create an email template named Summer Sale with this HTML content." or "Update template abc-123 with this new HTML body."
* Content Management, fragments: "Clone fragment abc-123 as Promo Banner - Summer (Variant B)." or "Publish fragment frag-456."
* Channel Content, orchestrate-content-authoring: "Run full content authoring for our Fall Sale email campaign from this brief, then review and save the final HTML."
* Channel Content, check-content-readiness: "Is this email copy ready to send? Check brand voice, clarity, accessibility, and compliance."
* Channel Content, build-email-from-figma: "Build the final email HTML from this Figma frame; the copy in the design is what should ship."

**Best practices:**

* Content Management: reference the template, fragment, landing page, or campaign or journey ID when asking to get, update, clone, or publish a specific asset.
* Content Management: when creating a template or fragment, specify the channel or content type (email, HTML fragment, expression fragment).
* Content Management: include the complete HTML body or variant content in the prompt for update operations.
* Channel Content: provide the campaign objective, audience, and channels up front, and call out the channels, touchpoints, locales, audiences, and variants for the content plan.
* Channel Content: reference your brand kit or voice guidelines, and provide channel character limits explicitly, then review generated copy to confirm it fits.
* Channel Content: ask for brand, compliance, design, and accessibility review before treating content as send-ready, and evaluate and edit generated content before asking Coworker to save it.

**Related pages:**

* For an overview of Coworker skills across Journeys, Loyalty, Content Management, and Decisioning in Journey Optimizer: [Coworker skills for Journey Optimizer](/help/using/start/coworker.md#cx-coworker-skills)

**Personas:**

* **marketer:** Can browse and inspect content templates, fragments, landing pages, and journey or campaign inline message content from Coworker with natural language prompts. Can create content templates and fully replace the content of an existing template. Can create HTML or expression fragments, update or clone fragments, and submit a draft fragment for publication. Can replace one channel variant of the inline message on a campaign or journey action node. The page states that update operations replace content in full. Where: "Content Management tools".

**Onboarding:**

* **Level:** Beginner
* **First minimal step:** Ask Coworker to list your content templates, for example with the prompt "List my email content templates."

+++

<!-- ai-section-version: 1 | source-hash: a8f4f27e -->
