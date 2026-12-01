---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** In Journey Optimizer, you can create code-based experiences in a journey or a campaign and edit their code content using the personalization editor.

**Intents:**

* Add a code-based experience to a journey with an Action activity, selecting Code-based experience as the action type.
* Create a code-based experience campaign with the Scheduled - Marketing campaign type.
* Select or create the code-based experience configuration to use.
* Author code in the personalization editor in the HTML or JSON authoring mode, optionally starting from an existing content template.
* Add HTML or JSON expression fragments, or save part of the code content as a fragment.
* Add a decision policy to a code-based experience, from the personalization editor or from the Decisioning section of the journey or campaign edition screen.

**Glossary:**

* **Code-based experience configuration** *(product-specific)*: The channel configuration selected or created when you add a code-based experience to a journey or a campaign. It defines the surface for which a developer makes an API or SDK call to fetch content.
* **Label**: The text entered in a journey to identify the code-based experience action in the journey canvas.
* **Personalization editor** *(product-specific)*: A non-visual experience creation interface which allows you to author your code, with all the Journey Optimizer personalization and authoring capabilities.
* **Authoring mode**: The format used to author code in the personalization editor: HTML or JSON. You can switch from HTML to JSON, and vice versa.
* **Priority score** *(product-specific)*: When you have multiple code-based experience actions using the same channel configuration, the Priority score of the journey or of the campaign determines what is delivered to the end-user if they qualify for more than one action.
* **Decisioning section** *(product-specific)*: The section displayed with the dedicated icon on the right rail of the journey or campaign edition screen. You can directly add a decision policy there without opening the personalization editor. If a decision policy is already associated with the code-based experience, for example through a content template, the Decisioning section displays it, and you can change or edit it from there without opening the code editor.
* **Editable form fields** *(product-specific)*: Predefined fields of a code-based experience content template. You can manage the content of these fields without opening the personalization editor.

**Guardrails:**

* Changing the authoring mode will result in losing all of your current code, so make sure to switch modes before you start authoring.
* The content templates available to choose are scoped to either HTML or JSON based on the channel configuration that has been chosen beforehand.
* When you create a code-based experience campaign, Custom upload (CSV) audiences are not supported for code-based experiences.
* Legacy native channel activities (Email, Push, Mobile, In-app, Web, Code-based experience, and Content Card) are deprecated as of the March 2026 release. Existing journeys using these activities continue to work without any changes, and no migration is required.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer

**FAQ:**

* **Which campaign type do I select to create a code-based experience campaign?** Select the Scheduled - Marketing campaign type.
* **What happens if I change the authoring mode after I start authoring?** Changing the authoring mode will result in losing all of your current code, so make sure to switch modes before you start authoring.
* **What determines what is delivered when multiple code-based experience actions use the same channel configuration?** The Priority score of the journey or of the campaign determines what is delivered to the end-user if they qualify for more than one action.
* **Does a code-based experience in a journey come with a Wait activity?** Yes. An Action activity with Code-based experience selected as the action type is an inbound experience activity and comes with a 3-day Wait activity.
* **Can I add a decision policy without opening the personalization editor?** Yes. From the journey or campaign edition screen, use the dedicated icon on the right rail to display the Decisioning section and add a decision policy there.
* **When are my code-based experience changes applied?** As soon as your developer makes an API or SDK call to fetch content for the surface defined in your channel configuration, the changes are applied to your web page or app.

**Related pages:**

* To create a journey: [Create a journey](/help/using/building-journeys/journey-gs.md)
* For details on the activity to drag and drop from the Actions section of the palette: [Action activity](/help/using/building-journeys/journey-action.md)
* For the Wait activity that comes with a code-based experience in a journey: [Wait activity](/help/using/building-journeys/wait-activity.md)
* To select or create the code-based experience configuration: [Code-based configuration](/help/using/code-based/code-based-configuration.md)
* For priority scores: [Learn more on priority scores](/help/using/conflict-prioritization/priority-scores.md)
* To use an existing content template as a basis for code content: [Learn how to use content templates](/help/using/content-management/use-content-templates.md)
* To add one or more inbound actions to a code-based experience in a journey: [Add multiple inbound actions](/help/using/delivery/multiple-inbound-actions.md)
* To create a campaign: [Create an Action campaign](/help/using/campaigns/create-campaign.md)
* For more information on how to configure a campaign: [Get started with campaigns](/help/using/campaigns/get-started-with-campaigns.md)
* For the guardrails on Custom upload (CSV) audiences: [About Adobe Experience Platform audiences](/help/using/audience/target-audiences.md)
* To manage editable form fields of a code-based experience content template: [Use editable form fields in code-based experiences](/help/using/code-based/code-based-form-fields.md)
* To author code with the personalization editor: [personalization editor](/help/using/personalization/personalization-build-expressions.md)
* To add HTML or JSON expression fragments: [Use expression fragments](/help/using/personalization/use-expression-fragments.md)
* For the detailed steps to create a decision policy: [Get started with decisions policies](/help/using/experience-decisioning/create-decision.md)

**Personas:**

* **marketer:** Can add a code-based experience to a journey with an Action activity, selecting Code-based experience as the action type and entering a Label. Can create a code-based experience campaign with the Scheduled - Marketing campaign type. Can author code in the personalization editor in the HTML or JSON authoring mode. Can add a decision policy from the personalization editor or from the Decisioning section of the journey or campaign edition screen. The page states that changing the authoring mode will result in losing all of your current code. Where: "Intents".

**Onboarding:**

* **Level:** Experienced
* **First minimal step:** Create a journey or a campaign.
* **Success check:** Your developer makes an API or SDK call to fetch content for the surface defined in your channel configuration. As soon as this happens, the changes will be applied to your web page or app.
* **Previous:** Before adding a code-based experience to a journey, create the journey: [Create a journey](/help/using/building-journeys/journey-gs.md)

+++

<!-- ai-section-version: 1 | source-hash: 96b41867 -->
