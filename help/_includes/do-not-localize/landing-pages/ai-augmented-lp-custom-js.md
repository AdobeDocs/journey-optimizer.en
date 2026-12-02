---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** You can define landing page content in Journey Optimizer using custom JavaScript, initialized with the `lpRuntimeReady` event and the `lpRuntime` object, to add custom behaviors such as validation before form submission, custom form submissions, custom analytics calls and dynamic forms.

**Intents:**

* Insert custom JavaScript into landing page content by importing existing HTML content, by adding the HTML content component to the canvas, or by entering or pasting the code directly into the content designer.
* Initialize custom JavaScript code with the `lpRuntimeReady` event and the `lpRuntime` object.
* Attach a method during the lifecycle of the form submission with hooks, for example to perform form validation before the form is submitted.
* Perform a custom form submission with the `submitForm` or `submitFormPartial` method.
* Get the form data as a JSON object with the `getFormData` method and pass it to `submitForm`.
* Add listeners of input fields and attach a custom analytics call trigger.

**Glossary:**

* **`lpRuntimeReady` event** *(product-specific)*: The event triggered post successful initialization of the library. Its callback is executed with the `lpRuntime` object.
* **`lpRuntime` object** *(product-specific)*: "Landing page Runtime", the main library identifier. It exposes hooks, form submission methods, and other utility methods that can be used in custom JavaScript.
* **Hooks** *(product-specific)*: Used to attach a method during the lifecycle of the form submission: `addBeforeSubmitHook` (custom hook to be called before form submission; returns true to continue submission, else returns false to block submission), `addOnFailureHook` (custom hook to be called on failed form submission) and `addOnSuccessHook` (custom hook to be called on successful form submission).
* **`submitForm`** *(product-specific)*: The method that submits the form and handles the post submission flow.
* **`submitFormPartial`** *(product-specific)*: The method that also submits the form but skips the post submission flow. For example, if a redirect to a success page is configured post successful submission, that redirection does not happen in case of partial form submission.
* **`getFormData`** *(product-specific)*: The utility method that gets the `formData` in the form of a JSON object, which can be passed to `submitForm` for form submission.
* **`disableDefaultFormSubmission`** *(product-specific)*: The global variable that disables the default form submission when it is set to `true`.

**Guardrails:**

* To initialize your JavaScript code, you must use the `lpRuntimeReady` event.
* When the form submission is handled by custom JavaScript, the default submission needs to be disabled explicitly by setting the global variable `disableDefaultFormSubmission` to `true`.
* Currently, you cannot display JavaScript in action when previewing the landing page.

**Terminology:**

* Canonical name: Landing page Runtime — variants: lpRuntime, LpRuntime
* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer

**FAQ:**

* **How do I insert custom JavaScript into landing page content?** Import existing HTML content and select the file which includes your custom JavaScript code, drag and drop the HTML content component into the canvas and add your JavaScript into the component source code, or enter or paste JavaScript code directly into the content designer.
* **Can I see my JavaScript in action when previewing the landing page?** No. Currently, you cannot display JavaScript in action when previewing the landing page.
* **How do I block a form submission when validation fails?** Use the `addBeforeSubmitHook` hook: it returns true to continue submission, else returns false to block submission.
* **What is the difference between `submitForm` and `submitFormPartial`?** `submitForm` submits the form and handles the post submission flow. `submitFormPartial` also submits the form but skips the post submission flow: for example, a redirect to a success page configured post successful submission does not happen.
* **What needs to be done when the form submission is handled by custom JavaScript?** The default submission needs to be disabled explicitly by setting the global variable `disableDefaultFormSubmission` to `true`.

**Examples:**

* Validation before form submission: an `addBeforeSubmitHook` hook returns the result of a function that checks if a checkbox is selected.
* Partial form submission: in a form with multiple checkboxes on the page, on checking any checkbox the data is saved to the backend with `getFormData` and `submitFormPartial`, without waiting for the user to select the submit button.
* Custom analytics tags: listeners of input fields attach a custom analytics call trigger.
* Dynamic form: a change on an input toggles the `hidden` class of the element that contains a text input.

**Related pages:**

* To import existing HTML content that includes custom JavaScript: [Import your email content](/help/using/email/existing-content.md)
* To use the HTML content component: [Use Email Designer content components](/help/using/email/content-components.md)
* To code your own content: [Code your own email content](/help/using/email/code-content.md)
* To preview the landing page: [previewing the landing page](/help/using/landing-pages/create-lp.md)

**Personas:**

* **developer:** Can initialize custom JavaScript in a landing page with the `lpRuntimeReady` event, whose callback is executed with the `lpRuntime` object. Can attach the `addBeforeSubmitHook`, `addOnFailureHook` or `addOnSuccessHook` hook during the lifecycle of the form submission. Can perform custom form submissions with the `submitForm` or `submitFormPartial` method. Can get the `formData` in the form of a JSON object with the `getFormData` method and pass it to `submitForm`. The page states that, for custom form submission, the default submission needs to be disabled explicitly by setting `disableDefaultFormSubmission` to `true`. Where: "Glossary".

**Onboarding:**

* **Level:** Experienced
* **First minimal step:** Drag and drop the HTML content component into the canvas and show the source code to add your JavaScript into the component.

+++

<!-- ai-section-version: 1 | source-hash: 6f8dc785 -->
