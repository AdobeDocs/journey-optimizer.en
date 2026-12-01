---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** The Throttling API lets you create, configure, deploy and monitor a throttling configuration that limits the number of events Adobe Journey Optimizer sends per second to external endpoints.

**Intents:**

* Create, retrieve, update, deploy, undeploy and delete a throttling configuration with the commands of the Throttling API.
* Check whether a throttling configuration can be deployed with the `canDeploy` command.
* Set up the Throttling API Postman collection with the `{JO_HOST}`, `{BASE_PATH}` and `{SANDBOX_NAME}` variables.
* Restrict the number of connections to an external system while also throttling the external calls, with one throttling configuration and one capping configuration on the same endpoint.
* Interpret the validation status and the error codes returned when creating, updating, deleting or deploying a throttling configuration.

**Glossary:**

* **Throttling configuration** *(product-specific)*: The object that the Throttling API creates and deploys to limit the number of events sent per second. It has the attributes `name`, `description`, `urlPattern`, `methods` and `maxThroughput`.
* **`urlPattern`** *(product-specific)*: The endpoint URL of a throttling configuration. Wildcards are allowed. Throttling applies only when the request URL matches the deployed `urlPattern`.
* **`methods`** *(product-specific)*: The HTTP methods of a throttling configuration, such as GET, POST, PUT.
* **`maxThroughput`** *(product-specific)*: The max call throughput of a throttling configuration.
* **`maxHttpConnections`** *(product-specific)*: An optional parameter, available in the Capping API only, that restricts the number of connections Journey Optimizer opens to the external system.
* **Validation status** *(product-specific)*: The status returned when a throttling configuration is created or updated, identified by its Unique ID: `ok` or `error`.
* **`forceDelete`** *(product-specific)*: A parameter of the `delete` command that undeploys and deletes a deployed throttling configuration in only one API call.
* **`{JO_HOST}`**: The Journey Optimizer Gateway URL, a variable of the Postman collection.
* **`{BASE_PATH}`**: The entry point for the API, a variable of the Postman collection.
* **`{SANDBOX_NAME}`**: The header `x-sandbox-name` (for example, `prod`) corresponding to the sandbox name where the API operations take place, a variable of the Postman collection.

**Guardrails:**

* Only one throttling configuration is currently allowed per organization. If a migration requires both the previous and the new host of an endpoint to be covered at the same time, contact Adobe Customer Care.
* A throttling configuration must be defined on a production sandbox, given through `x-sandbox-name` in the headers.
* A throttling configuration is applied at organization level.
* A throttling configuration is active only after calling the deploy endpoint.
* The attributes `maxThroughput`, `urlPattern` and `methods` are mandatory. The `name` and `description` attributes are optional.
* The `maxThroughput` value of a throttling configuration must be in the 200-5000 range (hard limit).
* Wildcards are not allowed in the host part of the `urlPattern`, so a throttling configuration is tied to its endpoint host.
* When the limit set in the Throttling API is reached, further events are queued for up to 6 hours. This value cannot be modified. Events still queued after 6 hours are dropped and reported with an `actionExecutionError` status of `timedout`.
* Under sustained heavy backlog, an event can remain unread by the queue for around 24 hours, at which point the underlying queue infrastructure removes it directly, without generating a step event.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: throttling configuration — variants: throttling config, configuration
* Do not confuse: "Throttling API" ≠ "Capping API"

**FAQ:**

* **When does a throttling configuration become active?** Only after calling the deploy endpoint.
* **What happens to events when the throttling limit is reached?** Further events are queued for up to 6 hours. Events still queued after 6 hours are dropped and reported with an `actionExecutionError` status of `timedout`.
* **Is it required to undeploy a deployed throttling configuration before updating it?** No. When a configuration already deployed is updated, the new values are taken into account immediately and the underlying system resources are automatically adapted. This is optimal compared to undeploying then redeploying the configuration.
* **What happens when a throttling configuration is undeployed?** It is marked as inactive at runtime level, pending events continue to be processed during 24 hours, and it is then deleted in the runtime service. After it has been undeployed, it is possible to update and redeploy it, which creates a new runtime configuration that is considered in the upcoming actions execution.
* **What should be checked when a custom action endpoint changes host?** Verify that the active `urlPattern` still matches the new URL, then update and redeploy the throttling configuration if needed.
* **How can a deployed throttling configuration be deleted in one API call?** Use the `delete` command with the `forceDelete` parameter, which undeploys and deletes the configuration.
* **How can `maxHttpConnections` be set for a throttled endpoint?** Use the Throttling API to set the throttling threshold and the Capping API to set `maxHttpConnections`. Both configurations can co-exist for one endpoint. When calling the Capping API, you can set the capping threshold to something higher than the throttling threshold so the capping rule effectively never comes into play.

**Troubleshooting:**

* `ERR_THROTTLING_CONFIG_100`: `throttling config: <mandatory attribute> required`.
* `ERR_THROTTLING_CONFIG_101`: `throttling config: maxThroughput is required and must be greater than or equal to 200 and less than or equal to 5,000`.
* `ERR_THROTTLING_CONFIG_104`: `throttling config: malformed url pattern`.
* `ERR_THROTTLING_CONFIG_105`: `throttling config: wildcards not allowed in host part of the url pattern`.
* `ERR_THROTTLING_CONFIG_106`: `throttling config: invalid payload`.
* `THROTTLING_CONFIG_DELETE_FORBIDDEN_ERROR: 1456`: `Can't delete a deployed throttling config. Undeploy it before deleting it`.
* `THROTTLING_CONFIG_DELETE_ERROR: 1457`: `Can't delete throttling config: unexpected error occurs`.
* `THROTTLING_CONFIG_DEPLOY_ERROR: 1458`: `Can't deploy throttling config: unexpected error occurs`.
* `THROTTLING_CONFIG_UNDEPLOY_ERROR: 1459`: `Can't undeploy throttling config: unexpected error occurs`.
* `THROTTLING_CONFIG_GET_ERROR: 1460`: `Can't get throttling config: unexpected error occurs`.
* `THROTTLING_CONFIG_UPDATE_NOT_ACTIVE_ERROR: 1461`: `Can't update throttling config: runtime version is not active`.
* `THROTTLING_CONFIG_UPDATE_ERROR: 1462`: `Can't update throttling config: unexpected error occurs`.
* `THROTTLING_CONFIG_NON_PROD_SANDBOX_ERROR: 1463`: `Operation not allowed on throttling config: non prod sandbox`. Returned with status 400 when trying to create a throttling configuration on a non-prod sandbox.
* `THROTTLING_CONFIG_CREATE_ERROR: 1464`: `Can't create throttling config: unexpected error occurs`.
* `THROTTLING_CONFIG_CREATE_LIMIT_ERROR: 1465`: `Can't create throttling config: only one config allowed per org`. Returned with status 400 when trying to create another throttling configuration.
* `THROTTLING_CONFIG_ALREADY_DEPLOYED_ERROR: 14466`: `Can't deploy throttling config: already deployed`.
* `THROTTLING_CONFIG_NOT_FOUND_ERROR: 14467`: `throttling config not found`.
* `THROTTLING_CONFIG_NOT_DEPLOYED_ERROR: 14468`: `Can't undeploy throttling config: not deployed yet`.
* Code `4000`, family `INTERNAL_ERROR`, message `INTERNAL ERROR`: returned with status 500 when the given sandbox does not exist.

**Examples:**

* Throttling configuration for an external endpoint: `name` `throttling-config-external`, `urlPattern` `https://api.example.org/data/2.5/*`, `methods` `["POST", "PUT"]`, `maxThroughput` `4000`.
* Creation and deployment of a new throttling configuration uses the API calls `list`, `create`, `candeploy` and `deploy`.
* Update and deployment of a throttling configuration not yet deployed uses the API calls `list`, `get`, `update`, `candeploy` and `deploy`.
* Undeployment and deletion of a deployed throttling configuration uses the API calls `list`, `undeploy` and `delete`.
* Update of a throttling configuration already deployed uses the API calls `list`, `get` and `update`.

**Related pages:**

* To restrict the number of connections with the `maxHttpConnections` parameter of the Capping API: [Learn how to work with the Capping API](/help/using/configuration/capping.md)

**Personas:**

* **developer:** Can list, create, deploy, undeploy, update, retrieve and delete a throttling configuration with the Throttling API commands. Can check if a configuration can be deployed with the `canDeploy` command. Can define a configuration with the mandatory `urlPattern`, `methods` and `maxThroughput` attributes and the optional `name` and `description` attributes. Can undeploy and delete a deployed configuration in only one API call with the `forceDelete` parameter. Can set up the Postman collection with the `{JO_HOST}`, `{BASE_PATH}` and `{SANDBOX_NAME}` variables. The page states that the `maxThroughput` value must be in 200-5000 range. Where: "Throttling API description & Postman collection".

**Onboarding:**

* **Level:** Beginner
* **First minimal step:** Retrieve existing throttling configurations with the `list` API call.
* **Success check:** A GET on the configuration after deployment returns a `state` of `deployed` and `hasBeenDeployed` set to `true`.

+++

<!-- ai-section-version: 1 | source-hash: 23f15a74 -->
