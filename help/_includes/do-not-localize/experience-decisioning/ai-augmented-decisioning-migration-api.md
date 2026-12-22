---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** Use the Decisioning Migration Service API to migrate Decision management objects from one sandbox to another through asynchronous workflows (dependency analysis, execution, optional rollback), and learn what the migration covers, how entities are mapped, and which Decisioning request, response, and event tracking formats your application code must use after migration.

**Intents:**

* Analyze the dependencies between a source sandbox and a target sandbox (attributes, segments, and dataset requirements) at sandbox, offer, or decision level.
* Migrate Decision management objects to Decisioning at sandbox, offer, or decision level, and monitor the migration workflow.
* Validate a completed migration, and roll back a completed migration if issues are discovered during validation.
* Plan the migration: what is covered, what requires manual action, how Decision management entities map to Decisioning entities, and how names are converted.
* Update client-side, server-side, or hybrid application code to use the Decisioning request and response formats.
* Implement event tracking with the Decisioning event schema (display, interact, and custom events).

**Glossary:**

* **Decisioning Migration Service API** *(product-specific)*: enables you to migrate Decision management objects from one sandbox to another; the migration process runs as asynchronous workflows that include dependency analysis, execution, and optional rollback capabilities. Base URL, Production: `https://decisioning-migration.adobe.io`.
* **Workflows and endpoints** *(product-specific)*:
    * Dependency workflow: identifies what needs to be mapped from Decision management to Decisioning in the target sandbox; `POST /workflows/generate-dependencies` and `GET /workflows/generate-dependencies/{id}`.
    * Migration workflow: executes the migration with the dependency mappings; `POST /workflows/migration` and `GET /workflows/migration/{id}`.
    * Rollback workflow: references the migration you want to revert; `POST /workflows/rollback` and `GET /workflows/rollback/{rollbackWorkflowId}`.
* **Migration level (`request-level`)**: query parameter of the dependency and migration requests; values `sandbox`, `offer`, or `decision` (migration scope). With `request-level=offer`, the body carries an `offersList` array of offer IDs; with `request-level=decision`, it carries a `decisionsList` array of decision IDs. In the migration request, `offersList[]` or `decisionsList[]` is required when `request-level` is `offer` or `decision` respectively.
* **Dependency mappings** *(product-specific)*: the dependency workflow output is used to build the mappings supplied in the `dependency` object of the migration request:
    * `profileAttributes`: maps source profile attributes to target profile attributes.
    * `contextAttributes`: maps source context attributes to target context attributes.
    * `segments`: maps each source segment key to a target segment identifier (`{namespace, id}`).
    * `datasetName`: the target Experience Event dataset used for the migration (`dependency.datasetName` is required in the migration request).
* **Other migration request fields** (`POST /workflows/migration`):
    * `imsOrgId` (required): your IMS Org ID.
    * `sourceSandboxDetails.sandboxName` (required): source sandbox that holds the Decision management entities.
    * `targetSandboxDetails.sandboxName` (required): target sandbox where the Decisioning entities are created.
    * `createDataStream`: `true` creates a new Journey Optimizer-enabled datastream; `false` reuses the one already attached to the dataset in `dependency.datasetName`.
* **Workflow resource fields** (returned by every workflow: dependency, migration, and rollback):
    * `id`: workflow identifier (UUID); poll its status with the matching `GET /{id}`.
    * `status`: lifecycle state, `New`, `Running`, `Completed`, or `Failed`; `Completed` means the dependency analysis is ready (dependency workflow) or the migration was successful (migration workflow).
    * `result`: present on `Completed`; the workflow output (for example, mappings of migrated objects and any warnings encountered during migration).
    * `errors[]`: present on `Failed`; structured error details (see also `result.error`).
    * `_links.self`: URL of the workflow resource.
* **Entity mapping** *(product-specific)*: Decision management entity → Decisioning entity, with the additional entities created or used during migration:
    * Decision → Selection Strategy (additional entities: Item Collection, Eligibility Rule, Ranking Formula); Decision Policy (additional entities: Item Count, Selection Strategies, Fallback Offer Item); Code Based Experience Campaign (additional entities: Decision Policy, Content, Channel Configuration, Journey Optimizer Fragments).
    * Placement → Channel Configuration; channel configurations/surfaces are created per Decision management placement, ensuring proper routing of decisioning responses.
    * Collection → Item Collection (additional entities: Unified Tags, Offer Items).
    * Collection Qualifier → Unified Tags.
    * Rule → Decisioning Rule.
    * Ranking Formula → Decisioning Ranking Formula.
    * Offer → Offer Item (additional entities: Eligibility Rule, Journey Optimizer Fragments, Unified Tags, Frequency Capping); Offer Item Schema; Journey Optimizer Fragments.
* **Naming conventions (`ExD_` prefix)** *(product-specific)*: the migration process applies naming conventions using the `ExD_` prefix to ensure consistency and prevent naming conflicts (Decision management name pattern → Decisioning name pattern):
    * Offer: `<offerName>` → `ExD_<offerName>`
    * Eligibility Rule: `<ruleName>` → `ExD_<ruleName>`
    * Ranking Formula: `<formulaName>` → `ExD_<formulaName>`
    * Collection: `<collectionName>` → `ExD_<collectionName>_<placementName>`
    * Decision → Selection Strategy: `<decisionName>` → `ExD_<decisionName>_selection_strategy_<index>`
    * Decision → Decision Policy: `<decisionName>` → `ExD_<decisionName>_<placementName>`
    * Journey Optimizer Fragment: `<offerName>` → `ExD_<offerName>_<placementName>_<index>`
    * Placement → Surface: `<placementName>` → `ExD_<placementName>` (spaces/dots converted to underscores)
    * Unified Tag: `<sourceName>, <targetName>` → `ExDMigration_<sourceName>_<targetName>`
    * CBE Campaign: `<decisionName>, <placementName>` → `Campaign for <decisionName> : <placementName>`
* **Additional attributes** (target location): offer attributes go to the "migratedofferattributes" field in the Personalized offer item schema; context attributes go to the "migratedcontextattributes" field in the schema attached to the dataset provided during migration.
* **Validation checklist**: four checks after the migration completes successfully: segments (resolve correctly in the target sandbox according to your mappings); attributes (profile attributes and context attributes exist in the target sandbox and are mapped correctly); Decisioning objects reviewed in the Journey Optimizer user interface (Offers (decision items), Eligibility rules, Ranking formulas, Selection strategies, Decision policies); datastream testing (if a datastream was created, test runtime delivery using the Edge Interact API).
* **Decision management Edge request (current)** *(product-specific)*: endpoint `POST https://edge.adobedc.net/ee/v2/interact`.
    * Headers: `Authorization: Bearer <IMS_ACCESS_TOKEN>`; `x-api-key: <API_KEY>` (from Developer Console); `x-gw-ims-org-id: <IMS_ORG_ID>` (format: `{ORG_ID}@AdobeOrg`); `x-request-id: <UNIQUE_REQUEST_ID>` (for tracing and deduplication); `Content-Type: application/vnd.adobe.xdm+json; schema="…/decision-request;version=1.0"`; `Accept: application/vnd.adobe.xdm+json; schema="…/decision-response;version=1.0"`; `x-sandbox-name: <SANDBOX_NAME>` (for example prod, dev).
    * Body parameters: `xdm:dryRun` (true/false; test requests without polluting reporting); `xdm:propositionRequests[]` (array of decision requests: `activityId` is the decision activity identifier, `placementId` the placement identifier, `itemCount` the maximum number of offers to return); `xdm:profiles[].xdm:identityMap` (identity mapping: email, ECID, etc.); `xdm:validateContextData` (strict context data validation flag); `xdm:responseFormat.xdm:includeContent` (include actual content vs. IDs only).
* **Decisioning Edge request (after migration)** *(product-specific)*: same Edge Network endpoint, `POST https://edge.adobedc.net/ee/v2/interact`, with the Decisioning request format. Key request fields: `query.identity.fetch` (identity types to resolve, for example `["ECID"]`); `event.xdm.environment.type` (`"browser"`, `"app"`, or `"server"`); `event.xdm.environment.browserDetails` (`viewportWidth`, `viewportHeight`, `userAgent`); `event.xdm.identityMap` (same identity mapping as Decision management); `event.xdm.timestamp` (ISO 8601 timestamp); `query.personalization.surfaces` (target surfaces, for example `["web://site.com/homepage"]`; replaces `decisionScope`); `query.personalization.schemas` (content schemas to return, for example `["json-content-item", "html-content-item"]`); `data.__adobe.ajo.allowDuplicateDecisionItems` (deduplication control, defaults to `true`; set `false` so an item that qualifies for multiple surfaces is returned only once, with the other surfaces receiving a fallback/empty item; replaces the Decision management `allowDuplicatePropositions`); `data.__adobe.ajo.dryRun` (test flag that suppresses feedback events for both reporting and capping counters; replaces the Decision management `xdm:dryRun`; remove before production).
* **Decisioning Edge response** *(product-specific)*: contains multiple handles organized by concern type: `personalization:decisions` (the offers), `locationHint:result`, and `state:store` (the cookies to persist). Key response fields: `handle[].type` (handle type); `payload[].id` (unique proposition instance ID, echoed back on display/interact events); `payload[].scope` (surface URI the proposition was resolved for); `payload[].scopeDetails.decisionProvider` (confirms engine is `AJO`); `payload[].scopeDetails.correlationID` (links decision instance to serving event); `payload[].scopeDetails.rank` / `payload[].scopeDetails.activity` (rank and campaign/action metadata for the proposition); `payload[].scopeDetails.characteristics.eventToken` (message-level tracking token); `payload[].scopeDetails.characteristics.subPropositions` (Base64-encoded array of the decision items, each carrying its own per-item `token`); `payload[].items[].schema` / `payload[].items[].data.content` (content schema and actual offer content (JSON/HTML) to render); `state:store` payload (the identity and cluster cookies to persist and forward on subsequent requests, server-side).
* **Event tracking fields (Decisioning event schema)** *(product-specific)*: `eventType` (event category: `decisioning.propositionDisplay` for an impression event, `decisioning.propositionInteract` for an interaction event); `_experience.decisioning.propositionEventType` (flags the event subtype with `{ "display": 1 }` or `{ "interact": 1 }`); `_experience.decisioning.propositionAction.tokens[]` (per-item token(s) identifying which served item(s) to increment counters for); `_experience.decisioning.propositions[]` (echo back the served proposition(s), including `id`, `scope`, and the full `scopeDetails` from the response, which carries `characteristics.subPropositions` and requires `decisionProvider`; you do not need to build an explicit `items[]` array).
* **Display, interact, and custom events**:
    * Display event: notifies Decisioning when an offer is shown to a user; provide the token(s) of the shown item(s), or omit `tokens` to increment the display counter for all items in `subPropositions`.
    * Interact event: tracks when a user clicks or engages with a displayed offer.
    * Custom event: treated as such if all of `display`/`interact`/`dismiss` are `0`, or if `eventType` is any value other than `decisioning.proposition<Display|Interact|Dismiss>`; it uses a customer-defined `eventType` and sets all of `display`/`interact`/`dismiss` to `0` in `propositionEventType` (classified as `OTHER`), is decoded like display events (multi-token filtering) against `subPropositions`, and is evaluated via the configured PQL.
* **Implementation patterns**: Decisioning supports three implementation approaches:
    * Client-side (Web SDK / Mobile SDK): the SDK handles all requests and cookie management automatically and stores and forwards both identity and cluster cookies with each request (Web SDK manages `kndctr_<OrgId>_identity` and `kndctr_<OrgId>_cluster`).
    * Server-side (Edge Network API): the application server POSTs directly to Edge Network and must manually manage cookie forwarding; it extracts browser cookies from incoming requests, forwards them to Edge Network via `meta.state.entries[]`, then returns cookies in the response; cookies must be explicitly forwarded in `meta.state.entries` for identity consistency.
    * Hybrid: combines server-side rendering (initial page load) with the client-side SDK (subsequent interactions); cookie handling is mixed (manual forwarding on the server side, automatic with Web SDK on the client side); ensure identity tokens from server-side rendering are available to the client-side SDK for consistent identity resolution.
* **End-to-end migration process**: five stages: Validate prerequisites; Call the Migration API; Draft Decisioning entities generation; Update client & server code; Activate & cutover. In the third stage the tooling creates Campaigns, Decision Policies, Selection Strategies, Offer Items, etc. in Draft state per entity mapping, and the page asks you to review all generated Decisioning objects in the target sandbox and validate naming, entity types, and references (nothing is customer-facing yet, Decision Management keeps serving live traffic). The last stage activates your Decisioning objects (strategies, policies, campaigns, surfaces) and shifts traffic away from Decision Management on your own timeline.

**Guardrails:**

* Only one workflow can run at a time per organization (hard limit): the Migration API allows only one workflow to run at a time per organization.
* Event tracking: you must implement event tracking using the Decisioning event schema to properly attribute decisioning results, enable frequency capping, and power AI-based ranking optimization.
    * `eventType` and `_experience.decisioning.propositionEventType` are both required.
    * For display and interact events, include exactly one event-type key set to `1` in `_experience.decisioning.propositionEventType` (each value is `1` or `0`); do not set multiple event types to `1` in the same object.
    * Interact events: you must provide exactly one token identifying the clicked item.
    * Pass the token exactly as received: do not modify it, and do not encode, parse, or alter it.

**Prerequisites and permissions:**

* Permissions: you need appropriate permissions in both the source and target sandboxes:
    * Source sandbox: read access to Decision management objects.
    * Target sandbox: create and edit access to Decisioning objects.
* Typical permissions include:
    * Manage / View Decisioning
    * Manage / View Decisions
    * Manage Offers
    * Manage Ranking Strategies
    * Manage Campaigns (if migrating campaign-related artifacts)
    * Manage / View Datastreams (if creating a datastream)
    * Manage / View Schemas
* Migration API request headers: all requests to the Decisioning Migration Service API (base URL `https://decisioning-migration.adobe.io`) require `Authorization: Bearer <IMS_ACCESS_TOKEN>`, `x-gw-ims-org-id: <IMS_ORG_ID>`, and `Content-Type: application/json`.
* Target sandbox preparation (before running a migration, ensure your target sandbox is properly configured):
    * Attributes: verify that required profile attributes and context attributes exist in the target sandbox, or prepare mappings for them.
    * Segments: ensure required segments exist in the target sandbox, or plan to map them using namespace and ID.
    * Dataset: identify a dataset name to use for the migration (`dependency.datasetName`).
    * Datastream: decide whether the migration should create a datastream (`createDataStream`).
* The dataset in `dependency.datasetName` must be attached to a datastream that is enabled for Journey Optimizer Edge (Web SDK) calls, and its schema is used to add the migrated context attributes.
* When source sandbox ≠ target sandbox, the following items are required:
    * Profile Attributes: must exist in target sandbox or have pre-defined mappings.
    * Segment IDs: must be pre-created in target sandbox with old→new ID mappings.
    * Identity Mapping: must be configured for consistent identity resolution.
* Also stated without the cross-sandbox condition (under the out-of-scope items): profile attributes and segment memberships must already exist in the target sandbox before running the migration; segment IDs must be pre-created in the target sandbox, and you must supply an old→new ID mapping in the Migration API request for segment resolution.
* Event dataset schema: associate the Decisioning field group to your event dataset schema before migration; in Experience Platform, add the `Experience Event - Proposition Details` field group and ensure these fields are mapped: `_experience.decisioning.*`, `_experience.decisioning.propositionAction.tokens`, `_experience.decisioning.propositionEventType`.

**Applicability:**

* Applies (In-Scope: what is covered; the Migration API handles these items and capabilities):
    * Use cases: only inbound/Edge decisioning use cases are in scope; outbound or OD in Journey Optimizer Email channel migration are supported but require manual updates.
    * Code-Based Experience Campaigns: automatically created during migration, one Campaign per migrated decision scope in the target sandbox.
    * Decision scopes: one Decision management Decision Scope maps to one Selection Strategy + one Decision Policy + one Campaign in Decisioning, ensuring proper entity hierarchy.
    * Offer characteristics: preserved in the `offer_item_custom_attributes` field group on the "Personalized Offer Items – Experience Decisioning" schema, maintaining custom metadata.
    * Context attributes: added to the Experience Event schema in the `custom_context_attributes` field group for tracking and personalization.
    * API-only eligibility rules: eligibility rules created via API only (not in the Decision management UI) are migrated and remain API-only in Decisioning; UI-created rules are also migrated.
* Applies (sandbox condition, stated in the target sandbox preparation note): the target sandbox can be the same as the source sandbox; the migration process handles this scenario and ensures data integrity regardless of whether objects are migrated within the same sandbox or to a different one.
* Does not apply (Out-of-Scope: not covered or requires manual action; items that require manual action or are not supported by the migration tooling):
    * Decisioning Placements: no Placements are created by the migration tooling; you must create these manually in Decisioning before or after migration based on your architecture.
    * Placement-level capping: placement-level frequency capping is not migrated.
    * Offer content types: offers are migrated only if their content type is JSON or Text; offers with other content types (for example HTML, images) are not migrated and require manual recreation in Decisioning.
    * Profile attributes and segment memberships: never created or edited by the migration tooling.
    * Data collection code changes: client-side and server-side event tracking code changes are not automated; your implementation team must update event collection to use Decisioning request/response formats and decisioning event schemas.

**Terminology:**

* Canonical name: Decisioning Migration Service API — variants: Decisioning Migration API, Migration API
* Canonical name: Decision management — Acronym: OD
* Synonyms: "roll back" = "revert" (a completed migration)
* Do not confuse: "Decision management" ≠ "Decisioning": the source sandbox holds the Decision management entities, and the Decisioning entities are created in the target sandbox
* Do not confuse: "Decision management Edge request" ≠ "Decisioning Edge request": both use the Edge Network endpoint, but with different payload structures and field names
* Do not confuse: the per-item `token` ≠ `scopeDetails.characteristics.eventToken`: the `token` values come from the decoded `subPropositions` array, while `eventToken` is a different, message-level token

**FAQ:**

* **Can the target sandbox be the same as the source sandbox?** Yes. The target sandbox can be the same as the source sandbox, and the migration process handles this scenario and ensures data integrity regardless of whether objects are migrated within the same sandbox or to a different one.
* **Can I roll back a completed migration?** Yes. If you discover issues during validation, you can roll back a completed migration to restore the target sandbox to its previous state, by creating a rollback workflow with `POST /workflows/rollback` that references the migration you want to revert.
* **What happens if I create a workflow while another workflow is in progress?** The Migration API allows only one workflow to run at a time per organization, so you receive a `409 Conflict` error response ("A workflow is already in progress..."). Wait for the in-progress workflow to complete, or retrieve the workflow ID and poll its status.
* **Which offers are migrated?** Offers are migrated only if their content type is JSON or Text; offers with other content types (for example HTML, images) are not migrated and require manual recreation in Decisioning.
* **Does the migration create Placements in Decisioning?** No. No Placements are created by the migration tooling, so you must create them manually in Decisioning before or after migration based on your architecture.
* **Which token do I pass in `propositionAction.tokens` on display and interact events?** The per-item `token` copied from the decoded `characteristics.subPropositions` array, passed exactly as received, and not `scopeDetails.characteristics.eventToken`, which is a different, message-level token. Interact events take exactly one token; for display events, tokens are optional.

**Troubleshooting:**

* `409 Conflict` error response ("A workflow is already in progress..."): documented context is an attempt to create a new workflow while another is in progress. Documented resolution: wait for the in-progress workflow to complete, or retrieve the workflow ID and poll its status; once the current workflow finishes, you can create a new one.
* Migration workflow `status` field shows `Failed`: review the `errors[]` array and the `result.error` field for details about what went wrong.
* The corresponding display/interact counter will not increment: documented context is that either `eventType` or `_experience.decisioning.propositionEventType` is missing.

**Examples:**

* Sandbox-level dependency analysis (dependency workflow): `POST https://decisioning-migration.adobe.io/workflows/generate-dependencies?request-level=sandbox` with the body `{ "imsOrgId": "<IMS_ORG_ID>", "sourceSandboxDetails": { "sandboxName": "<SOURCE_SANDBOX_NAME>" }, "targetSandboxDetails": { "sandboxName": "<TARGET_SANDBOX_NAME>" } }`.
* Sandbox-level migration (migration workflow): `POST https://decisioning-migration.adobe.io/workflows/migration?request-level=sandbox` with `"createDataStream": true` and the `dependency` object `{ "profileAttributes": { "sourceAttr1": "targetAttr1" }, "segments": { "sourceSegmentKey1": { "namespace": "<TARGET_SEGMENT_NAMESPACE>", "id": "<TARGET_SEGMENT_ID>" } }, "contextAttributes": { "sourceCtx1": "targetCtx1" }, "datasetName": "<TARGET_DATASET_NAME>" }`, next to `imsOrgId`, `sourceSandboxDetails`, and `targetSandboxDetails`.
* Offer-level and decision-level migration bodies: `"offersList": ["offer-id-1", "offer-id-2"]` with `request-level=offer`; `"decisionsList": ["decision-id-1", "decision-id-2"]` with `request-level=decision`.
* Rollback (rollback workflow): `POST https://decisioning-migration.adobe.io/workflows/rollback` with the body `{ "rollbackWorkflowId": "<MIGRATION_WORKFLOW_ID>" }`.
* Datastream testing, if the migration created a datastream: `POST https://edge.adobedc.net/ee/or2/v1/interact?configId=<DATASTREAM_ID>` with the headers `Content-Type: application/json` and `x-request-id: <uuid>` and the body `{ "events": [ ... ] }`.
* Decisioning Edge request body (server-side example, `POST https://edge.adobedc.net/ee/v2/interact`): `"surfaces": ["web://my-web/IP_NLI_HP_GET_LOAN_WIDGET"]`, `"eventType": "decisioning.propositionFetch"`, `"allowDuplicateDecisionItems": false`, and `meta.state.entries` with the keys `kndctr_<ORG>_AdobeOrg_identity` and `kndctr_<ORG>_AdobeOrg_cluster`.
* Decisioning Edge response sample: `"decisionProvider": "AJO"`, `"scope": "web://my-web/IP_NLI_HP_GET_LOAN_WIDGET"`, `"rank": 1`, `locationHint:result` with `{ "scope": "EdgeNetwork", "hint": "ind1", "ttlSeconds": 1800 }`, and `state:store` cookies with `"maxAge": 1800` (`kndctr_<ORG>_AdobeOrg_cluster`) and `"maxAge": 34128000` (`kndctr_<ORG>_AdobeOrg_identity`).
* Decoded `characteristics.subPropositions` sample: items `ExD_Personal Loan Offer` (`"score": 997.0`), `ExD_Home Loan Offer` (`"score": 995.0`), `ExD_Auto Loan Offer` (`"score": 994.0`), and `ExD_Fallback Offer` (`"itemSelection": { "selectionDetail": { "selectionType": "fallback" } }`), each with its own `token` (for example `CLaefQnVLcLbCtzEXV3Jeg`).
* Event samples (each wrapped in `header` and `body.xdmEntity`): display event with `"eventType": "decisioning.propositionDisplay"`, `"propositionEventType": { "display": 1 }`, and `"tokens": ["CLaefQnVLcLbCtzEXV3Jeg", "ALlB5KV1B0e+CpHoahi7Ew"]`; interact event with `"eventType": "decisioning.propositionInteract"`, `"propositionEventType": { "interact": 1 }`, and `"tokens": ["CLaefQnVLcLbCtzEXV3Jeg"]`; custom event with `"eventType": "add-to-cart"`, `"propositionEventType": { "display": 0, "interact": 0, "dismiss": 0 }`, and `"tokens": ["CLaefQnVLcLbCtzEXV3Jeg"]`.

**Best practices:**

* Dependency workflow: the page marks the sandbox-level dependency analysis (`request-level=sandbox`) as "recommended first", and says to start with a sandbox-level analysis to get a complete view of all dependencies.

**Related pages:**

* To learn about the benefits and capabilities of Decisioning compared to Decision management: [Migrate from Decision management to Decisioning](/help/using/experience-decisioning/migrate-to-decisioning.md)
* To learn how to assign Decisioning permissions: [Get started with Decisioning](/help/using/experience-decisioning/gs-experience-decisioning.md)
* For the full list of permissions: [Built-in permissions](/help/using/administration/ootb-permissions.md)
* For more information about sandbox management: [Use and assign sandboxes](/help/using/administration/sandboxes.md)
* For Decisioning guardrails and limitations: [Decisioning guardrails and limitations](/help/using/experience-decisioning/decisioning-guardrails.md)
* For getting started with Decisioning APIs: [Get started with Decisioning APIs](/help/using/experience-decisioning/api-reference/getting-started.md)

**Personas:**

* **developer:** Can create a dependency analysis workflow with `POST /workflows/generate-dependencies`, setting `request-level` to `sandbox`, `offer`, or `decision`. Can run the migration with `POST /workflows/migration`, supplying the `dependency` object, and poll it with `GET /workflows/migration/{id}`. Can roll back a completed migration with `POST /workflows/rollback`, passing the migration workflow ID in `rollbackWorkflowId`. The page states that the Migration API allows only one workflow to run at a time per organization. The page states that you must implement event tracking using the Decisioning event schema, and `eventType` and `_experience.decisioning.propositionEventType` are both required. The page states that display and interact events must include exactly one event-type key set to `1` in `_experience.decisioning.propositionEventType`. The page states that you must provide exactly one token for an interact event and pass each token exactly as received. Where: "Migration workflow".

**Onboarding:**

* **Level:** Experienced
* **First minimal step:** Start with a sandbox-level dependency analysis: send `POST /workflows/generate-dependencies?request-level=sandbox` with `imsOrgId`, `sourceSandboxDetails`, and `targetSandboxDetails` in the body.
* **Success check:** When the dependency workflow `status` shows `Completed`, the dependency analysis is ready. When the migration workflow `status` shows `Completed`, the migration was successful and `result` includes mappings of migrated objects and any warnings.
* **Previous:** To learn about the benefits and capabilities of Decisioning compared to Decision management: [Migrate from Decision management to Decisioning](/help/using/experience-decisioning/migrate-to-decisioning.md); To learn how to assign Decisioning permissions: [Get started with Decisioning](/help/using/experience-decisioning/gs-experience-decisioning.md)
* **Next:** For Decisioning guardrails and limitations: [Decisioning guardrails and limitations](/help/using/experience-decisioning/decisioning-guardrails.md); For getting started with Decisioning APIs: [Get started with Decisioning APIs](/help/using/experience-decisioning/api-reference/getting-started.md)

+++

<!-- ai-section-version: 1 | source-hash: 0ed825ac -->
