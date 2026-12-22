---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to tag Adobe Experience Manager Content Fragments, add them to Journey Optimizer campaigns and journeys, personalize them, select variations, and use them with Experience Decisioning.

**Intents:**

* Create the `ajo-enabled` tag in Experience Manager and assign it to Content Fragments so that they appear in Journey Optimizer.
* Add an AEM Content Fragment to campaign or journey content from the AEM Content Fragment menu and Open AEM Content Advisor.
* Map the personalization placeholders of a Content Fragment to profile attributes, contextual attributes, static strings or variables.
* Use attribute paths from the `profile`, `context` and `item` namespaces directly in Content Fragment fields.
* Choose which variation of a Content Fragment to use when inserting it.
* Use AEM Content Fragments as offer item attributes in Experience Decisioning.

**Glossary:**

* **AEM Content Fragment** *(product-specific)*: content authored in Adobe Experience Manager and used in Journey Optimizer.
* **Content Advisor** *(product-specific)*: an AI-powered, unified interface for discovering and selecting Assets, Content Fragments and Dynamic Media within Journey Optimizer authoring workflows. It replaces the existing Asset Selector and Content Fragment selector experiences.
* **`ajo-enabled` tag** *(product-specific)*: the Experience Manager tag whose ID follows `ajo-enabled:{AJO-OrgId}/{AJO-SandboxName}`, built as a nested structure: the `ajo-enabled` namespace, then a tag for the organization ID, then a tag for the sandbox. It keeps unrelated or unapproved Experience Manager content out of Journey Optimizer.
* **Main** *(product-specific)*: the core content of a Content Fragment. It always exists, cannot be deleted, and is the basis for all variations.
* **Variations** *(product-specific)*: one or more permutations of Main that authors create for specific channels or scenarios. They live inside the fragment, not as separate assets, and can be compared and synchronized with Main.
* **Personalization placeholders**: tokens such as `{{name}}` that are defined in the Content Fragment in Adobe Experience Manager and mapped in Journey Optimizer.
* **Attribute paths**: full schema paths from the `profile`, `context` and `item` namespaces, such as `{{profile.person.name.firstName}}`, written in Content Fragment fields. They resolve automatically when the message is sent, with no token map needed.
* **Expression fragment**: a fragment added to the same message as an inline fragment (`mode="inline"`) that declares, with the `let` syntax only, each profile attribute used in the Content Fragment.
* **Pills experience**: a display that improves readability by hiding long attribute paths. With it on, placeholders appear in the AEM Content Fragment section of the right rail alongside fragment fields.

**Guardrails:**

* Relative image URLs from Adobe Experience Manager are not supported; use absolute URLs.
* Helpers, expressions, conditional blocks and PQL are not supported inside Content Fragments.
* In Content Fragment fields, use the full attribute path as it appears in the schema. The Content Fragment must use the full attribute path, not the variable name declared in `let`.
* In Experience Decisioning, only Content Fragments in a published state are available.
* You can add up to five AEM Content Fragments to a single decision item.

**Prerequisites and permissions:**

* The Dispatcher must be configured first, to enable Journey Optimizer to access Adobe Experience Manager Content Fragments via the Content Fragment Management API. Its rewrite rules must not rewrite Content Fragment API requests (`/adobe/sites/cf/*`) to site pages, which returns HTML instead of JSON.
* Content Fragments must be tagged with the `ajo-enabled:{OrgId}/{SandboxName}` tag, using your Journey Optimizer organization ID and sandbox name, and published in Adobe Experience Manager. Experience Manager can change a tag name to lowercase when you create it, so make sure the organization ID in the tag name is in uppercase.
* For Healthcare customers, the integration is enabled only upon licensing the Journey Optimizer Healthcare Shield and Adobe Experience Manager Extended Security for Healthcare add-on offerings. Both must be set up the same way, either both enabled or neither; if only one is enabled, the Experience Manager repositories do not appear in the Content Fragment selector.
* Attribute paths in Content Fragments are available for organizations where the capability has been enabled. Contact your Adobe representative to request access.
* To render profile attributes written as attribute paths, an Expression fragment must be in the same message. Context and decision item attributes do not need this fragment.

**Applicability:**

* AEM Content Fragments: apply to campaigns and journeys.
* Attribute paths: apply only to Adobe Experience Manager fragments added directly to a message. They do not apply to fragments selected dynamically by decisioning at send time or served through Experience Decisioning.
* AEM Content Fragments in Experience Decisioning: available for channels with Decisioning support, and supported for both Adobe Experience Manager as a Cloud Service and Adobe Experience Manager Managed Services.

**Terminology:**

* Canonical name: Adobe Experience Manager Content Fragments — Acronym: AEM — variants: AEM Content Fragments, Experience Manager Content Fragments, Content Fragments.
* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer.
* Synonyms: "personalization placeholders" = "tokens" (the page states that those tokens are placeholders).
* Do not confuse: "AEM Content Fragments" (authored in Adobe Experience Manager) ≠ "Fragments" (reusable content components created in Journey Optimizer and used in emails) ≠ "Journey Fragments" (reusable sets of journey nodes inserted into journeys).
* Do not confuse: "Main" (the core content, always present) ≠ "Variations" (permutations of Main).
* Do not confuse: "Content Advisor" (the new interface) ≠ "Asset Selector" and "Content Fragment selector" (the existing experiences being replaced).
* Do not confuse: "attribute paths" such as `{{profile.person.name.firstName}}` ≠ "flat tokens" such as `{{promoCode}}`; both can be mixed in the same field.

**FAQ:**

* **How soon is a published Content Fragment update available in Journey Optimizer?** If the update is successful, within approximately 5 minutes for Unitary journeys, and in the next processing batch for batch use cases.
* **Which variation is used if I do not select one?** Journey Optimizer uses the Main variation automatically, also for fragments added before variation support was available.
* **What happens when I republish a fragment in Adobe Experience Manager?** Every referenced variation in active campaigns or journeys is updated automatically. Previews and proofs still use the variation you chose, with the latest published content for that variation.
* **Why is the editor in read-only mode?** Opening the Fragment Info menu places the editor in read-only mode.
* **Do I need to reopen Open AEM Content Advisor for another field?** No. The selected Content Fragment stays active for the message, and you can add more fields from the AEM Content Fragment section.
* **Can I see where a Content Fragment is used?** Adobe Experience Manager allows you to identify the Journey Optimizer campaigns or journeys where a Content Fragment is being used.

**Troubleshooting:**

* **A Content Fragment does not appear in the Content Fragment selector:** Journey Optimizer displays a Content Fragment only when it carries a tag for your organization and sandbox. Assign the `ajo-enabled` tag to the fragment.
* **A parent fragment keeps displaying the previous child content:** Journey Optimizer ignores the publication events of untagged fragments, so publishing an untagged child fragment does not refresh the parent. Apply the tag to every Content Fragment, including child fragments.
* **A profile attribute renders as empty:** attributes that are not declared in the Expression fragment render as empty. Declare each profile attribute used in the Content Fragment with the `let` syntax.

**Examples:**

* Tag ID: `ajo-enabled:123A12A123A123A12A@AdobeOrg/prod`.
* Placeholder mapping: profile or contextual attribute `name = profile.person.name.firstName`; static string `name = "John"`; variable `name = 'variableName'`, declared earlier with `{% let variableName = attribute name %}`. In the page example, the `month` placeholder is mapped to the `profile.person.birthDate` attribute.
* Image URL: insert the fragment attribute as the source of an `<img>` tag, `<img src="[insert your AEM Content Fragment attribute here]">`.
* Attribute paths: the `headline` field contains `Hi {{profile.person.name.firstName}}, use code {{promoCode}}!`, the Expression fragment declares `{% let firstName = profile.person.name.firstName %}`, and the message contains `{{fragment id="ajo:<helperFragmentId>" mode="inline"}}` and `{{fragment id="aem:…" promoCode="SAVE10"}}`. The first name resolves from the profile, and `promoCode` comes from the token map.
* Variation use cases: a short version of copy for a push notification and a longer version for email; regional tone adjustments without creating a separate fragment; channel-specific messaging, for example web compared to mobile.

**Related pages:**

* To tell AEM Content Fragments apart from reusable content components created in Journey Optimizer: [Fragments](/help/using/content-management/fragments.md)
* To tell AEM Content Fragments apart from reusable sets of journey nodes: [Journey Fragments](/help/using/building-journeys/journey-fragments.md)
* To create the campaign that uses the Content Fragment: [Campaign](/help/using/campaigns/create-campaign.md)
* To create the journey that uses the Content Fragment: [Journey](/help/using/building-journeys/journey-gs.md)
* After testing and validating the content: [send your campaign](/help/using/campaigns/review-activate-campaign.md)
* After testing and validating the content in a journey: [publish your journey](/help/using/building-journeys/publish-journey.md)
* To use a Content Fragment in Experience Decisioning: [Tie an AEM Content Fragment to a decision item](/help/using/experience-decisioning/items.md)
* To surface the right content to the right customer: [Leverage AEM Content Fragments in a decision policy](/help/using/experience-decisioning/fragments-decision-policies.md)

**Personas:**

* **marketer:** Can add an AEM Content Fragment to campaign or journey content from the AEM Content Fragment menu by selecting Open AEM Content Advisor. Can choose a variation, add fragment fields, map personalization placeholders and select Save. The page states that relative image URLs from Adobe Experience Manager are not supported; use absolute URLs. Where: "Add Experience Manager Content fragments".

**Onboarding:**

* **Level:** Beginner
* **First minimal step:** Assign a tag whose ID follows `ajo-enabled:{AJO-OrgId}/{AJO-SandboxName}` to every Content Fragment that you use, including child fragments.
* **Success check:** If the update is successful, a published Content Fragment becomes available within approximately 5 minutes for Unitary journeys, and in the next processing batch for batch use cases.
* **Next:** Once you have performed your tests and validated the content of a campaign: [send your campaign](/help/using/campaigns/review-activate-campaign.md); Once you have performed your tests and validated the content of a journey: [publish your journey](/help/using/building-journeys/publish-journey.md)

+++

<!-- ai-section-version: 1 | source-hash: b7a0dce6 -->
