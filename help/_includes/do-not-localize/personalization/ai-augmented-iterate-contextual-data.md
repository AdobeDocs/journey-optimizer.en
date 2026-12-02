---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** The page explains how to iterate over arrays from contextual data sources such as events, custom action responses and dataset lookups with the Handlebars `{{#each}}` helper in messages, and how to work with arrays in Journey expressions when configuring journey activities.

**Intents:**

* Iterate over an array from a journey event in native channels (email, push, mobile message) with `{{#each}}`, using the path `context.journey.events.<event_ID>.<fieldPath>`.
* Display an array returned in a custom action response, using the path `context.journey.actions.<actionName>.<fieldPath>`.
* Iterate over the results of a Dataset Lookup activity at `context.journey.datasetLookup.<activityID>.entities`, filter them with `{{#if}}` or calculate totals while iterating.
* Use the journey technical properties `context.journey.technicalProperties.journeyUID` and `context.journey.technicalProperties.supplementalId` to include the journey ID in a message or to filter an array to the item of the current journey instance.
* Pass array values from an event to custom action parameters with Journey expression functions such as `first`, `all` and `serializeList`.
* Pass an array of values as lookup keys to a Dataset Lookup activity with `list()`.

**Glossary:**

* **`{{#each}}` helper** *(product-specific)*: The Handlebars helper used to iterate over arrays, with the syntax `{{#each arrayPath as |item|}} ... {{/each}}`, where `arrayPath` is the path to the array data and `item` is any variable name you prefer.
* **Event data** *(product-specific)*: Data from journey events (business events, unitary events), available when the journey is triggered by an event.
* **Custom action responses** *(product-specific)*: Data returned from external API calls via custom actions.
* **Dataset lookup** *(product-specific)*: Enriched data retrieved from Adobe Experience Platform datasets by the Dataset Lookup activity during journey runtime, stored as an array.
* **`entities`** *(product-specific)*: In the path `context.journey.datasetLookup.<activityID>.entities`, the array of enriched data retrieved from the dataset.
* **Technical properties** *(product-specific)*: Journey metadata such as the journey ID and supplemental identifiers.
* **`@index`, `@first`, `@last`**: Handlebars special variables within loops: `@index` is the current iteration index (0-based), `@first` is true for the first iteration and `@last` is true for the last iteration.
* **`serializeList(list, delimiter, addQuotes)`** *(product-specific)*: Journey expression function that joins a list into a string; in the page example, `","` uses a comma as delimiter and `true` adds quotes around each string element.

**Guardrails:**

* Journeys cannot create dynamic loops where one action node is executed multiple times for each item in an array: you cannot execute a custom action once per array item dynamically or create multiple journey branches based on array length.
* Expression fragments used within `{{#each}}` loops cannot receive loop-scoped variables as fragment parameters; fragments can access global variables that are defined in the message content outside of the fragment.
* If an event ID is a number (for example, `1697323153`), wrap it in backticks in the expression path; without backticks, the PQL parser raises a syntax error.
* The Handlebars variables `@index`, `@first` and `@last` are only available within `{{#each}}` loops in message personalization.
* Large arrays can impact journey performance: keep event payloads under 50KB total, custom action response payloads should be under 100KB, and limit the number of lookup keys and returned entities for dataset lookup results.

**Prerequisites and permissions:**

* Custom actions must be configured with a response payload to iterate over their responses in a message.

**Terminology:**

* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Platform
* Canonical name: Experience Data Model — Acronym: XDM — variants: XDM format
* Do not confuse: "Journey expressions" ≠ "Handlebars personalization": in journey configuration (such as custom action parameters or conditions), you use the Journey expression editor with functions like `first`, `all` and `serializeList`; in message content, you use Handlebars syntax with `{{#each}}` loops.
* Do not confuse: `currentEventField` ≠ `currentDataPackField` ≠ `currentActionField`: use `currentEventField` to reference each item of an event array, `currentDataPackField` for data source collections (Adobe Experience Platform), and `currentActionField` for custom action response collections.

**FAQ:**

* **Can I nest `{{#each}}` blocks?** Yes. You can nest multiple `{{#each}}` blocks for multi-level arrays.
* **How do I reference an event whose ID is a number?** Wrap the event ID in backticks in the expression path, for example ``context.journey.events.`1697323153`.fieldName``.
* **How do I provide fallback content when an array is empty?** Use the `{{else}}` clause inside the `{{#each}}` block.
* **Can a journey execute a custom action once per array item?** No. Journeys cannot create dynamic loops where one action node is executed multiple times for each item in an array; the page recommends patterns such as passing the entire array or a serialized list to a single custom action.
* **Can I pass the current loop item to an expression fragment?** No. Loop-scoped variables cannot be passed as fragment parameters; include the personalization logic directly in the loop, call the fragment outside of the loop, or use global variables that the fragment can access.
* **Where are dataset lookup results available in a message?** At `context.journey.datasetLookup.<activityID>.entities`, as an array you can iterate over.

**Troubleshooting:**

* **Array not displaying** (the array iteration is not showing any content): possible causes are an incorrect path (verify the exact path for the context source), an empty array (add an `{{else}}` clause), or data not available yet (ensure the custom action, event, or dataset lookup activity has been executed before the message activity in your journey flow).
* **Syntax errors** (expression validation fails or the message does not render): common mistakes are missing closing tags (every `{{#each}}` must have a `{{/each}}`), an incorrect variable name (ensure consistent use of the variable name throughout the block) and incorrect path separators (use dots, not slashes or other characters).
* **Expression fragments not working in loops** (an expression fragment does not display expected content inside an `{{#each}}` loop, or shows empty or unexpected output): possible causes are trying to pass loop variables as parameters, a fragment that expects a parameter that is not available from within the loop, and a fragment that references a variable that only exists within the loop scope. The page's solutions are to define global variables in the message that the fragment can access, to include the personalization logic directly in the loop, or to call the fragment outside of the loop if it does not need loop-specific data.

**Examples:**

* Cart items from an event: `{{#each context.journey.events.event_ID.productListItems as |product|}}` displays `product.name`, `product.quantity` and `product.priceTotal` for each item of a `productListItems` array (standard XDM format) in the event schema.
* Dataset Lookup configuration for product details: lookup keys `list(@event{purchase_event.products.sku})` and fields to return `["SKU", "category", "price", "name"]`, then iterate over `context.journey.datasetLookup.3709000.entities` in the message.
* Single value for a custom action query parameter: `@event{YourEventName.commerce.productListItems.first(currentEventField.priceTotal > 0).SKU}` returns `"SKU-1"` for the page's sample event.
* Comma-separated list for a query parameter: `serializeList(@event{YourEventName.commerce.productListItems.all(currentEventField.priceTotal > 0).SKU}, ",", true)` returns `"SKU-1,SKU-3"` for the page's sample event.
* Array of objects in a custom action request body: define `products` as type `listObject`, mark it as `Variable`, define the object fields, set the collection expression `@event{YourEventName.commerce.productListItems.all(currentEventField.priceTotal > 0)}` in Advanced mode and map the fields in the collection mapping UI.
* Supplemental identifier filter: `{%#if booking.bookingInfo.bookingNum = context.journey.technicalProperties.supplementalId%}` inside a loop over `context.journey.events.event_ID.bookingList` displays only the booking identified by the supplemental ID that triggered the journey instance.
* Cart abandonment scenario: a custom action "GetCartRecommendations" (POST) receives `cartItems` as type `listObject` from `@event{cartAbandonment.commerce.productListItems.all(currentEventField.quantity > 0)}`, and the email iterates over both `context.journey.events.cartAbandonment.productListItems` and `context.journey.actions.GetCartRecommendations.recommendations`.

**Best practices:**

* Choose variable names that clearly indicate what you are iterating over (for example `product` in `{{#each products as |product|}}` rather than `{{#each items as |item|}}`).
* Use `{{#if}}` within loops for conditional content.
* For large arrays, consider limiting the number of iterations, for example with `{{#if @index < 5}}` to display only the first 5 items.
* Recommended patterns instead of dynamic looping in the journey flow: send all items at once to a single custom action, have the external API accept multiple IDs and return combined results in a single call, pre-compute values from arrays at the profile level with computed attributes, or extract a single value with `first` or `head`.
* Before running a live journey, test the custom action using the "Send test request" feature in the action configuration, and use journey test mode to verify iterations, especially when using custom actions or dataset lookups.

**Related pages:**

* For message personalization basics: [Get started with personalization](/help/using/personalization/personalize.md)
* For the `{{#each}}` helper and the `{{else}}` clause: [Helper functions](/help/using/personalization/functions/helpers.md)
* For a complete example of date formatting from event timestamps: [Formatting a timestamp from a context event](/help/using/personalization/functions/dates.md)
* To configure the response payload of a custom action: [Use API call responses](/help/using/action/action-response.md)
* To configure a custom action: [Configure a custom action](/help/using/action/about-custom-action-configuration.md)
* To configure the Dataset Lookup activity: [Dataset Lookup activity](/help/using/building-journeys/dataset-lookup.md)
* For supplemental identifiers: [Use supplemental identifiers in journeys](/help/using/building-journeys/supplemental-identifier.md)
* For Orchestrated campaign enrichment collections and target attributes: [Add personalization in Orchestrated campaigns](/help/using/orchestrated/add-personalization.md)
* For the syntax of Journey expressions: [Journey expression editor](/help/using/building-journeys/expression/expressionadvanced.md)
* For passing collections to custom actions: [Pass collections into custom action parameters](/help/using/building-journeys/collections.md)
* For the `first` and `all` functions: [Collection management functions](/help/using/building-journeys/expression/collection-management-functions.md)
* For the `serializeList` function: [`serializeList` function](/help/using/building-journeys/functions/list-functions.md)
* For the `head` function: [`head`](/help/using/personalization/functions/arrays-list.md)
* To pre-calculate values from arrays at the profile level: [computed attributes](/help/using/audience/computed-attributes.md)
* For journey limits: [Guardrails and limitations](/help/using/start/guardrails.md)
* For detailed examples and workarounds with fragments in loops: [using expression fragments inside loops](/help/using/personalization/use-expression-fragments.md)
* To verify iterations: [journey test mode](/help/using/building-journeys/testing-the-journey.md)
* For custom action issues: [Troubleshoot your custom actions](/help/using/action/troubleshoot-custom-action.md)

**Personas:**

* **developer:** Can extract a single value from an event array with `first`, or build a comma-separated list of values with `all` and `serializeList`, to pass as custom action query parameters. Can pass an array of objects in a custom action request body by defining a field as type `listObject` and marking it as `Variable`. Can reference each item with `currentEventField` for event arrays, `currentDataPackField` for data source collections and `currentActionField` for custom action response collections. Can pass an array of values as lookup keys to a Dataset Lookup activity with `list()`, then iterate over `context.journey.datasetLookup.<activityID>.entities` in the message. The page states that event payloads should be kept under 50KB total and custom action response payloads should be under 100KB. Where: "Work with arrays in Journey expressions".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Replace `arrayPath` in `{{#each arrayPath as |item|}}` with the path to your array data.
* **Success check:** In the message preview, the iteration displays correctly.
* **Next:** To test the configuration before running a live journey: [journey test mode](/help/using/building-journeys/testing-the-journey.md)

+++

<!-- ai-section-version: 1 | source-hash: 6262fa17 -->
