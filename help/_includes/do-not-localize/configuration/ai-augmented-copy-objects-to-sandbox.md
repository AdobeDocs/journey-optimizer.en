---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** Copy Journey Optimizer objects such as journeys, campaigns, custom actions, content templates, or fragments from a source sandbox to a target sandbox by using package export and import.

**Intents:**

* Add an object to an existing package or to a new package in the source sandbox, with Add to package from the More actions icon of the object inventory, such as the journeys list.
* Publish a package from the Packages tab of the Administration > Sandboxes menu and track the status of its publication from the Jobs tab.
* Import a published package into a target sandbox from the Browse tab of the Sandboxes menu.
* Choose, for each object and dependency of a package during import, to create a new one or use an existing one in the target sandbox.
* Review the copy result of an import job with View imported objects and View import details.
* Prepare the target sandbox for orchestrated campaigns and Decisioning objects before importing a package.

**Glossary:**

* **Package** *(product-specific)*: The unit of export and import between the source sandbox and the target sandbox. A package can consist of a single object or multiple objects.
* **Create new / Use existing** *(product-specific)*: The choice offered for each object during package import: create a new object, or use an existing one in the target sandbox.
* **Journey Fragments** *(product-specific)*: Reusable sets of journey nodes.
* **Fragment statuses** *(product-specific)*: Fragments can have multiple statuses such as Live, Draft and Live with draft in progress.
* **"INSERT SECRET HERE"**: The placeholder value that replaces secret values of an exported custom action.

**Guardrails:**

* Any objects that are included in a package must be from the same sandbox.
* During import, only sandboxes within your organization are available.
* For Decisioning objects, if you directly select Finish while importing, all dependencies are created anew.
* The copy process of a journey only copies over the metadata about the journey and the objects in that journey. No profile or dataset data is copied.
* When exporting a journey, Journey Optimizer also copies most of the objects the journey depends on: audiences, custom actions, schemas, events and actions. Adobe does not guarantee that all linked elements are copied to the destination sandbox.
* The copied objects of a journey in the target sandbox are unique and there is no risk of overwriting existing elements. The journey and any messages inside the journey are brought over in draft mode.
* When exporting custom actions, URL configuration and payload parameters are copied over. For security reasons, authentication parameters are not copied over and are replaced by "INSERT SECRET HERE", and constant request header and query param values are also replaced by "INSERT SECRET HERE". This includes the special-purpose custom actions (Adobe Campaign Standard, Campaign Classic, Marketo Engage).
* When copying a journey that uses events, data sources, or field groups, the import process automatically checks whether components with the same name and type already exist in the target sandbox. For example, a unitary event is replaced by a unitary event with the same name in the target sandbox. The same applies to business events, custom data sources, and both API-based and schema-based field groups used in journeys.
* If a unitary event from the source sandbox has the same name as a business event in the destination sandbox, it is not copied nor created. This applies to all other components too.
* When you copy a journey to another sandbox, references to landing pages in the journey or email content still point to the source sandbox landing page IDs. After the migration, you must manually update all landing page references to use the landing page IDs from the target sandbox.
* Custom channel configurations and the messages that use them cannot be added to a package or copied to another sandbox. You must recreate them manually in the target sandbox.
* Action campaigns and API-triggered campaigns are copied along with all items related to the profile, audience, schema, inline messages, and dependent objects. The following items are not copied: multi-lingual variants and language settings, business rules, tags, and Data Usage Labelling and Enforcement (DULE) labels.
* For Action campaigns and API-triggered campaigns, channel configurations are copied along with campaigns, and after campaigns are copied, channel configurations must be selected manually in the target sandbox.
* An imported orchestrated campaign is always created in draft in the target sandbox, regardless of the status of the source orchestrated campaign.
* Importing a package again creates a new orchestrated campaign. It does not overwrite or update an orchestrated campaign imported earlier.
* Adding only an orchestrated campaign to a package does not include a full dependency chain. The following are not included with the orchestrated campaign export: channel configurations, relational store schemas and datasets, business rules and similar policy objects, and the profile target dimension.
* Imported datasets are not automatically enabled for Orchestrated Campaigns: you must enable them manually in the target sandbox after import.
* During the import of an orchestrated campaign package: for Campaign, always select Create new; for Adobe Experience Platform audiences, you can select Create new or Use existing; for Orchestrated campaign audiences, you must select Use existing and map to the corresponding audience in the target sandbox; for Merge policies, select Use existing and map to the appropriate merge policy, or use the default one in the target sandbox.
* For Decisioning, when copying a campaign, decision items (offer items) are not copied along automatically. Make sure you copy them individually with the "Add to Package" option.
* If a Decision Policy has a selection strategy, decision items must be added separately. If a Decision Policy has manual/fallback decision items, they are added as direct dependencies automatically.
* When exporting a content template, all nested fragments are also copied along with it.
* When exporting a fragment, its latest Draft state is copied to the target sandbox, and all nested Fragments are also copied along with it.
* When exporting a journey fragment, its latest Draft state is copied to the target sandbox.

**Prerequisites and permissions:**

* The following permissions from the Sandbox administration capability: Manage sandboxes (or View sandboxes) and Manage packages.
* Before copying Decisioning objects, the following must be present in the destination sandbox: the Profile Attributes used across Decisioning objects, the field group of custom Offer Attributes, and the schemas of Datastreams used for Context Attributes across Rules, Ranking or Capping.

**Applicability:**

* Journey Fragments: supported for Sandbox tooling.
* Decision policies and decision items in Action campaigns and API-triggered campaigns (Unified decisioning): supported for export and import.
* Landing pages: not currently supported for migration between sandboxes.
* Custom channels: not supported when copying objects between sandboxes.
* Ranking formulas with AI Models: sandbox copy is currently not supported.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Platform
* Canonical name: Adobe Campaign Standard — Acronym: ACS
* Canonical name: Data Usage Labelling and Enforcement — Acronym: DULE — variants: DULE labels
* Canonical name: Target sandbox — variants: destination sandbox
* Canonical name: Decision items — variants: offer items

**FAQ:**

* **Can a package contain objects from different sandboxes?** No. Any objects that are included in a package must be from the same sandbox.
* **Are profile or dataset data copied with a journey?** No. The copy process only copies over the metadata about the journey and the objects in that journey.
* **Can a copy overwrite existing elements in the target sandbox?** For journeys, the copied objects are unique and there is no risk of overwriting existing elements. Importing an orchestrated campaign package again creates a new orchestrated campaign and does not overwrite the one imported earlier.
* **Are custom action authentication parameters copied?** No. For security reasons, authentication parameters are not copied over and are replaced by "INSERT SECRET HERE".
* **Are channel configurations included in an orchestrated campaign export?** No. They are not exported or imported with the package.
* **What happens to landing page references when a journey is copied?** They still point to the source sandbox landing page IDs, and you must manually update them to use the landing page IDs from the target sandbox.

**Troubleshooting:**

* **The new journey copy has errors that cannot be resolved in the canvas:** Cause: "use existing" was selected for a custom action during import, and the existing custom action is not the same as the source custom action (same configuration, parameters, and so on). The existing custom action you select must be the same as the source custom action.
* **Activities inside an imported orchestrated campaign enter an error state:** Cause: the same package was published a second time after it was already exported (re-exporting the same package is not supported). Delete the affected activities and recreate them manually. This limitation will be addressed in a future release.
* **Alerts on orchestrated campaign activities after import:** Cause: the target sandbox has no channel configuration whose name matches the source exactly (case-sensitive) and that uses the same channel. Open each affected activity and select or create the correct channel configuration.
* **Empty activities in an imported orchestrated campaign:** If the profile target dimension does not exist in the target sandbox, the corresponding activities are empty until you configure it manually. A profile or targeting resource that does not exist yet in the target sandbox may leave an activity with an empty target until you fix it; use alerts in the orchestrated campaign to find remaining gaps.

**Examples:**

* For Decisioning, while importing a campaign, to reuse a datastream schema in a rule, select Create New against DECISIONING_STRATEGY, then again on DECISIONING_RULES, to reveal the Use Existing option for the datastream schema.
* For Decisioning, if you copy a collection first and there are no offers in the new sandbox, that new collection remains empty.

**Best practices:**

* If an exported object contains profile personalization, make sure that the appropriate schema exists in the target sandbox to avoid any personalization issue.
* Recommendation: for journeys, perform a thorough check, for example before publishing a journey, to identify any potential missing object.
* For Action campaigns and API-triggered campaigns, validate channel configurations, experimentation variants and settings, and unified decisioning dependencies in the target sandbox to avoid misconfigurations.
* For orchestrated campaigns that depend on a given data model, plan schema and dataset export and import order so dependencies exist when you need them. Exporting a dataset typically pulls related schema needs; exporting a schema alone does not include its dataset.
* For orchestrated campaigns that depend on business rules, confirm the business rules exist in the target sandbox or recreate them there.
* When copying Decisioning entities, make sure you copy decision items before any other object.
* When copying Decisioning entities with dependencies (for example schema, segments), select Create New against the entity to unselect it and reveal the Use Existing option for dependent artifacts. Additional dependencies may require repeating this step further down the hierarchy.
* For Decisioning entities dependent on a datastream context schema, ensure the datastream is created beforehand and select an existing schema for that datastream.
* To avoid fragment duplication when two content templates share the same fragment and are copied in separate packages, select the Use existing option during the import process.
* Recommendation: export content templates in a single package to further avoid duplication.

**Related pages:**

* For the permissions this feature requires: [Built-in Roles](/help/using/administration/ootb-permissions.md)
* For migrating Decision management objects to Decisioning: [Decisioning Migration API](/help/using/experience-decisioning/decisioning-migration-api.md)
* For landing pages to reference in the target sandbox: [Create and publish landing pages](/help/using/landing-pages/create-lp.md)
* For custom channels: [Custom channels](/help/using/custom-channel/get-started-custom-channel.md)
* For journey fragments: [Journey Fragments](/help/using/building-journeys/journey-fragments.md)

**Personas:**

* **marketer:** Can add journeys, campaigns, custom actions, content templates, or fragments to an existing package or a new package with Add to package from the More actions icon. Can publish the package from the Packages tab of the Administration > Sandboxes menu. Can import the package into the target sandbox from the Browse tab of the Sandboxes menu, choosing to create a new object or use an existing one. The page states that the journey and any messages inside the journey are brought over in draft mode. Where: "Intents".
* **developer:** Can find the URL configuration and payload parameters of exported custom actions copied over to the target sandbox. Can find "INSERT SECRET HERE" in place of the authentication parameters of exported custom actions. Can find "INSERT SECRET HERE" in place of constant request header and query param values of exported custom actions. The page states that no profile or dataset data is copied as part of the copy process of a journey. Where: "Guardrails".

**Onboarding:**

* **Level:** Experienced
* **First minimal step:** Navigate to the inventory where the first object you want to copy is stored, such as the journeys list, and select Add to package from the More actions icon.
* **Success check:** The import job shows the copy result, with View imported objects to display each individual object copied and View import details to check the import results for each object.

+++

<!-- ai-section-version: 1 | source-hash: 31ced83a -->
