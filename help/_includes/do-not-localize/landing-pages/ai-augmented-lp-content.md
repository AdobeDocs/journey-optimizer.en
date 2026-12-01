---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to design landing page-specific content in Journey Optimizer: use the built-in form component for opt-in, opt-out and subscription scenarios, embed a published form on a Data Capture landing page, and use primary page context in a subpage.

**Intents:**

* Design landing page content with the same components as for an email.
* Add the built-in Form component to a landing page and configure its checkboxes, text fields and Call to action section for opt-in, opt-out and subscription scenarios.
* Define the landing page-specific styles of the form component content in the Fields, Checkboxes, Buttons, Form layout and Form error sections.
* Embed a published form on a Data Capture landing page and define what happens after submit in the Follow up type section.
* Use contextual data coming from the primary page in a subpage, for example to display a message that depends on the subscription list checkbox a user selected.

**Glossary:**

* **Form component** *(product-specific)*: The landing page-specific component that enables users to select and submit their choices from a landing page.
* **Click-through landing page** *(product-specific)*: A landing page created without a Form component. The landing page is displayed to users, but they are not required to submit any form.
* **Opt in if checked**: Users need to check the box to consent (opt-in).
* **Opt out if checked**: Users need to check the box to remove their consent (opt-out).
* **Opt in if checked, opt out if unchecked**: A single checkbox for opt-in/opt-out. Users need to check the box to consent (opt-in), and uncheck it to remove their consent (opt-out).
* **Subscription list** (update option): The subscription list selected for the checkbox is updated if the profile selects this checkbox.
* **Channel (email)** (update option): The opt-in or opt-out applies to the whole channel. For example, if a profile that opts out has two email addresses, both addresses are excluded from all your communications.
* **Email identity** (update option): The opt-in or opt-out only applies to the email address that was used to access the landing page. For example, if a profile has two email addresses, only the one that was used to opt in receives communications from your brand.
* **Call to action** *(product-specific)*: The section of the Form component that defines the behavior of the button in the Form component, upon clicking it (Redirect URL, Confirmation text, Link to a subpage) and in case an error occurs (Redirect URL, Error text, Link to a subpage).
* **Follow up type** *(product-specific)*: The section of the landing page content designer, used when you embed a form, that defines what happens after submit: Form defined (use the Thank you page action configured in the embedded form), Published landing page (redirect to another published landing page) or External URL (redirect to a full URL).
* **Primary page context** *(product-specific)*: Contextual data coming from the primary page that you can use in a subpage of the same landing page, available in the Edit personalization window under Contextual attributes > Landing Pages > Primary Page Context > Subscription.

**Guardrails:**

* The built-in Form component can only be used once on the same page.
* Each subscription list can be used only once on a primary page.
* For opt-in/opt-out checkboxes, Make form field mandatory is selected by default. If this option is enabled and the user does not select the checkbox, the form cannot be submitted.
* When Make form field mandatory is checked for a Text field, the landing page can only be submitted if the user has filled in this field. If a mandatory field is not filled in, an error message displays when the user submits the page.
* Only published forms can be selected on a Data Capture landing page.
* When using primary page context, if there is a special character such as a hyphen in the expression, you must escape the text including the hyphen.

**Applicability:**

* The embedded form experience applies to Data Capture landing pages only.

**Terminology:**

* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Experience Platform

**FAQ:**

* **Can I create a landing page without a Form component?** Yes. You can create a click-through landing page without a Form component: the landing page is displayed to users, but they are not required to submit any form.
* **What is the difference between the Channel (email) and Email identity options?** With Channel (email), the opt-in or opt-out applies to the whole channel. With Email identity, it only applies to the email address that was used to access the landing page.
* **Where are the submissions of an embedded form sent?** Submissions are sent to the streaming connection and dataset configured in the form preset.
* **How do I change the content or Thank you page behavior of an embedded form?** Use Edit form in the Embed form section; the form opens in a new tab.
* **What happens if a user selects the two checkboxes linked to two subscription lists in the primary page context example?** Both texts display on the subpage.

**Troubleshooting:**

* **Duplicate subscription list error**: Each subscription list can be used only once in the form. If a checkbox already updates a subscription list and the additional update upon submitting the form uses the same list, the page returns a duplicate subscription list error. Select a different list for the additional update.

**Examples:**

* Primary page context: you link two checkboxes of the Form component on the primary page to two different subscription lists. On the "thank you" subpage, you insert the subscription lists through Add personalization and add conditions with the personalization editor helper functions, so that the message corresponding to the selected checkbox is displayed upon submitting the form.

**Related pages:**

* To use the same components as for an email: Use Email Designer content components (email/content-components.md)
* To create forms: Learn more about creating forms (landing-pages/lp-forms.md)
* To follow the accessibility guidelines when designing content: Design accessible content (email/accessible-content.md)
* For subscription lists: subscription lists (landing-pages/subscription-list.md)
* To configure a subpage for the Link to a subpage action: subpage (landing-pages/create-lp.md)
* To go back to the landing page properties after saving: landing page properties (landing-pages/create-lp.md)
* To preview style settings with a simulation method: Learn more about testing landing pages (landing-pages/create-lp.md)
* For the duplicate subscription list error: Learn more about landing page errors (landing-pages/landing-page-errors.md)
* For the Data Capture landing page type: Data Capture (landing-pages/get-started-lp.md)
* For the Thank you page action used by Form defined: Create and use forms for your landing pages (landing-pages/lp-forms.md)
* To change the form content or Thank you page behavior: Learn more about editing forms (landing-pages/lp-forms.md)
* For the full workflow of landing page creation, testing and publishing with a form: Leverage the form in a landing page (landing-pages/lp-forms.md)
* To add conditions with helper functions: Get started with Helper functions (personalization/functions/functions.md)

**Personas:**

* **marketer:** Can drag and drop the landing page-specific Form component from the left palette into the main workspace. Can edit checkbox labels, add text fields and define the Call to action section. Can choose whether each checkbox updates a subscription list, the Channel (email) or the Email identity. The page states that the Form component can only be used once on the same page. Where: "Use the form component".

**Onboarding:**

* **Level:** Beginner
* **First minimal step:** Drag and drop the landing page-specific Form component from the left palette into the main workspace.
* **Next:** After you save your content, go back to the landing page properties: landing page properties (landing-pages/create-lp.md)

+++

<!-- ai-section-version: 1 | source-hash: 4f931a36 -->
