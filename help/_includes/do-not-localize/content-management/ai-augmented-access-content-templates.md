---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** The page explains how to access, search, organize into folders, edit, delete, and export content templates across sandboxes in Adobe Journey Optimizer.

**Intents:**

* Access the content template list by selecting Content Management > Content Templates from the left menu.
* Find a content template by typing a name in the search field, sort content templates by type, channel, creation or modification date, or tags, and display only the items created or modified by you.
* Organize content templates into folders: create a folder with the Create folder button, rename or delete a folder, and move a content template to another existing folder from the More actions button.
* Use the More actions button next to a template to edit its details, simulate its content, or delete it, with additional shortcuts depending on the channel.
* Select multiple templates at once and apply bulk operations such as adding items to a package, moving them to a folder, editing tags, managing access, and archiving.
* Copy a content template from one sandbox to another through a package export and import between the source and target sandboxes.

**Glossary:**

* All content templates: the button that displays all the items previously created without the folder grouping.
* Root folder: the folder that, when selected, displays all the folders created. If you have not created folders yet, all the content templates are displayed.
* Edit details: the action from the More actions button that edits the template name, description, and tags.
* Simulate content *(product-specific)*: the action from the More actions button that previews and tests the template content.
* View proof *(product-specific)*: for email templates, the shortcut that views a proof of the email template.
* Send proof *(product-specific)*: for email templates, the shortcut that sends a proof of the template to designated recipients.
* Spam report *(product-specific)*: for email templates, the shortcut that analyzes the template against spam filters.
* Render email *(product-specific)*: for email templates, the shortcut that previews how the email renders across different email clients.
* Check character count/segments *(product-specific)*: for Mobile templates, the shortcut that checks the character count and number of segments used by the message.
* Grid view *(product-specific)*: the mode that displays each template as a thumbnail.

**Guardrails:**

* Content templates are sandbox-specific: templates created in one sandbox are not available in another.
* Starting March 2025, HTML-type content templates are deprecated. Existing HTML templates remain accessible, but new ones cannot be created.
* When a folder is selected, the search applies to all content templates or folders in the first level of hierarchy of that folder.
* The capability to display templates as thumbnails in Grid view is released in Limited Availability (LA) for a small set of customers.
* Proper thumbnails can only be generated for HTML-type email content templates.
* When you update content, wait a few seconds for the changes to reflect in the thumbnail.

**Prerequisites and permissions:**

* Your role must include the Manage content templates permission, under the Content Management resource.
* Ensure you are in the correct sandbox before searching for a template.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Limited Availability — Acronym: LA

**FAQ:**

* **Why is the Content Templates menu not visible in the left navigation?** Without the Manage content templates permission (under the Content Management resource) in your role, the Content Templates menu is not visible in the left navigation.
* **Are campaigns or journeys impacted when a template is edited or deleted?** No. When a template is edited or deleted, campaigns or journeys including content created using this template are not impacted.
* **Can I still create HTML-type content templates?** No. Starting March 2025, HTML-type content templates are deprecated: existing HTML templates remain accessible, but new ones cannot be created.
* **Where is a new content template saved when I create it from a folder?** Each new content template you create from a folder you navigated to is saved into the current folder.
* **Can I use a content template in another sandbox?** Content templates are sandbox-specific, but Journey Optimizer allows you to copy a content template from one sandbox to another through a package export and import between the source and target sandboxes.

**Troubleshooting:**

* I cannot see the Content Templates menu in the left navigation: your role is missing the Manage content templates permission. Ask your administrator to add the Content Management resource with the Manage content templates permission to your role.
* A template I created is not showing in the list: check that you are in the correct sandbox, as templates are sandbox-specific. Also verify whether a folder is selected in the left pane: when a folder is selected, only templates within that folder are displayed. Select All content templates to display all templates regardless of folder.
* I edited a template but my campaign or journey content did not update: editing or deleting a template does not retroactively update campaigns or journeys that were built using it, because content is copied at the time of use. To update existing content, edit the campaign or journey directly.

**Examples:**

* Copying a content template from a Stage sandbox environment to a Production sandbox.

**Related pages:**

* To manage the permissions of a role: [Learn how to manage permissions](/help/using/administration/permissions.md)
* For more about tags: [Learn more about tags](/help/using/start/search-filter-categorize.md)
* To create a content template that is saved into the current folder: [Create content templates](/help/using/content-management/create-content-templates.md)
* For details on how to export objects and import them into a target sandbox: [Copy objects to another sandbox](/help/using/configuration/copy-objects-to-sandbox.md)
* To list, inspect, and update content templates with the Content Management skill: [Coworker for content management](/help/using/content-management/content-management-coworker-skills.md)

**Personas:**

* **marketer:** Can access the content template list by selecting Content Management > Content Templates from the left menu. Can search content templates by name and sort them by type, channel, creation or modification date, or tags. Can display only the items created or modified by them. Can create a folder with Create folder, rename or delete it, and move a content template to another existing folder from the More actions button. Can use the More actions button next to a template to edit its details, simulate its content, or delete it. Can select multiple templates and apply bulk operations such as adding items to a package, moving them to a folder, editing tags, managing access, and archiving. Can copy a content template from one sandbox to another through a package export and import. Where: "Access content templates".

**Onboarding:**

* **Level:** Beginner
* **First minimal step:** Select Content Management > Content Templates from the left menu to access the content template list.
* **Success check:** All the templates created on the current sandbox are displayed in the content template list.
* **Previous:** To access and manage content templates, your role must include the Manage content templates permission under the Content Management resource: [Learn how to manage permissions](/help/using/administration/permissions.md)

+++

<!-- ai-section-version: 1 | source-hash: 5e80d039 -->
