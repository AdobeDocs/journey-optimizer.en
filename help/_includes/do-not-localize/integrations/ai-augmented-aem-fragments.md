---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to tag, add, and personalize Adobe Experience Manager Content Fragments in Journey Optimizer campaigns and journeys, including working with variations and Experience Decisioning.

**Intents:**

* Create the `ajo-enabled` tag structure in Adobe Experience Manager and assign the tag to Content Fragments.
* Add an AEM Content Fragment to a campaign or journey from the Personalization icon of a text field or from the source code of an HTML content component, and add its fields to the content.
* Map personalization placeholders authored in Adobe Experience Manager to profile or contextual attributes, static strings, or variables declared in the same HTML.
* Use attribute paths from the `profile`, `context`, and `item` namespaces in Content Fragment fields.
* Use AEM Content Fragments as offer item attributes in Experience Decisioning.
* Select a Content Fragment variation when inserting a fragment in a campaign or journey.

**Glossary:**

* **AEM Content Fragments** *(product-specific)*: content authored in Adobe Experience Manager and used in Journey Optimizer.
* **Content Advisor** *(product-specific)*: an AI-powered, unified interface for discovering and selecting Assets, Content Fragments, and Dynamic Media directly within AJO authoring workflows. It is replacing the existing Asset Selector and Content Fragment selector experiences; existing integrations will continue to work during the transition period.
* **Main** *(product-specific)*: the core content of an Adobe Experience Manager Content Fragment, which always exists, cannot be deleted, and is the basis for all variations.
* **Variations** *(product-specific)*: one or more permutations of Main that authors create for specific channels or scenarios. Variations live inside the fragment, not as separate assets, and can be compared and synchronized with Main.
* **Personalization placeholders** *(product-specific)*: tokens defined in the Content Fragment in Adobe Experience Manager as `{{name}}`. With the pills experience on, they appear in the AEM Content Fragment section of the right rail alongside fragment fields.
* **Pills experience** *(product-specific)*: an experience that improves readability by hiding long attribute paths, enabled by selecting Pills: Off.
* **Attribute paths** *(product-specific)*: paths from the `profile`, `context`, and `item` namespaces, for example `{{profile.person.name.firstName}}`, used in Content Fragment fields. They resolve automatically when the message is sent, with no token map needed, and can be mixed with flat tokens in the same field.

**Guardrails:**

* Journey Optimizer displays a Content Fragment in the Content Fragment selector only when it carries a tag for your organization and sandbox.
* Journey Optimizer ignores the publication events of untagged fragments, so publishing an untagged child fragment does not refresh the parent fragment, which keeps displaying the previous child content.
* Opening the Fragment Info menu places the editor in read-only mode.
* Relative image URLs from Adobe Experience Manager are not supported; use absolute URLs.
* To enable real-time personalization, all placeholders used within a Content fragment must be explicitly declared as parameters in the fragment helper tag.
* Helpers, expressions, conditional blocks, and PQL are not supported inside Content Fragments.
* When using attribute paths, use the full attribute path as it appears in the schema. The Content Fragment must use the full attribute path, for example `{{profile.person.name.firstName}}`, not the variable name declared in `let`.
* To render profile attributes in attribute paths, add an Expression fragment to the same message as an inline fragment (`mode="inline"`) and declare each profile attribute used in the Content Fragment with the `let` syntax only. Attributes that are not declared render as empty. Context and decision item attributes do not need this fragment.
* In Experience Decisioning, only Content Fragments in a published state are available.
* In Experience Decisioning, you can add up to five AEM Content Fragments to a single decision item.

**Prerequisites and permissions:**

* To enable Journey Optimizer to access Adobe Experience Manager Content Fragments via the Content Fragment Management API, you must first configure the Dispatcher.
* Content Fragments must be tagged with a tag whose ID follows `ajo-enabled:{AJO-OrgId}/{AJO-SandboxName}`, using your Journey Optimizer organization ID and sandbox name. Apply the tag to every Content Fragment that you use, including the child fragments referenced inside a parent fragment.
* For Healthcare customers, the integration is enabled only upon licensing the Journey Optimizer Healthcare Shield and Adobe Experience Manager Extended Security for Healthcare add-on offerings.
* Attribute paths in Content Fragments are available for organizations where the capability has been enabled. Contact your Adobe representative to request access.

**Applicability:**

* Attribute paths in Content Fragments: applies to Adobe Experience Manager fragments that you add directly to a message; does not apply to Adobe Experience Manager fragments selected dynamically by decisioning at send time or served through Experience Decisioning.
* AEM Content Fragments with Experience Decisioning: applies to channels with Decisioning support.
* AEM Content Fragments in Decisioning: applies to customers integrating Adobe Experience Manager as a Cloud Service or Adobe Experience Manager Managed Services with Adobe Journey Optimizer.

**Terminology:**

* Canonical name: Adobe Experience Manager — Acronym: AEM — variants: Experience Manager
* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: AEM Content Fragments — variants: Adobe Experience Manager Content Fragments, Experience Manager Content Fragments, Content Fragment, content fragment
* Do not confuse: "AEM Content Fragments" ≠ "Fragments" (reusable content components created in Journey Optimizer and used in emails across campaigns and journeys) ≠ "Journey Fragments" (reusable sets of journey nodes inserted into journeys).

**FAQ:**

* **When does Journey Optimizer display a Content Fragment in the Content Fragment selector?** Only when the fragment carries a tag for your organization and sandbox, with an ID that follows `ajo-enabled:{AJO-OrgId}/{AJO-SandboxName}`.
* **Why does a parent fragment keep displaying the previous child content?** Journey Optimizer ignores the publication events of untagged fragments, so publishing an untagged child fragment does not refresh the parent fragment.
* **When is a Content Fragment published in Adobe Experience Manager available in Journey Optimizer?** An event is sent to update the content on the Journey Optimizer side. If the update is successful, the fragment becomes available within approximately 5 minutes for Unitary journeys, and in the next processing batch for batch use cases. The latest published content is then used across all applicable campaigns and journeys.
* **Which variation is used if I do not select a variation?** Journey Optimizer uses the Main variation automatically at delivery time. This also applies if the fragment was added before variation support was available.
* **What happens when I republish a fragment whose variation is used in a campaign or journey?** Republishing it in Adobe Experience Manager updates every referenced variation in active campaigns or journeys automatically. Previews and proofs still use the variation you chose, with the latest published content for that variation.
* **Do I need to reopen Open AEM Content Advisor to add more fields from the same fragment?** No. The Content Fragment you selected stays active for the message: when you open the Personalization Editor in another field or content block, you can keep working with the same fragment from the AEM Content Fragment section and add more fields.

**Examples:**

* Tag ID: `ajo-enabled:123A12A123A123A12A@AdobeOrg/prod`, built from a root folder named `ajo-enabled`, an organization ID tag `123A12A123A123A12A@AdobeOrg` under it, and a sandbox tag `prod` under the organization tag.
* Image URL stored in a Content Fragment attribute: `<img src="[insert your AEM Content Fragment attribute here]">`.
* Placeholder mapping to a profile or contextual attribute: name = profile.person.name.firstName.
* Placeholder mapping to a static string, placed within double quotes: name = "John".
* Placeholder mapping to a variable: name = 'variableName', with the variable declared before adding the fragment ID using `{% let variableName = attribute name %}`.
* Placeholder mapping in the page sample: the month placeholder is mapped to the profile.person.birthDate attribute within the fragment.
* Attribute paths: the `headline` field contains `Hi {{profile.person.name.firstName}}, use code {{promoCode}}!`, the Expression fragment declares `{% let firstName = profile.person.name.firstName %}`, and the message contains `{{fragment id="ajo:<helperFragmentId>" mode="inline"}}` and `{{fragment id="aem:…" promoCode="SAVE10"}}`. The first name resolves from the profile, and `promoCode` comes from the token map.
* Variation use cases: a short version of copy for a push notification and a longer version for email; regional tone adjustments without creating a separate fragment; channel-specific messaging (for example web compared to mobile).

**Related pages:**

* To work with reusable content components created in Journey Optimizer: [Fragments](/help/using/content-management/fragments.md)
* To work with reusable sets of journey nodes: [Journey Fragments](/help/using/building-journeys/journey-fragments.md)
* To create the campaign that receives the Content Fragment: [Campaign](/help/using/campaigns/create-campaign.md)
* To create the journey that receives the Content Fragment: [Journey](/help/using/building-journeys/journey-gs.md)
* To test and check your message content: [Preview your content using test profiles](/help/using/content-management/preview.md)
* After validating the content, to send the campaign: [send your campaign](/help/using/campaigns/review-activate-campaign.md)
* After validating the content, to publish the journey: [publish your journey](/help/using/building-journeys/publish-journey.md)
* For AEM Content Fragments in Decisioning with Adobe Experience Manager as a Cloud Service or Managed Services: [Get started with Adobe Experience Manager content fragments](/help/using/integrations/aem-fragments-gs.md)
* To tie an AEM Content Fragment to a decision item: [Tie an AEM Content Fragment to a decision item](/help/using/experience-decisioning/items.md)
* To use AEM Content Fragments in a decision policy: [Leverage AEM Content Fragments in a decision policy](/help/using/experience-decisioning/fragments-decision-policies.md)

**Personas:**

* **marketer:** Can add an AEM Content Fragment to a campaign or journey from the Personalization icon within any text field. Can select Open AEM Content Advisor from the AEM Content Fragment menu, select a Content Fragment and add its fields to the content. Can choose a published variation from the Variation dropdown, and the Main variation is used automatically if no variation is selected. Can map personalization placeholders to profile attributes, contextual attributes, static strings, or predefined variables. The page states that Journey Optimizer displays a Content Fragment in the Content Fragment selector only when it carries a tag for your organization and sandbox. Where: "Add Experience Manager Content fragments".

**Onboarding:**

* **Level:** Beginner
* **First minimal step:** Create your campaign or journey, then select the Personalization icon within any text field to access your AEM Content Fragment.
* **Success check:** After you select Save, you can test and check your message content in preview.
* **Previous:** Before adding an AEM Content Fragment to a campaign, create the campaign: [Campaign](/help/using/campaigns/create-campaign.md); Before adding an AEM Content Fragment to a journey, create the journey: [Journey](/help/using/building-journeys/journey-gs.md)
* **Next:** After you have performed your tests and validated the content of a campaign: [send your campaign](/help/using/campaigns/review-activate-campaign.md); After you have performed your tests and validated the content of a journey: [publish your journey](/help/using/building-journeys/publish-journey.md)

+++

<!-- ai-section-version: 1 | source-hash: 432f9b65 -->
