---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** Journey Fragments let you save reusable sets of journey nodes, manage them in the Fragment Inventory, and insert them into any journey of your sandbox with the Journey fragments activity.

**Intents:**

* Browse the journey fragments of a sandbox from the Journeys section, in the Fragments tab (the page also calls it the Journey fragments tab), and filter the list by fragment name, status, creation date, creator, last modified date, or tag.
* Create a journey fragment from the journey canvas, by selecting one or more connected nodes and the Save as Fragment icon in the toolbar.
* Create a journey fragment from the Fragment Inventory with Create journey fragment, then add and configure journey activities in the fragment authoring canvas.
* Edit a fragment: add, remove, or modify activities, and set or update its name, tags, and labels.
* Manage a journey fragment from the fragment inventory: Open, Duplicate, Archive, Unarchive, Delete, or Edit tags (all actions except Open are available from the More actions (...) icon), and activate a draft fragment with the Activate icon.
* Insert a journey fragment into a journey by dragging the Journey fragments activity from the left rail and selecting a fragment in the fragment picker.

**Glossary:**

* **Journey Fragments** *(product-specific)*: reusable sets of journey nodes that you can build once and drop into any journey across your sandbox.
* **Fragment Inventory** *(product-specific)*: the dedicated place where journey fragments are stored once created.
* **Journey fragments activity** *(product-specific)*: the activity used to insert a journey fragment into a journey.
* **Copy behavior** *(product-specific)*: inserting a journey fragment into a journey creates a static copy of the original nodes; updates made to the original fragment are not reflected in journeys that have already used it.
* **Fragment picker** *(product-specific)*: appears when the Journey fragments activity is dropped into a journey; you browse or search for the fragment to use there, and you can preview a fragment or open it in another tab before inserting it.
* **Draft** (status): the journey fragment is being authored and is not yet available for use in journeys. A fragment saved with Save is saved as a draft.
* **Active** (status): the journey fragment is ready to be used in journeys.
* **Archived** (status): the journey fragment has been archived and is no longer available for use in journeys.

**Guardrails:**

* Fragment names must be unique per sandbox.
* A journey fragment can only have one entry path. Selections with more than one entry point cannot be saved as a fragment.
* Only connected nodes can be saved together as a journey fragment.
* A journey fragment cannot contain a Jump activity.
* A journey fragment can contain a maximum of 20 nodes (hard limit).
* In a journey fragment, a Wait activity cannot immediately follow a Business event activity. Insert another activity between them.
* A sandbox can have a maximum of 200 active fragments (hard limit).
* Only Draft journey fragments can be edited. To modify an Active fragment, deactivate it first.
* Only Draft journey fragments can be activated.
* Only Active journey fragments can be deactivated or archived.
* Only Archived journey fragments can be unarchived. Unarchiving a fragment returns it to Draft state.
* Only Draft journey fragments can be deleted. Delete permanently deletes a fragment.
* When activating a journey fragment, most of the same validation checks that run during journey publication are applied. However, contextual attributes are not validated and governance policies are not enforced at activation time; both are evaluated when the fragment is inserted and used in a journey.
* Test mode and simulation are not available in the fragment editor, so you cannot validate the behavior of the configured activities before the fragment is activated and inserted into a journey.
* Only Active journey fragments are available in the fragment picker and can be inserted into a journey. Archived fragments are no longer available in the fragment picker.
* A journey fragment can be dropped into an existing branch or onto an empty canvas. When dropped onto an empty canvas, the fragment must start with a Read Audience, Audience Qualification, or Event node (same rule as when starting any journey).

**Prerequisites and permissions:**

* **Manage Journeys** permission: required to create, edit, and delete journey fragments.
* **Publish Journeys** permission: required to activate a journey fragment.

**Applicability:**

* Does not apply: journeys running on the old stack (using Inline Campaigns) do not support journey fragments. Duplicate such a journey to move to the new stack before using journey fragments.

**Terminology:**

* Canonical name: Journey Fragments — variants: journey fragments, journey fragment.
* Canonical name: Adobe Experience Manager — Acronym: AEM.
* Do not confuse: "Journey Fragments" ≠ "Fragments" (content Fragments). Journey Fragments are reusable logic; content Fragments are reusable content components (for example, a header or footer) used inside emails across campaigns and journeys.
* Do not confuse: "Journey Fragments" ≠ "AEM Content Fragments". AEM Content Fragments are content authored in Adobe Experience Manager and reused in Journey Optimizer messages; they are not journey logic. Journey Fragments are built and stored within Journey Optimizer and represent sets of connected journey nodes.
* Do not confuse: the "Journey fragments" activity (used in a journey to insert a fragment) ≠ the Fragments tab (the page also calls it the Journey fragments tab) of the Journeys section, where journey fragments are browsed.

**FAQ:**

* **If I update a Journey Fragment, do existing journeys update too?** No. Inserting a fragment creates a static copy of its nodes, and updates made to the original fragment are not reflected in journeys that have already used it.
* **Can I edit an Active fragment?** Only Draft fragments can be edited. To modify an Active fragment, deactivate it first.
* **Which fragments can I insert into a journey?** Only Active fragments are available in the fragment picker. Archived fragments are no longer available in the fragment picker.
* **Can I test or simulate a fragment in the fragment editor?** No. Test mode and simulation are not available in the fragment editor.
* **Where do I find my journey fragments?** In the Journeys section, open the Fragments tab (the page also calls it the Journey fragments tab) to browse all available fragments in your sandbox. Fragments can also be found with the Unified Search bar, under the Journey Fragments category.
* **Can I use journey fragments in a journey that uses Inline Campaigns?** Journeys running on the old stack (using Inline Campaigns) do not support journey fragments. Duplicate such a journey to move to the new stack before using journey fragments.

**Examples:**

* **Eligibility checks:** a standard entry pattern, such as a Read Audience node followed by eligibility filters, encapsulated into a journey fragment to keep how profiles enter journeys consistent and reduce setup time. The fragment can be the Optimize activity only, or the Read Audience and Optimize activity together.
* **Preferred channel:** a journey fragment that evaluates a profile's preferred communication channel (email, push, or Mobile message) and routes the profile accordingly, reusable across any journey involving outbound messaging. The fragment can include the Optimize activity and all three channel branches.
* **Onboarding welcome sequence:** a timed welcome sequence, such as a series of three messages introducing a product or service, saved as a journey fragment for onboarding new users across different audience segments or product lines. The fragment can include the Wait activities and the message nodes.
* **Reaction-based wait and reminder:** a journey fragment with an Action activity with the Email channel selected, followed by a Reaction, waiting for the profile to open the email within a set number of days and sending a reminder if they did not. The fragment can include the Action and Reaction activities.

**Best practices:**

* Recommendation: create a journey fragment directly from the journey canvas (the page marks this way as recommended).
* If you create a journey fragment from a journey, test or simulate your journey before saving the fragment, to ensure the selected nodes behave as expected.
* For journey fragments where logic accuracy is critical, consider building and testing or simulating the nodes in a full journey first, then saving them as a fragment from the journey canvas.

**Related pages:**

* For the permissions needed to work with journey fragments: [permissions](/help/using/administration/permissions.md)
* To test or simulate a journey before saving its nodes as a fragment: [test or simulate your journey](/help/using/building-journeys/testing-the-journey.md)
* For the Jump activity, which is not allowed inside a fragment: [Jump](/help/using/building-journeys/jump.md)
* To find fragments with the search bar: [Unified Search](/help/using/start/search-filter-categorize.md)
* For tags, which are supported on fragments: [Tags](/help/using/building-journeys/tags.md)
* For audit logs, which are supported for journey fragments: [Audit Logs](/help/using/privacy/audit-logs.md)
* To package and export fragments to another sandbox: [Sandbox tooling](/help/using/configuration/copy-objects-to-sandbox.md)
* For the Read Audience node used in the eligibility check example: [Read Audience](/help/using/building-journeys/read-audience.md)
* For the Optimize activity used in the use case examples: [Optimize](/help/using/building-journeys/optimize.md)
* For the Wait activities used in the welcome sequence example: [Wait](/help/using/building-journeys/wait-activity.md)
* For the Reaction used in the reminder example: [Reaction](/help/using/building-journeys/reaction-events.md)
* For reusable content components used inside emails: [Fragments](/help/using/content-management/fragments.md)
* For content authored in Adobe Experience Manager and reused in messages: [AEM Content Fragments](/help/using/integrations/aem-fragments.md)

**Personas:**

* **marketer:** Can create a journey fragment from the journey canvas with the Save as Fragment icon, or from the Fragment Inventory with Create journey fragment. Can activate a Draft fragment with the Activate icon and insert an Active fragment into a journey with the Journey fragments activity. The page states that a fragment can contain a maximum of 20 nodes and cannot contain a Jump activity. Where: "Create a journey fragment".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Open a journey, select one or more connected nodes on the canvas, and select the Save as Fragment icon in the toolbar.
* **Success check:** The fragment is saved as a draft.
* **Previous:** To check the permissions needed to work with journey fragments: [permissions](/help/using/administration/permissions.md); To test or simulate your journey before saving the fragment, to ensure the selected nodes behave as expected: [test or simulate your journey](/help/using/building-journeys/testing-the-journey.md)

+++

<!-- ai-section-version: 1 | source-hash: 713382e8 -->
