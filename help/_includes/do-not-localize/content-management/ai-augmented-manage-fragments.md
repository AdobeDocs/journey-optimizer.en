---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to access, organize in folders, edit, archive and export content fragments, track their statuses and explore where each fragment is referenced.

**Intents:**

* Find a fragment in the fragment list opened from the Content Management > Fragments left menu, by typing a name in the search field or by filtering fragments on their status, type, creation or modification date, state or tags.
* Organize fragments into folders: create a folder with the Create folder button, rename or delete a folder from the More actions button, and move a fragment to a folder.
* Edit a fragment: for a fragment with the Live status, select the Modify button to create a draft version, update the content with the Edit button, then select the Publish button to make the modifications live.
* Incorporate additional attributes for a live fragment by duplicating the fragment, adding the new attributes to the duplicated fragment, publishing the new fragment and updating the campaigns or journeys to reference it.
* Display the journeys, campaigns and content templates that are currently using a fragment with the Explore references option.
* Archive a fragment from the More actions button, and unarchive it by filtering on the Archived items.

**Glossary:**

* Draft (status): The fragment is being edited and has not been approved.
* Live (status): The fragment has been approved and is live. When a live fragment is being edited, a specific icon displays next to its status; selecting this icon opens the draft version of the fragment.
* Publishing (status): The fragment has been approved and is being published.
* Archived (status): The fragment has been archived.
* Folders: Folders organize fragments into a structured hierarchy, from the pane on the left of the fragment list. When a folder is selected, only the fragments and folders included in the selected folder are displayed. The All Fragments button displays all the items without the folder grouping, and the Root folder displays all the folders created. Each new fragment created from a folder is saved into the current folder.
* Explore references *(product-specific)*: Displays the list of the journeys, campaigns and content templates that are currently using a fragment. It is available from the More actions menu, either in the fragment list or in the fragment properties screen. Its tabs toggle between journeys, campaigns, templates and fragments, show their status, and a name can be selected to be redirected to the item where the fragment is referenced.
* Quick launch shortcuts *(product-specific)*: Shortcuts available from the More actions button next to each fragment: Edit opens the fragment editor directly, Open opens the fragment details and preview screen, and Discard draft discards the current draft version and reverts to the last published version.
* Bulk actions: Operations applied to multiple selected fragments at once. Available operations include adding items to a package, moving them to a folder, editing tags, managing access, and archiving.

**Guardrails:**

* When a folder is selected, the search applies to all fragments or folders in the first level of hierarchy of that folder.
* You can discard changes only on a fragment that is in Draft status and has a previous version.
* When a Live fragment is modified, the current version of the fragment continues to be live until you publish the new updated version.
* When editing a published fragment, you can remove any personalization field, but you cannot add new ones. Adding new personalized attributes to a live fragment is not supported: once a fragment is published, the set of personalized or contextual attributes is locked for all campaigns and journeys that reference it.
* When you edit a fragment, the changes are automatically propagated to all contents using that fragment, including live journeys and campaigns, except for contents where you have broken inheritance from the original fragment.
* Fragment updates made after a Read Audience journey has started do not affect the current run. For a recurring Read Audience journey, the updates apply from the next scheduled batch run. For a one-time Read Audience journey, republish the journey to apply the updates.
* Fragments created before the Journey Optimizer June 2024 release have the Draft status, even if they are used in a journey or campaign. If you make any change to a fragment created before that release, you need to publish it to make it Live and propagate the changes to the associated campaigns and journeys, and you also need to create a new journey or campaign version and publish it.
* An archived fragment disappears from the fragment list, which prevents users from using it in future emails or templates. If you archive a fragment that is used in a content, that content will not be affected.
* If the fragment is used in a journey, campaign or template that has a label preventing you from accessing it, an alert message displays on top of the selected tab of the Explore references screen.

**Prerequisites and permissions:**

* Publishing a fragment requires the Publish Fragment user permission.

**Terminology:**

* Canonical name: Object level access control — Acronym: OLAC — variants: Object Level Access Control
* Canonical name: More actions — variants: More actions button, More actions menu
* Canonical name: content templates — variants: templates

**FAQ:**

* **How do I incorporate additional attributes to a live fragment?** Adding new personalized attributes to a live fragment is not supported. Duplicate the existing fragment using the More actions button, add the new attributes to the duplicated fragment, save your changes and publish the new fragment, and update any campaigns or journeys to reference the updated fragment.
* **Are fragment changes propagated to live journeys and campaigns?** Yes. When you edit a fragment, the changes are automatically propagated to all contents using that fragment, including live journeys and campaigns, except for contents where you have broken inheritance from the original fragment.
* **Does the current version of a Live fragment stay live while I modify it?** Yes. The current version of the fragment continues to be live until you publish the new updated version.
* **What happens to a content that uses a fragment I archive?** That content will not be affected.
* **How do I unarchive a fragment?** Filter on the Archived items and select Unarchive from the More actions menu. The fragment is then again accessible from the fragment list and can be used in any email or template.
* **How do I copy a fragment to another sandbox?** The copy process is carried out via a package export and import between the source and target sandboxes, for example from a Stage sandbox to a Production sandbox. You can add a fragment to a package for export from the More actions button next to the fragment.

**Related pages:**

* To create a fragment or update its content as when creating it from scratch: [Learn how to create a fragment](/help/using/content-management/create-fragments.md)
* For fragments created using the Save as fragment option: [Save as fragment](/help/using/content-management/save-fragments.md)
* To work with the tags of a fragment: [Learn how to work with Unified tags](/help/using/start/search-filter-categorize.md)
* For the permission required to publish fragments: [Publish Fragment](/help/using/administration/ootb-product-profiles.md)
* To break inheritance for visual fragments: [Add visual fragments to your emails](/help/using/email/use-visual-fragments.md)
* To break inheritance for expression fragments: [Leverage expression fragments](/help/using/personalization/use-expression-fragments.md)
* For Read Audience journeys: [Read Audience journey](/help/using/building-journeys/read-audience.md)
* To add the new desired attributes to a duplicated fragment: [Add the new desired attributes](/help/using/personalization/personalization-build-expressions.md)
* For labels that prevent access to a journey, campaign or template: [Learn more about Object Level Access Control (OLAC)](/help/using/administration/object-based-access.md)
* To export a fragment and import it into a target sandbox: [Copy objects to another sandbox](/help/using/configuration/copy-objects-to-sandbox.md)
* If a fragment returns an error code: [Fragments and AEM content errors](/help/using/content-management/fragments-errors.md)
* To list, update, and clone fragments with the Content Management skill: [Coworker for content management](/help/using/content-management/content-management-coworker-skills.md)

**Personas:**

* **marketer:** Can find a fragment in the fragment list from the Content Management > Fragments left menu by typing a name in the search field. Can filter fragments on their status, type, creation or modification date, state or tags. Can organize fragments into folders and move a fragment to a folder from the More actions button. Can select the Modify button on a Live fragment to create a draft version, then select the Publish button to make the modifications live. Can duplicate or archive a fragment from the More actions button, and unarchive it by filtering on the Archived items. Can use the Explore references option to see the journeys, campaigns or templates where a fragment is used. The page states that adding new personalized attributes to a live fragment is not supported. Where: "Intents".

**Onboarding:**

* **Level:** Beginner, Intermediate
* **First minimal step:** Access the fragment list from the Content Management > Fragments left menu.
* **Success check:** All the fragments that were created on the current sandbox, either from the Fragments menu or using the Save as fragment option, are displayed.

+++

<!-- ai-section-version: 1 | source-hash: 4e76f030 -->
