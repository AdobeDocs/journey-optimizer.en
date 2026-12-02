---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** Manage Adobe Experience Manager Content Fragments from the AEM Fragments tab of the Content Management Fragments list in Journey Optimizer: review status and metadata, see where a Fragment is used, open it in Adobe Experience Manager, and manually sync its latest published version.

**Intents:**

* Open the AEM Fragments tab from Content Management > Fragments to view the Content Fragments available from Adobe Experience Manager.
* See the journeys, campaigns, orchestrated campaigns, and templates that reference a Fragment with Explore references.
* Review the metadata of a Fragment and preview its synced payload in the Details menu.
* Open a Fragment in Adobe Experience Manager to edit or republish it with Open in AEM.
* Pull the latest published version of a Fragment from Adobe Experience Manager into Journey Optimizer with Sync.

**Glossary:**

* **Explore references:** Shows the Journeys, Campaigns, Orchestrated campaigns, and Templates that use the Fragment. *(product-specific)*
* **Open in AEM:** Opens the Fragment in Adobe Experience Manager to edit or republish it. *(product-specific)*
* **Sync:** Pulls the latest published version of the Fragment from Adobe Experience Manager into Journey Optimizer. *(product-specific)*
* **Details:** Menu that allows you to review the metadata of a Fragment and preview the synced payload. *(product-specific)*
* **Variation:** Published variation currently represented for the Fragment.
* **Repo Id:** Repository identifier for the Fragment in Adobe Experience Manager.
* **AEM Fragment Id:** Unique Content Fragment identifier in Adobe Experience Manager.
* **Tags:** Tags assigned to the Fragment in Adobe Experience Manager.
* **JSON preview:** Read-only JSON structure of the Fragment content that Journey Optimizer uses. *(product-specific)*

**Terminology:**

* Canonical name: Adobe Experience Manager — Acronym: AEM — variants: Experience Manager
* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: AEM Content Fragment — variants: Content Fragment, Fragment

**FAQ:**

* **When is the content of a republished Fragment already used in a journey or campaign available in Journey Optimizer?** The sync timer starts after the Fragment is published in Adobe Experience Manager. Updated content is typically available within about 5 minutes for unitary journeys and campaigns; for batch deliveries, the change appears in the next processing batch.
* **What can I do if republished content has not appeared in Journey Optimizer?** If delays occur, you can manually sync that Fragment from Journey Optimizer with Sync to pull the latest published version.
* **Why is the Sync control disabled?** The Fragment already matches the published version in Experience Manager.
* **How do I see where a Fragment is used?** Use Explore references and its tabs to see the journeys, campaigns, orchestrated campaigns, and templates that reference the Fragment.
* **What determines whether a Fragment appears in selectors?** The Journey Optimizer enablement tags assigned in Adobe Experience Manager, for your organization and sandbox.

**Related pages:**

* For working with Content Fragments in Journey Optimizer: [Work with Adobe Experience Manager Content Fragments](/help/using/integrations/aem-fragments.md)

**Personas:**

* **marketer:** Can select Fragments from the Content Management menu and open the AEM Fragments tab to view Content Fragments available from Adobe Experience Manager. Can use Explore references to see the Journeys, Campaigns, Orchestrated campaigns, and Templates that use the Fragment. Can use Open in AEM to open the Fragment in Adobe Experience Manager to edit or republish it. Can use Sync to pull the latest published version from Adobe Experience Manager into Journey Optimizer. Can review metadata and preview the synced payload in the Details menu. The page states that if the Sync control is disabled, the Fragment already matches the published version in Experience Manager. Where: "Access AEM Content Fragments".

**Onboarding:**

* **Level:** Beginner
* **First minimal step:** From the Content Management menu, select Fragments.
* **Success check:** If the Sync control is disabled, the Fragment already matches the published version in Experience Manager.

+++

<!-- ai-section-version: 1 | source-hash: 1b34ad96 -->
