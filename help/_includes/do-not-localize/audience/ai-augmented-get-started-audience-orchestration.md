---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** Audience composition lets you create composition workflows that combine existing Adobe Experience Platform audiences in a visual canvas and apply activities such as split, exclude, enrich, and rank to create new audiences, which are saved back into Adobe Experience Platform and can be leveraged in Journey Optimizer campaigns and journeys.

**Intents:**

* Create a composition workflow from the Audiences menu by selecting Create Audience and Compose Audience.
* Specify a title and a description for a composition in the composition properties.
* Configure a composition by adding as many activities as needed between the Audience and Save activities.
* Publish a composition to save the resulting audiences into Adobe Experience Platform.
* Access existing compositions from the Compositions tab, and duplicate or delete them using the ellipsis button in the list.
* Target the resulting audiences in Journey Optimizer campaigns and journeys.

**Glossary:**

* **Composition workflow** *(product-specific)*: a workflow created with audience composition, where you combine existing Adobe Experience Platform audiences into a visual canvas and leverage various activities (split, exclude...) to create new audiences.
* **Resulting audiences** *(product-specific)*: the audiences produced by a composition, saved back into Adobe Experience Platform along with existing audiences, and usable in Journey Optimizer campaigns and journeys to target customers.
* **Audience activity** *(product-specific)*: one of the two default activities of the composition canvas; the starting point of a composition, which allows you to select one or multiple audiences as a basis for your workflow.
* **Save activity** *(product-specific)*: one of the two default activities of the composition canvas; the last step of a composition, which allows you to save the result of your workflow into a new audience.
* **Overview tab** (Audiences menu): provides a dedicated dashboard with key metrics related to your organization's audience data.
* **Browse tab** (Audiences menu): lists all existing audiences stored into Adobe Experience Platform.
* **Compositions tab** (Audiences menu): allows you to create composition workflows, and gives access to all created compositions.
* **Draft** (composition status): the composition is in progress and has not been published.
* **Published** (composition status): the composition has been published, resulting audiences have been saved and are available for use.

**Guardrails:**

* You can publish up to 50 compositions in a given sandbox. Compositions created with Federated audience composition are not counted. If you have reached this threshold, you need to delete a composition to free up space and publish a new one.
* With the Enrich activity, the enrichment dataset must be 1 GB or smaller, and its schema must define a primary identity.
* The use of audiences and attributes from audience composition is currently unavailable for use with Healthcare Shield or Privacy and Security Shield.
* Enrichment attributes are not yet integrated with the policy enforcement service. Any data usage labels you apply to your enrichment attributes will not be enforced in Journey Optimizer campaigns or journeys.
* Audiences from audience composition are executed daily, so you may need to wait up to 24 hours to use them in Journey Optimizer. Enriched attributes in audience composition audiences are as fresh as the last composition run, which can be up to 24 hours in the past.
* Audience composition is currently not integrated with the sandbox reset capability. Before initiating a sandbox reset, you need to delete your compositions manually to ensure that the associated audience data is cleaned up properly.

**Terminology:**

* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Platform
* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Federated Audience Composition — Acronym: FAC — variants: Federated audience composition
* Canonical name: Composition workflow — variants: composition

**FAQ:**

* **How long do I need to wait before using an audience from audience composition in Journey Optimizer?** Audiences from audience composition are executed daily, so you may need to wait up to 24 hours to use them in Journey Optimizer.
* **How many compositions can I publish in a sandbox?** You can publish up to 50 compositions in a given sandbox; compositions created with Federated audience composition are not counted. If you have reached this threshold, you need to delete a composition to free up space and publish a new one.
* **What label does a composition get if no title is defined in its properties?** The composition's label is set to "Composition" followed by its creation date and time.
* **What happens if an error occurs during publishing?** Alerts display with information on how to resolve the issue.
* **What should I do with my compositions before a sandbox reset?** Delete your compositions manually before initiating a sandbox reset, to ensure that the associated audience data is cleaned up properly.

**Related pages:**

* To learn how to target the resulting audiences in Journey Optimizer campaigns and journeys: [Learn how to target audiences in Journey Optimizer](/help/using/audience/target-audiences.md)
* To target the published resulting audiences in Journey Optimizer: [Learn how to target audiences in Journey Optimizer](/help/using/audience/about-audiences.md)
* For compositions that are not counted in the 50 published compositions per sandbox: [Federated audience composition](/help/using/audience/federated-audience-composition.md)
* When an audience composition returns an error code: [Audience composition errors](/help/using/audience/audience-composition-errors.md)

**Personas:**

* **marketer:** Can create a composition workflow from the Audiences menu by selecting Create Audience, then Compose Audience. Can specify a title and a description in the composition properties. Can add as many activities as needed between the Audience and Save activities. Can publish the composition to save the resulting audiences into Adobe Experience Platform. The page states that you can publish up to 50 compositions in a given sandbox. Where: "Create a composition workflow".

**Onboarding:**

* **Level:** Beginner
* **First minimal step:** Access the Audiences menu, select Create Audience, then select Compose Audience.
* **Success check:** The composition is published, and the resulting audiences are saved into Adobe Experience Platform and are ready to be targeted in Journey Optimizer.
* **Next:** Once the composition is published and the resulting audiences are ready to be targeted in Journey Optimizer: [Learn how to target audiences in Journey Optimizer](/help/using/audience/about-audiences.md)

+++

<!-- ai-section-version: 1 | source-hash: 2b80bdad -->
