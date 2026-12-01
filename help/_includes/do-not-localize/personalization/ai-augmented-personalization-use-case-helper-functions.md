---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This use case shows how to personalize the body of a cart abandonment email in a journey with the `upperCase` string function, the `each` helper and the `if` helper.

**Intents:**

* Personalize the body of an email message that targets customers who have left items in their shopping cart but have not completed their purchase.
* Insert the customer's first name in capital letters with the `upperCase` string function and the First name token of the Profile attributes.
* List the items that are in the cart with the `each` helper and the `productListItems` array of the journey event.
* Insert a product-specific note with the `if` helper when the related product is in the cart.
* Test the journey with the Test toggle and Trigger an event, verify that there is no error, then publish the journey.

**Glossary:**

* **Cart content:** Contextual information from the journey, used in this use case to list the items in the cart and to insert a product-specific note. *(product-specific)*
* **`upperCase` string function:** The function used in this use case to insert the customer's first name in capital letters. *(product-specific)*
* **`each` helper:** The helper used in this use case to list the items that are in the cart. *(product-specific)*
* **`if` helper:** The helper used in this use case to insert a product-specific note if the related product is in the cart. *(product-specific)*
* **event_name and event_ID:** In the examples of this use case, event_name represents the name of your event and event_ID represents the ID of your event.

**Guardrails:**

* Contextual attributes are available only after the journey context has been passed to the message.
* The test mode works only with test profiles.

**Prerequisites and permissions:**

* Before you start, ensure you know how to configure a unitary event, a journey that starts with an event, an email message in your journey and the body of an email.
* You must add an initial event and the email to a journey before you can add cart-specific information to the email.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Adobe Experience Platform — Acronym: AEP

**FAQ:**

* **Why must the event and the email be added to a journey before adding cart-specific information?** The cart content is contextual information from the journey.
* **When are Contextual attributes available in the Edit HTML window?** Contextual attributes are available only after the journey context has been passed to the message.
* **How do you specify the product in the `if` condition?** In the Expression editor, specify the product name after the `name` token with the syntax `= "product_name"`, where product_name represents the name of your product.
* **Which profiles does the test mode work with?** The test mode works only with test profiles, and the email is sent to the address of the test profile.
* **What do event_name and event_ID represent in the expressions?** event_name represents the name of your event and event_ID represents the ID of your event.

**Examples:**

* First name in capital letters: `{%= upperCase(profile.person.name.firstName) %}`.
* List of cart items: `{{#each context.journey.events.event_ID.productListItems as |product|}}` wraps an HTML table with the tokens `{{product.name}}`, `{{product.quantity}}` and `${{product.priceTotal}}`, closed by `{{/each}}`.
* Product-specific note, where the product name is "Juno Jacket": ````{%#if context.journey.events.`event_ID`.productListItems.name = "Juno Jacket" %}```` followed by the note "Due to longer than usual lead times on the Juno Jacket, please expect item to ship two weeks after purchase." and `{%/if%}`. In the test, the email contains the note about the Juno Jacket because this product is in the cart.

**Related pages:**

* For the `upperCase` string function: [String functions](/help/using/personalization/functions/string.md)
* For the `each` and `if` helpers: [Helpers](/help/using/personalization/functions/helpers.md)
* For comprehensive examples of iterating over different data sources (events, custom action responses, and other contextual data): [Iterate over contextual data with Handlebars](/help/using/personalization/iterate-contextual-data.md)
* To configure a unitary event: [Work with journey events](/help/using/event/about-events.md)
* To configure a journey that starts with an event: [Design your journey](/help/using/building-journeys/using-the-journey-designer.md)
* To configure an email message in your journey: [Create an email](/help/using/email/create-email.md)
* To configure the body of an email: [Design content from scratch in Journey Optimizer](/help/using/email/content-from-scratch.md)
* For another personalization use case: [Personalization with profile information, context, and offer](/help/using/personalization/personalization-use-case.md)
* For a personalization use case with a decision-based offer: [Personalization with decision-based offer](/help/using/offers/offers-e2e.md)

**Personas:**

* **developer:** Can create an event whose schema includes the `productListItems` array and define all the fields from this array as payload fields. Can insert the customer's first name in capital letters with `{%= upperCase(profile.person.name.firstName) %}`. Can list the cart items with `{{#each context.journey.events.event_ID.productListItems as |product|}}` and the `{{product.name}}`, `{{product.quantity}}` and `{{product.priceTotal}}` tokens. Can insert a product-specific note with the `if` helper and the syntax `= "product_name"` after the `name` token. The page states that Contextual attributes are available only after the journey context has been passed to the message. Where: "Examples".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Create an event whose schema includes the `productListItems` array.
* **Success check:** The email is sent to the address of the test profile.

+++

<!-- ai-section-version: 1 | source-hash: 6642dc64 -->
