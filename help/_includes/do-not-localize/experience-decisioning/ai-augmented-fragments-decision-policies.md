---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** Shows how to leverage Journey Optimizer content fragments and AEM Content Fragments within decision policies, so you can personalize and optimize the content decisioning delivers across channels.

**Intents:**

* Leverage Journey Optimizer content fragments when authoring a message within a decision policy, either by directly inserting the code or by following the detailed steps.
* Use global variables when decision item attributes or contextual attributes are needed in a Journey Optimizer fragment.
* Decide with the `required` flag whether a temporarily unavailable Journey Optimizer content fragment used in a decision item is skipped or marked as mandatory.
* Leverage AEM Content Fragments in a decision policy, using their attributes (such as image URLs, text fields, or other content) to surface the right content to the right customer at the right time.
* Insert AEM Content Fragment attributes from a decision policy into an email or into a code-based experience (JSON or HTML).
* Use images from AEM Content Fragments that reference assets stored in AEM, with one of the two workarounds.

**Glossary:**

* **Journey Optimizer content fragments** *(product-specific)*: one of the two types of fragment content that decision items support; reusable expression fragments created in Journey Optimizer and added to the decision item's Fragments section.
* **AEM Content Fragments** *(product-specific)*: the other type of fragment content that decision items support; content authored in Adobe Experience Manager, mapped to the decision item's attributes, and selected in the personalization editor by key name. In the personalization editor, all AEM Content Fragments associated with the decision items selected by the policy are available, with one folder per fragment key name.
* **Fragment reference key** *(product-specific)*: key entered in the decision item for a Journey Optimizer content fragment.
* **Reference name** *(product-specific)*: name through which AEM fragments are tied to decision items. A single reference name may have multiple fragments tied to it across different offer items; Decisioning then determines the best one to deliver to each customer based on the decision policy's ranking criteria.
* **Let function** *(product-specific)*: helper function `{% let variable = expression %} {{variable}}`, added to the code pane, where you can declare the variable for your fragment.
* **Get function (Map > Get)** *(product-specific)*: function `{%= get(map, string) %}` used to build the expression; the map is the fragment referenced in the decision item, and the string can be the device model entered in the decision item as the Fragment reference key.
* **required flag** *(product-specific)*: flag set in the code that references a fragment, for example `required=false`.
* **result parameter** *(product-specific)*: the `result='YOUR_REFERENCE_KEY'` parameter captures the resolved fragment content under that name so you can reference its fields with `YOUR_REFERENCE_KEY.fieldName`.
* **Placement** *(product-specific)*: in the decision policy panel of the Email Designer, the area of the email where the offer will populate.

**Guardrails:**

* Simulate content and expression fragments in emails (AJO content fragments used in decision items): for the Email channel, expression fragments associated with a decision item display correctly when you Send proof or when the campaign is activated; however, Simulate content does not display the expression fragment from the decision item.
* Visual fragments and decision items in emails (AJO content fragments used in decision items): you cannot assign a Visual fragment to a decision item; only expression fragments are supported in this context.
* Decision item and context attributes (AJO content fragments used in decision items): decision item attributes and contextual attributes are not supported by default in Journey Optimizer fragments; however, you can use global variables instead.
* Decision item fragment content validation (AJO content fragments used in decision items):
    * Due to the dynamic nature of these fragments, when used in a campaign, message validation during campaign content creation is skipped for fragments referenced in decision items.
    * The validation of the fragment content happens only during the fragment creation and publication.
    * For JSON-type expression fragments, the content is syntactically validated upon saving the fragment; validation errors are displayed as alerts.
    * At runtime, the campaign content (including fragment content from decision items) is validated; in case of a validation failure, the campaign will not get rendered.
* Temporarily unavailable fragments are skipped (AJO content fragments used in decision items): when journeys or campaigns reference fragments attached to decision items, there can be short synchronization delays before updated fragments are available on Edge.
    * To avoid failures when a fragment is temporarily unavailable, fragments have the `required` flag set to `false` by default so that they are skipped instead of causing the journey or campaign to fail: if the fragment is temporarily unavailable on Edge, it is simply ignored; if the fragment is available, it renders normally.
    * You can still mark a fragment as mandatory by setting the `required` flag to `true`; however, if a fragment is temporarily missing, it may cause journey or campaign rendering to fail.
* AEM Content Fragments: native resolution of AEM asset references inside Content Fragments is not yet supported.
* JSON-based code-based experience (AEM Content Fragments): when building your JSON payload, keep in mind to place the JSON array brackets `[` and `]` outside the `#each` loop, and to use triple braces `{{{ }}}` for field values inside JSON strings to prevent HTML escaping of special characters and ensure valid JSON output.
* HTML-based code-based experience (AEM Content Fragments): use standard double braces for field rendering.

**Prerequisites and permissions:**

* AEM Content Fragments in a decision policy: before leveraging them, make sure you have:
    * Created your Content Fragment in Adobe Experience Manager and tagged it with `ajo-enabled:{OrgId}/{SandboxName}` so that it is discoverable by Journey Optimizer.
    * Tied the fragment to the AEM Fragments section of the offer item by assigning it a unique reference name.
* Journey Optimizer content fragments: your decision policy contains decision items including AJO content fragments.

**Applicability:**

* Applies to Journey Optimizer content fragments (AJO content fragments): you can leverage them when authoring a message within the decision policy across all channels where Decisioning is available (code-based experience, Email, Push, Mobile, and journeys).
* Applies to AEM Content Fragments in Decisioning: available for channels with Decisioning support, and available to customers integrating Adobe Experience Manager as a Cloud Service or Managed Services with Adobe Journey Optimizer.

**Terminology:**

* Canonical name: Journey Optimizer content fragments — variants: AJO content fragments
* Canonical name: AEM Content Fragments — variants: AEM content fragment, AEM fragments, Content Fragment
* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Adobe Experience Manager — Acronym: AEM
* Do not confuse: `aemContentReferencesMap` (used by AEM Content Fragments to look up fragments by reference key) ≠ `contentReferencesMap` (used for Journey Optimizer content fragments)

**FAQ:**

* **Can I assign a Visual fragment to a decision item?** No, you cannot assign a Visual fragment to a decision item; only expression fragments are supported in this context.
* **Does Simulate content display the expression fragment from a decision item in an email?** No. For the Email channel, expression fragments associated with a decision item (AJO content fragments used in decision items) display correctly when you Send proof or when the campaign is activated; however, Simulate content does not display the expression fragment from the decision item.
* **What happens when a fragment is temporarily unavailable on Edge?** For AJO content fragments used in decision items, fragments have the `required` flag set to `false` by default, so a fragment that is temporarily unavailable on Edge is skipped (simply ignored) instead of causing the journey or campaign to fail. If you mark a fragment as mandatory by setting the `required` flag to `true`, a temporarily missing fragment may cause journey or campaign rendering to fail.
* **Can I use decision item attributes or contextual attributes in a Journey Optimizer fragment?** They are not supported by default in Journey Optimizer fragments. However, you can use global variables instead.
* **Why may images from AEM Content Fragments not load?** AEM Content Fragments may include image fields that reference assets stored in AEM. Because Journey Optimizer receives only the relative path of those assets, images may not load unless the full publish URL is prepended.
* **How can I preview AEM Content Fragment field values before activating a campaign or journey?** When you insert AEM Content Fragment attributes into an email using a decision policy, click Simulate content before publishing to preview the result and verify that the highest-priority offer and its content fragment render as expected for a test profile.

**Troubleshooting:**

* Rendering may fail and cause an error in the Edge call (Journey Optimizer content fragments section): the fragment key is incorrect, or the fragment content is not valid.
* Images may not load (image fields of AEM Content Fragments that reference assets stored in AEM): Journey Optimizer receives only the relative path of those assets. Two workarounds, available until native support for AEM asset references is added:
    * Prepend the AEM publish domain to the asset reference field from the Content Fragment in the personalization editor; the image then resolves to its full publish URL at delivery time.
    * Store the publish URL in a dedicated text field within the Content Fragment and reference that text field directly as the image source in your personalization expression; this approach avoids manual URL construction and keeps the publish URL within the Content Fragment itself.

**Examples:**

* Journey Optimizer content fragments for mobile device models: to display different contents for several mobile device models, add the specified fragments, each pertaining to a different phone model, to the decision item you are using in the decision policy; in the detailed steps, the string of the Get function can be the device model entered in the decision item as the Fragment reference key, or a contextual attribute that would contain this device model ID.
* Global variable in a Journey Optimizer fragment: to use the sport variable in your fragment, reference it in the fragment, for example `Elevate your practice with new {{sport}} gear!`, and define it with the Let function within the decision policy block; here sport is defined with the decision item attribute: `{% let sport = item._cjmstage.value %}`.
* Temporarily unavailable fragments (AJO content fragments used in decision items): if your decision policy qualifies for two offers and each has a fragment, for example "20% off" and "30% off", and the second fragment is temporarily unavailable, with `required=false` the system renders the available offer (20% off) and skips the other fragment (30% off) instead of failing the journey or campaign. This improves reliability when content is still synchronizing.
* AEM Content Fragment field in an email: select the specific field from the AEM content fragment that should render in the area defined by the placement, for example the hero image URL field.
* AEM publish domain: the author domain `author-p12345-e67890.adobeaemcloud.com` becomes the publish domain `publish-p12345-e67890.adobeaemcloud.com` when `author` is replaced with `publish`.

**Related pages:**

* For more on AJO content fragments: Learn more about AJO content fragments (content-management/fragments.md)
* To tie an AEM Content Fragment to a decision item (prerequisite for leveraging AEM Content Fragments in a decision policy): Learn how to tie an AEM Content Fragment to a decision item (experience-decisioning/items.md)
* To add fragments to a decision item (Journey Optimizer content fragments, as in the example for several mobile device models): Learn how to add fragments to a decision item (experience-decisioning/items.md)
* For AEM Content Fragments in Decisioning, available to customers integrating Adobe Experience Manager as a Cloud Service or Managed Services with Adobe Journey Optimizer: AEM Content Fragments (integrations/aem-fragments-gs.md)
* When tagging your Content Fragment in Adobe Experience Manager with `ajo-enabled:{OrgId}/{SandboxName}` so that it is discoverable by Journey Optimizer: Learn how to create and assign a tag (integrations/aem-fragments.md)
* To preview how AEM Content Fragment field values will render before activating your campaign or journey: Learn more on simulating content (content-management/preview-test.md)

**Personas:**

* **marketer:** Can leverage Journey Optimizer content fragments in a decision policy by directly inserting the code or following the detailed steps. Can use global variables where AJO content fragments used in decision items do not support decision item attributes or contextual attributes by default. Can set the `required` flag to `true` to mark an AJO content fragment used in a decision item as mandatory; the default is `false`. The page states that, for AJO content fragments used in decision items, you cannot assign a Visual fragment; only expression fragments are supported. The page states that, for AJO content fragments used in decision items, Simulate content does not display the expression fragment on the Email channel. Can leverage AEM Content Fragments in a decision policy after making sure the fragment is tagged with `ajo-enabled:{OrgId}/{SandboxName}` and tied to the offer item. Can insert AEM Content Fragment attributes into an email by specifying a placement, or into a code-based experience in JSON or HTML with `aemContentReferencesMap`. Can use two workarounds for images from AEM Content Fragments: prepend the AEM publish domain, or store the publish URL in a text field. Where: "Leverage fragments in decision policies".

**Onboarding:**

* **Level:** Experienced
* **First minimal step:** Add your Journey Optimizer content fragments to the Fragments section of the decision item you use in the decision policy.
* **Success check:** For the Email channel, expression fragments associated with a decision item display correctly when you use Send proof or when the campaign is activated.
* **Previous:** Before leveraging Journey Optimizer content fragments in a decision policy, to add fragments to the decision item you are using: Learn how to add fragments to a decision item (experience-decisioning/items.md); Before leveraging AEM Content Fragments in a decision policy, to create and assign a tag so that the fragment is discoverable by Journey Optimizer: Learn how to create and assign a tag (integrations/aem-fragments.md)
* **Next:** Before activating your campaign or journey, to preview how AEM Content Fragment field values will render: Learn more on simulating content (content-management/preview-test.md)

+++

<!-- ai-section-version: 1 | source-hash: 2b8b849e -->
