---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page describes the personalization helpers (Default Fallback Value, `if`, `unless`, `each`, `with`, `let`, `abort`, `parseJson`, `valueAtPath`, `url`, `datasetLookup`, `executionMetadata` and `encrypt`), with their syntax, parameters, limitations and examples.

**Intents:**

* Return a default fallback value when a profile attribute or journey event attribute is empty or null.
* Render content conditionally with the `if` and `unless` helpers and the `else` and `elseif` statements.
* Iterate over an array with the `each` helper, change the evaluation token with the `with` helper, or store an expression as a variable with the `let` function.
* Stop message delivery during rendering with the `abort` helper.
* Parse a JSON string, extract a value from a data path, or retrieve data from Adobe Experience Platform record datasets with the `parseJson`, `valueAtPath` and `datasetLookup` helpers.
* Track links and insert deep links with the `url` helper, capture custom key-value pairs with the `executionMetadata` helper, and encrypt expression values in query parameters with the `encrypt` helper.

**Glossary:**

* **Default Fallback Value helper** *(product-specific)*: returns a default fallback value if an attribute is empty or null.
* **`if` helper** *(product-specific)*: defines a conditional block that is rendered if the expression evaluation returns true, otherwise it is skipped. An `else` statement specifies a block of code to execute if the same condition is false; an `elseif` statement specifies a new condition to test if the first statement returns false.
* **`unless` helper** *(product-specific)*: defines a conditional block that is rendered if the expression evaluation returns false.
* **`each` helper** *(product-specific)*: iterates over an array. Inside the block, the keyword this refers to the individual array items and `{{@index}}` renders the index of the array element.
* **`with` helper** *(product-specific)*: changes the evaluation token of template-part. It can also define a shortcut variable, for example to alias long variable names to shorter ones.
* **`let` function** *(product-specific)*: stores an expression as a variable to be used later in a query.
* **`abort` helper** *(product-specific)*: stops message delivery when it is reached during rendering. Its optional parameters are `code` (abort code included in the raised error) and `description` (human-readable reason for aborting).
* **`parseJson` helper** *(product-specific)*: parses a JSON string (`jsonStr`, a data reference or a literal JSON string) and stores the parsed object in a template variable (`result`) so you can access fields directly in personalization expressions.
* **`valueAtPath` helper** *(product-specific)*: assigns a value from a data path (`path`, positional parameter) to a template variable (`result`), optionally using a 0-based index (`idx`) to extract a specific element from arrays or collections.
* **`url` helper** *(product-specific)*: tracks links, shortens URLs and inserts deep links in your mobile message content. Parameters: `originalUrl` (the URL to shorten), `type` (the link type; `DEEPLINK` opens a specific screen in a mobile app) and `action` (the tracking action; `CLICK` tracks clicks on the link).
* **`datasetLookup` helper** *(product-specific)*: retrieves data from Adobe Experience Platform record datasets during personalization, so you can use field values that are not stored on the profile or in the event payload. Retrieved fields are referenced with `{{result.fieldId}}`, where `result` is the value passed to the `result` parameter.
* **`executionMetadata` helper** *(product-specific)*: dynamically captures and stores custom key-value pairs into the message execution context. `key` is the metadata name and `value` is the metadata to persist. Upon runtime, the value is added to the existing Message Feedback Event Dataset under `_experience.customerJourneyManagement.messageExecution.metadata`.
* **`encrypt` helper** *(product-specific)*: encrypts any expression value at render time (commonly a profile attribute, a token, or a stringified JSON structure built in the expression) before it is written into a query parameter on tracking links or landing pages, and stores the result in a template variable. Only the values wrapped with the helper are encrypted; the rest of the URL is unchanged. You can apply it to one parameter, several, or all parameters in a link, depending on your URL design and length constraints.
* **`encrypt` result format**: a dot-separated string `keyName.version.nonce.authTag.cipherText`; all segments except `keyName` and `version` are URL-safe Base64 encoded without padding.
* **Template variable**: the variable named by the `result` parameter of `parseJson`, `valueAtPath` and `encrypt`, which stores the helper output.

**Guardrails:**

* `valueAtPath`: the `idx` value must identify an existing item in the array or collection.
* `valueAtPath`: the `path` parameter must be a data path. PQL expressions are not supported.
* `executionMetadata`: a maximum of 50 key-value pairs per action (hard limit).
* `executionMetadata`: the total metadata payload is limited to 2 KB per action. If the 2 KB limit is exceeded, the message is still delivered, but any key-value pair can be truncated.
* `executionMetadata`: metadata is not captured for profiles excluded from the action; no metadata entry is created for that profile in the dataset.
* `executionMetadata`: not visible when the content itself is displayed.
* `encrypt`: `dataPath` must resolve to a string.
* `encrypt`: `keyName` and `version` must be static string literals; dynamic references are not supported. If `version` is omitted, the encryption key service resolves the default version.
* `encrypt`: decryption is handled outside Journey Optimizer, on your landing pages, apps, or APIs. Plan key lifecycle and rotation with your security team so historical payloads can still be decrypted where needed.
* `encrypt`: revoked keys must not be used for new encryption. Follow your security policy for rotation and decommissioning.
* `encrypt`: the encryption process is resource-intensive, so using the function may impact throughput at render time.

**Prerequisites and permissions:**

* `encrypt`: an administrator must create at least one active key in the sandbox-level key registry.

**Applicability:**

* Default Fallback Value helper: applies to Profile attributes and Journey events.
* `abort` helper: currently in Limited Availability.
* `datasetLookup` helper: currently available to all customers as a limited availability release.
* `executionMetadata`: applies to any native action from your campaigns or journeys.
* `executionMetadata`: does not apply to custom actions or to inbound channels (Web, Code-based experience, In-App Message, Content Cards).
* `executionMetadata` in Orchestrated campaigns: execution metadata can also be used in queries and in personalization. This capability is only available for a set of organizations (Limited Availability); to gain access, contact your Adobe representative.
* `encrypt`: currently only available for the Email channel.

**Terminology:**

* Canonical name: Default Fallback Value helper — variants: default fallback value.
* Canonical name: `let` function — variants: Let.
* Canonical name: `executionMetadata` helper — variants: Execution Metadata helper, Execution Metadata function, execution metadata.
* Canonical name: `encrypt` helper — variants: `Encrypt` function, Encrypt.
* Canonical name: `datasetLookup` helper — variants: Dataset lookup.
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Platform.
* Do not confuse: `if` helper (block rendered when the expression evaluation returns true) ≠ `unless` helper (block rendered when the expression evaluation returns false).

**FAQ:**

* **What does the Default Fallback Value helper return?** A default fallback value if an attribute is empty or null.
* **How do I refer to the current array item inside an `each` block?** Use the keyword this inside the block; the index of the array element is rendered with `{{@index}}`.
* **What happens when the `abort` helper is executed?** Delivery is aborted. Use a conditional block such as `{%#if%}` to control when the helper runs.
* **What happens if the execution metadata payload exceeds 2 KB per action?** The message is still delivered, but any key-value pair can be truncated.
* **Is the whole URL encrypted by the `encrypt` helper?** No. Only the values you wrap with this helper are encrypted; the rest of the URL is unchanged.
* **Where can I use the `encrypt` helper?** It is currently only available for the Email channel.

**Troubleshooting:**

* Rendering throws an exception (`valueAtPath`): the `idx` index is outside the available range.
* Personalization fails at render time (`encrypt`): using a revoked or otherwise non-active key should cause the personalization to fail at render time, so a message is not sent with an invalid key.

**Examples:**

* Default Fallback Value helper: `Hello {%=profile.personalEmail.name.firstName ?: "there" %}!` displays `there` if the `firstName` attribute of the profile is empty or null.
* `if` helper: render different store links based on the profile country code, determine the email address extension (".edu", ".org" or other) to add a conditional link, or show conditional content based on audience membership (`profile.segmentMembership.get("ups").get("5fd513d7-d6cf-4ea2-856a-585150041a8b").status = "existing"`).
* `let` function: calculate the total sum of prices for products in the cart with prices between 100 and 1000, by combining `let`, `each` and `if`.
* `abort` helper: inside `{%#if profile.person.email = ""%}`, `{{abort code='ERR_001' description='Missing email'}}` aborts delivery with the provided code and description; rendering proceeds when `email` is present.
* `executionMetadata`: append a specific ID to each delivery sent to each profile, then export the enriched execution metadata for downstream reconciliation with an external reporting platform. `{{executionMetadata key="firstName" value=profile.person.name.firstName}}` with `profile.person.name.firstName` = "Alex" results in `{"key": "firstName", "value": "Alex"}`.
* `encrypt`: `{{encrypt profile.person.email keyName="email-key" version="1" result="enc"}}{{enc}}` returns a value such as `email-key.1.RkFrZU5vbmNlQUJD.T3V0cHV0QXV0aFRhZ0Fh.am9obkBleGFtcGxlLmNvbQ`.

**Related pages:**

* To iterate over nested arrays from a custom action response with the `each` helper: [Using custom action responses in native channels](/help/using/action/action-response.md)
* For deep links inserted with the `url` helper: [deep links](/help/using/email/deeplinks.md)
* For `datasetLookup` dataset enablement, parameter details, examples, and testing: [Use Adobe Experience Platform data for personalization](/help/using/personalization/aep-data-perso.md)
* For custom actions, which do not support the `executionMetadata` helper: [custom actions](/help/using/action/action.md)
* To create the keys used by the `encrypt` helper: [Learn how to create and manage keys](/help/using/personalization/url-parameter-encryption.md)

**Personas:**

* **developer:** Can parse a JSON string with `parseJson` and extract a value from a data path with `valueAtPath`, optionally using a 0-based `idx` index. With `datasetLookup`, it can retrieve data from Adobe Experience Platform record datasets during personalization. With `executionMetadata`, it can capture custom key-value pairs into the message execution context. Upon runtime, the value is added to the Message Feedback Event Dataset under `_experience.customerJourneyManagement.messageExecution.metadata`. Where: "Glossary".

**Onboarding:**

* **Level:** Experienced
* **First minimal step:** Select any element from your channel content inside a campaign or a journey and, using the personalization editor, add the `executionMetadata` helper to this element.
* **Success check:** Upon runtime, the metadata value is added to the existing Message Feedback Event Dataset.
* **Previous:** To create at least one active key in the sandbox-level key registry, which the `encrypt` helper requires: [Learn how to create and manage keys](/help/using/personalization/url-parameter-encryption.md)
* **Next:** For `datasetLookup` dataset enablement, parameter details, examples, and testing: [Use Adobe Experience Platform data for personalization](/help/using/personalization/aep-data-perso.md)

+++

<!-- ai-section-version: 1 | source-hash: 82c77e3c -->
