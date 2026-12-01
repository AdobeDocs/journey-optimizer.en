---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to capture the JSON response returned by a custom action and use its fields to guide journey decisions, personalize messages, and handle errors.

**Intents:**

* Define a sample of the successful response your endpoint returns in the Response (success response) field of a custom action.
* Capture a failure payload by selecting Define a failure response payload and providing an example that matches the payload your endpoint returns when the call fails.
* Use custom action response fields in journey conditions, subsequent actions, and message personalization.
* Branch on the call outcome in the timeout and error path of a journey with the built-in jo_status_code field or, if a failure payload is configured, with one of its fields.
* Inspect the payload returned by the action in the actionsHistory section of the test mode logs.
* Reference a response field with the `@action{<action name>.<field path>}` syntax, optionally with a default value.

**Glossary:**

* **Response (success response) field:** The custom action field where you paste an example of the successful response your endpoint returns. The sample defines the fields that Journey Optimizer retrieves each time the action is called. *(product-specific)*
* **Failure response payload:** An optional example of the payload your endpoint returns when the call fails, captured by selecting Define a failure response payload. When configured, its fields are available under the `errorResponse` node. *(product-specific)*
* **jo_status_code:** A built-in field used to branch on the call outcome. It is available even when no response payload is defined. Possible values include `http_<code>` (HTTP status code returned by the API call, such as `http_200` or `http_400`), `timedout` (the call timed out), `capped` (the call was blocked by capping) and `internalError` (an internal error occurred). *(product-specific)*
* **currentActionField:** In a response field expression on a collection, refers to the current item. *(product-specific)*
* **actionsHistory:** The section of the test mode logs where you inspect the payload returned by the action. For failed calls, the logs include the failure payload if one is configured. *(product-specific)*

**Guardrails:**

* The complete response must be a JSON object. A bare array as the response is not supported.
* Arrays can be included inside an object. Scalar arrays are supported; heterogeneous arrays are not supported.
* Only newly created custom actions include the jo_status_code field by default. To use it with an existing custom action, update and save the action, for example by updating its description.
* If no failure response payload is configured, the `errorResponse` node is not available.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: failure response payload — variants: failure payload
* Canonical name: timeout and error path — variants: timeout or error branch, alternative path in case of a timeout or error

**FAQ:**

* **Can the response of a custom action be an array?** No. The complete response must be a JSON object; return an object instead, placing the array inside a field.
* **Where are the response fields available in a journey?** In the advanced editor of a condition, the response fields are available under the Context node. For message personalization, they are available under Contextual attributes > Journey Orchestration > Actions.
* **When is an action call considered in error?** When the returned HTTP code is greater than 2xx or when another error occurs. In that case, the journey follows the configured timeout or error branch.
* **Does each profile trigger a call?** Yes. Each profile entering the custom action triggers a call, even if the endpoint returns the same response for every profile.
* **Can custom action response fields be used in native-channel messages?** Yes, in supported native-channel personalization (email, push, mobile messages).
* **How do I provide a default value for a response field?** Use `@action{<action name>.<field path>, defaultValue: <expression>}`, for example `@action{ActionLoyalty.points, defaultValue: 0}`.

**Troubleshooting:**

* **Response fields are unavailable:** Confirm that the Response sample is valid JSON and reflects the endpoint's response structure and field types.
* **The call follows the timeout or error branch:** Inspect `jo_status_code` and, if configured, the failure payload in the test mode logs.

**Examples:**

* Loyalty use case: when the person enters the restaurant, your local endpoint sends a call with the profile's loyalty information. A condition checks the number of loyalty points, you can send a push if the profile is a gold customer, and if an error is detected in the call, a custom action notifies your system administrator.
* Success response sample: `{"customerID": "xY12hye", "status": "gold", "points": 1290}`, where `customerID` is a query parameter.
* Failure response sample: `{"message": "customer not found"}`, used in the condition `@action{ActionLoyalty.errorResponse.message} == "customer not found"`.
* Condition on the call outcome: `@action{ActionLoyalty.jo_status_code} == "http_400"`.
* Supported response: `{"body": ["val1", "val2"], "points": 1290}`. Not supported: the bare array `["val1", "val2"]` and the heterogeneous array `{"values": [20, "aafw", false]}`.
* Collection expression: `count(@action{MyAction.MyCollection.all(currentActionField.description == "abc")})`.

**Best practices:**

* Verify that the field types of the success response sample match the actual response.
* The shape of the failure response sample should match the real failure response.

**Related pages:**

* To create or open a custom action: [Configure a custom action](/help/using/action/about-custom-action-configuration.md)
* For arrays and nested data in native-channel personalization: [Iterate over contextual data with Handlebars](/help/using/personalization/iterate-contextual-data.md#custom-action-responses)
* For the expression syntax used to reference response fields: [Field references](/help/using/building-journeys/expression/field-references.md)
* For expressions on collections: [Collection management functions](/help/using/building-journeys/expression/collection-management-functions.md)

**Personas:**

* **developer:** Can reference a custom action response field with `@action{<action name>.<field path>}`, for example `@action{ActionLoyalty.status}`. Can provide a default value with `@action{<action name>.<field path>, defaultValue: <expression>}`. Can use currentActionField to refer to the current item of a collection. Where: "Expression syntax".
* **admin:** Can paste an example of the successful response the endpoint returns in the Response (success response) field of a custom action. Can select Define a failure response payload and provide an example of the payload the endpoint returns when the call fails. The page states that the failure payload fields are available under the errorResponse node when configured. Where: "Configure the custom action".

**Onboarding:**

* **Level:** Experienced
* **First minimal step:** Create or open a custom action, then paste an example of the successful response your endpoint returns in the Response (success response) field.
* **Previous:** To create or open a custom action: [Configure a custom action](/help/using/action/about-custom-action-configuration.md)

+++

<!-- ai-section-version: 1 | source-hash: 2afe6225 -->
