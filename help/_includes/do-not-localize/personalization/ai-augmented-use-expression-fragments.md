---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** The page explains how to insert and reuse expression fragments in the personalization editor, work with implicit variables, use expression fragments inside `{{#each}}` loops, customize editable fields, and break inheritance with the original fragment.

**Intents:**

* Insert an expression fragment ID into content from the Fragments button on the left pane of the personalization editor.
* View information about an expression fragment and copy its Fragment ID, or open the expression fragment in another window to edit its content and properties.
* Hide the content of an expression fragment when you only need to compute variables.
* Use input variables declared outside of a fragment, and output variables calculated or defined inside a fragment, in campaign and journey content.
* Use expression fragments inside `{{#each}}` loops with global variables.
* Override the default values of the editable fields of an expression fragment, or paste the content of an expression fragment to break inheritance with the original fragment.

**Glossary:**

* **Fragment:** *(product-specific)* A reusable component that can be referenced across Journey Optimizer campaigns and journeys. Fragments allow you to prebuild multiple custom content blocks that marketing users can use to quickly assemble contents.
* **Implicit variables:** *(product-specific)* A capability that lets fragments use input variables and create output variables which can be used in campaign and journey content.
* **Input variable:** A variable declared outside of a fragment that the fragment can leverage when it is used in a campaign or journey action content.
* **Output variable:** A variable calculated or defined inside a fragment that is available for use in your contents.
* **Global variable:** In the context of loops, a variable defined in your message content, outside of the expression fragment. Expression fragments can reference it even when the fragment is called from within a `{{#each}}` loop.
* **render attribute:** The attribute that, set to `false`, hides the content of the expression fragment, for cases where you only need to compute variables.
* **Editable fields:** Portions of an expression fragment that have been made editable using variables. You can override their default values with the `<fieldId>="<value>"` code at the end of the fragment syntax.
* **Dynamic fragment resolution:** *(product-specific)* Resolving the fragment ID dynamically at runtime per recipient instead of statically embedding a fragment ID at design time, so that different profiles can receive entirely different content blocks within the same campaign or journey, based on profile attributes, dataset lookups, or context data.

**Guardrails:**

* You can add up to 30 fragments in a given delivery.
* Fragments can only be nested up to 1 level.
* You cannot activate your journey or campaign if a fragment with the Draft status is being used in it.
* You cannot pass the current iteration item of a `{{#each}}` loop (for example `product`) as a parameter to an expression fragment: parameter passing for loop-specific variables is not supported in the current implementation, and the fragment cannot directly access loop-scoped variables from the surrounding `{{#each}}` block.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Mobile message — variants: SMS
* Do not confuse: inserting the fragment ID (changes made to the original expression fragment are synchronized) ≠ Paste fragment (the content of the fragment is copied into the editor, the inheritance from the original fragment is broken and changes are not synchronized anymore)

**FAQ:**

* **Which expression fragments can I use in the personalization editor?** All the expression fragments that have been created or saved to the current sandbox. The list is sorted by creation date, with recently added expression fragments shown first, and you can refresh it.
* **Can I add a fragment with the Draft status to my content?** Yes, you can add any Draft or Live fragment. However, you cannot activate your journey or campaign if a Draft fragment is being used in it: at journey or campaign publication, draft fragments show an error and you need to approve them to be able to publish.
* **What happens when I edit an expression fragment whose fragment ID is already in my content?** The changes are synchronized. They are automatically propagated to all draft or live journeys and campaigns containing that fragment ID.
* **Can I add expression fragments to the `<head>` section?** Yes, you can add expression fragments to the `<head>` section of an email or content template.
* **Can an expression fragment use loop variables when it is called inside a `{{#each}}` loop?** Expression fragments can access global variables defined in your message content, but they cannot receive loop-specific variables as parameters.
* **How do I stop the content from being synchronized with the original fragment?** From the contextual menu, select Paste fragment to paste the content of the expression fragment into the editor. It becomes a standalone element that is no longer linked to the original fragment, and you can edit it as any other element in your code.

**Examples:**

* Hiding the content of an expression fragment with the render attribute: `Hi {{profile.person.name.firstName|fragment id='ajo:fragmentId/variantId' mode ='inline' render=false}}`
* Input variable: the `utm_content` variable is declared in the campaign content. When the fragment Hero block is used, it shows a link to which the `utm_content` parameter value is appended.
* Output variable: a fragment F1 initializes the `utm_campaign` and `utm_content` variables, and the link in the email content has these parameters appended.
* Use case for implicit variables: initialize tracking parameters of your emails, based on the current campaign or journey, and use these parameters in the personalized links added to the email content.
* At runtime, the system expands what is inside fragments and then interprets the personalization code from top to bottom. For example, a fragment F1 can pass variables to another fragment F2 sitting below, and a visual fragment F1 can pass variables to a nested expression fragment F2.
* Global variable inside a loop: the message content defines `{% let globalDiscount = 15 %}` and calls `{{fragment id='ajo:fragment123/variant456' mode='inline'}}` inside a `{{#each context.journey.actions.GetProducts.items as |product|}}` block, and the expression fragment (fragment123) references `{{globalDiscount}}`.
* Editable fields: overriding the value of a variable whose ID is "sports" with the "yoga" value displays "yoga" in the fragment content.

**Best practices:**

* Recommendation: when you need to use expression fragments in iterative contexts, reference global variables defined outside of the fragment.
* Recommended workarounds when you need to use expression fragments with data from a loop: include the personalization code directly within your `{{#each}}` block instead of using a fragment for loop-specific logic; if the fragment content is not loop-dependent, call the fragment before or after the iteration block; if you need to pass different values to a fragment across iterations, set global variables before each fragment call (though this limits flexibility).
* If you create an expression fragment that contains multiple line breaks and use it in Mobile message or push content, the line breaks are preserved, so make sure to test your Mobile message or push message before sending it.

**Related pages:**

* To learn more about fragments: [Learn more on fragments](/help/using/content-management/fragments.md)
* To open the personalization editor and use its personalization and authoring capabilities: [personalization editor](/help/using/personalization/personalization-build-expressions.md)
* To create fragments: [Learn how to create fragments](/help/using/content-management/create-fragments.md)
* To edit a fragment: [Learn how to edit a fragment](/help/using/content-management/manage-fragments.md)
* For Mobile message content: [Mobile message](/help/using/mobile/create-mobile-message.md)
* For push content: [push](/help/using/push/design-push.md)
* To test a Mobile message before sending it: [Mobile message](/help/using/mobile/send-mobile-message.md)
* To test a push message before sending it: [push](/help/using/push/send-push.md)
* For iterating over contextual data and working with loops: [iterating over contextual data](/help/using/personalization/iterate-contextual-data.md)
* To make your fragments customizable: [Learn how to make your fragments customizable](/help/using/content-management/customizable-fragments.md)
* To use dynamic fragments: [Learn how to use dynamic fragments](/help/using/content-management/dynamic-fragments.md)

**Personas:**

* **developer:** Can insert an expression fragment ID into the content from the Fragments button on the left pane of the personalization editor. Can set the `render` attribute to `false` to hide the content of an expression fragment when only computing variables. Can reference global variables defined in the message content from an expression fragment called within a `{{#each}}` loop. Can override the default value of an editable field with the `<fieldId>="<value>"` code at the end of the syntax. The page states that loop-specific variables cannot be passed as parameters to an expression fragment. Where: "Use expression fragments inside loops".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Open the personalization editor and select the Fragments button on the left pane.
* **Success check:** The list displays all the expression fragments that have been created or saved as fragments on the current sandbox.

+++

<!-- ai-section-version: 1 | source-hash: a7ffbc11 -->
