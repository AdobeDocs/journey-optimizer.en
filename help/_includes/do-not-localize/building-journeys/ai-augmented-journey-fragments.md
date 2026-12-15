---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** Journey fragments are reusable sets of journey nodes that you build once, store in the Fragment Inventory, and insert into any journey of your sandbox with the Journey fragments activity.

**Intents:**

* Create a journey fragment from the journey canvas or from the Fragment Inventory.
* Edit the activities and properties (name, tags, and labels) of a Draft fragment.
* Activate, deactivate, archive, unarchive, duplicate, or delete a fragment.
* Insert an Active fragment into an existing branch of a journey or onto an empty canvas.
* Check the guardrails that apply when you create and use fragments.

**Glossary:**

* **Journey fragment** *(product-specific)*: a reusable set of journey nodes that you build once and drop into any journey across your sandbox.
* **Fragment Inventory** *(product-specific)*: the dedicated place where fragments are stored. You browse it from the Journey fragments tab of the Journeys section.
* **Journey fragments activity** *(product-specific)*: the activity that you drag from the left rail of a journey to insert a fragment.
* **Fragment picker** *(product-specific)*: the picker that appears when you drop the Journey fragments activity. You can browse or search for a fragment, and preview it or open it in another tab before you insert it.
* **Fragment authoring canvas** *(product-specific)*: the canvas where you add and configure the journey activities of a fragment.
* **Copy behavior** *(product-specific)*: inserting a fragment into a journey creates a static copy of the original nodes. Updates made to the original fragment are not reflected in journeys that have already used it.
* **Draft** *(status)*: the fragment is being authored and is not yet available for use in journeys.
* **Active** *(status)*: the fragment is ready to be used in journeys.
* **Archived** *(status)*: the fragment has been archived and is no longer available for use in journeys.

**Guardrails:**

* Fragment names must be unique per sandbox.
* A fragment can only have one entry path. Selections with more than one entry point cannot be saved as a fragment.
* Only connected nodes can be saved together as a fragment.
* A fragment cannot contain a Jump activity.
* A fragment can contain a maximum of 20 nodes (hard limit).
* In a fragment, a Wait activity cannot immediately follow a Business event activity. Insert another activity between them.
* A sandbox can have a maximum of 200 active fragments (hard limit).
* Only Active fragments can be inserted into a journey, and only Active fragments are available in the picker.
* When dropped onto an empty canvas, the fragment must start with a Read Audience, Audience Qualification, or Event node (same rule as when starting any journey).
* Test mode and simulation are not available in the fragment editor.
* Only Draft fragments can be edited. To modify an Active fragment, deactivate it first.
* Only Draft fragments can be activated, and only Draft fragments can be deleted.
* Only Active fragments can be deactivated or archived.
* Only Archived fragments can be unarchived. Unarchiving a fragment returns it to Draft state.
* At activation, most of the validation checks of journey publication run. Contextual attributes are not validated and governance policies are not enforced: both are evaluated when the fragment is inserted and used in a journey.

**Prerequisites and permissions:**

* Manage Journeys: required to create, edit, and delete fragments.
* Publish Journeys: required to activate a fragment.

**Applicability:**

* Applies: journey fragments support Tags and Labels, Audit Logs, the Unified Search bar (under the Journey Fragments category), and Sandbox tooling. Fragments can be packaged and exported to another sandbox.
* Does not apply: journeys running on the old stack (using Inline Campaigns) do not support journey fragments. Duplicate such a journey to move to the new stack before using this feature.

**Terminology:**

* Canonical name: Journey Fragments. Variants: journey fragment, fragment.
* Synonyms: "Fragment editor" = "fragment authoring canvas" = "fragment authoring UI".
* Do not confuse: "Journey Fragments" ≠ "Fragments" (content fragments). Journey Fragments are reusable logic (sets of journey nodes); content Fragments are reusable content components, for example a header or footer, used inside emails.
* Do not confuse: "Journey Fragments" ≠ "AEM Content Fragments". AEM Content Fragments are content authored in Adobe Experience Manager and reused in Journey Optimizer messages; they are not journey logic. Acronym: AEM (Adobe Experience Manager).
* Do not confuse: "Journey fragments activity" (used in a journey to insert a fragment) ≠ "Journey fragments tab" (used in the Journeys section to browse fragments).

**FAQ:**

* **If I update a journey fragment, do existing journeys update too?** No. Inserting a fragment creates a static copy of its nodes, so updates are not reflected in journeys that have already used it.
* **How do I modify an Active fragment?** Deactivate it first. Only Draft fragments can be edited.
* **Can I test or simulate a fragment?** Test mode and simulation are not available in the fragment editor. Test or simulate the logic in the full journey before saving nodes as a fragment.
* **Which fragments can I insert into a journey?** Only Active fragments. Archived fragments are no longer available in the fragment picker.
* **What happens when I unarchive a fragment?** The fragment returns to Draft state.
* **How is a journey fragment different from a content Fragment?** Journey Fragments are reusable logic, while content Fragments are reusable content.

**Examples:**

* Eligibility checks: a standard entry pattern, such as a Read Audience node followed by eligibility filters, saved as a fragment. The fragment can be the Optimize activity only, or the Read Audience and Optimize activity together.
* Preferred channel: a fragment evaluates a profile's preferred communication channel (email, push, or Mobile message) and routes the profile accordingly. It can include the Optimize activity and all three channel branches.
* Onboarding welcome sequence: a timed welcome sequence, such as a series of three messages introducing a product or service, saved as a fragment. It can include the Wait activities and the message nodes.
* Reaction-based wait and reminder: an Action activity with the Email channel selected, followed by a Reaction, waits for the profile to open the email within a set number of days and sends a reminder if they did not. It can include the Action and Reaction activities.

**Best practices:**

* Create a fragment directly from the journey canvas (recommended).
* If you create a fragment from a journey, test or simulate your journey before saving the fragment to ensure the selected nodes behave as expected.
* For fragments where logic accuracy is critical, consider building and testing or simulating the nodes in a full journey first, then saving them as a fragment from the canvas.

**Related pages:**

* For the permissions needed to work with journey fragments: [permissions](/help/using/administration/permissions.md)
* To test or simulate a journey before saving nodes as a fragment: [test or simulate your journey](/help/using/building-journeys/testing-the-journey.md)
* For the activity that is not allowed inside a fragment: [Jump](/help/using/building-journeys/jump.md)
* To find fragments with search: [Unified Search](/help/using/start/search-filter-categorize.md)
* For tags on fragments: [Tags](/help/using/building-journeys/tags.md)
* For audit logs of fragments: [Audit Logs](/help/using/privacy/audit-logs.md)
* To package and export fragments to another sandbox: [Sandbox tooling](/help/using/configuration/copy-objects-to-sandbox.md)
* For the Read Audience activity used in the use case examples: [Read Audience](/help/using/building-journeys/read-audience.md)
* For the Optimize activity used in the use case examples: [Optimize](/help/using/building-journeys/optimize.md)
* For the Wait activity used in the use case examples: [Wait](/help/using/building-journeys/wait-activity.md)
* For the Reaction activity used in the use case examples: [Reaction](/help/using/building-journeys/reaction-events.md)
* For reusable content components used inside emails: [Fragments](/help/using/content-management/fragments.md)
* For content authored in Adobe Experience Manager: [AEM Content Fragments](/help/using/integrations/aem-fragments.md)

**Personas:**

* **marketer:** Can create a journey fragment from the journey canvas with the Save as Fragment icon, or from the Fragment Inventory with Create journey fragment. Can activate a Draft fragment, then insert it into a journey with the Journey fragments activity. The page states that a fragment can contain a maximum of 20 nodes. Where: "Intents".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Open a journey and select one or more connected nodes on the canvas.
* **Success check:** After you select Save, the fragment is saved as a draft.
* **Previous:** To work with journey fragments, you need the Manage Journeys and Publish Journeys permissions: [permissions](/help/using/administration/permissions.md); If you create a fragment from a journey, test or simulate your journey before saving the fragment: [test or simulate your journey](/help/using/building-journeys/testing-the-journey.md)

+++

<!-- ai-section-version: 1 | source-hash: 0f587eae -->
