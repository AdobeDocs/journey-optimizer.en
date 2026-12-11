---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** For the legacy Decision Management capability, you can simulate which offers will be delivered to a test profile for a given placement, to validate your decisioning logic with no impact on the targeted recipients.

**Intents:**

* Access simulation from the Simulation tab of the Decision management > Offers menu.
* Select test profiles with Manage profile by choosing an identity namespace and entering an identity value, then switch between the saved test profiles in the Test profile drop-down list.
* Add decision scopes by selecting a placement and a decision, and adjust the number of offers to request for each decision scope.
* Edit the default simulation settings in the Deduplication and Response format sections of Settings.
* Display the best available offers for each decision according to the selected test profile with View results.
* Display the request and response payloads with View code, and copy the request payload with the Copy to clipboard button to use it outside of Journey Optimizer, for troubleshooting purpose for example.

**Glossary:**

* Simulation *(product-specific)*: Lets you simulate which offers will be delivered to a test profile for a given placement, to test and refine various versions of your offers with no impact on the targeted recipients. This capability simulates a single request to the Decisioning API.
* Identity namespace: Defines the context of an identifier such as an email address or CRM ID. In simulation, you select the identity namespace used to identify test profiles.
* Deduplication *(product-specific)*: Settings section where you can choose to allow duplicate offers across decisions and/or placements, which means that multiple decisions/placements may get assigned the same offer. By default, all Deduplication flags are enabled for simulation, which means that the decision engine allows duplicates and can make the same proposition across multiple decisions/placements.
* Response format *(product-specific)*: Settings section where you can choose to include metadata in the code view; the selected metadata is displayed in the request and response payloads when selecting View code. When turning on the option, all items are selected by default.
* Code view *(product-specific)*: Shows the developer information for the current user, with a Response payload tab and a Request payload tab. By default, the Response payload is displayed.

**Guardrails:**

* When you adjust the number of offers to request for a decision scope, you can request up to 30 offers.
* Even if you define several decision scopes, only one API request is simulated.
* Currently for simulation data you can only use the Hub API.
* As simulation does not generate any decision event, the capping count is not impacted.

**Prerequisites and permissions:**

* You must have test profiles available to simulate which offers will be delivered to them.

**Terminology:**

* Canonical name: Decision Management — variants: Decision management
* Do not confuse: "Decision Management" (the legacy capability this page covers simulations for) ≠ "Decisioning" (the new capability, documented in Get started with Decisioning).

**FAQ:**

* **Does a simulation impact the capping count?** No. As simulation does not generate any decision event, the capping count is not impacted.
* **How many offers can I request for a decision scope?** You can request up to 30 offers. For example, if you select 2, the best 2 offers display for this decision scope.
* **How many API requests are simulated when I define several decision scopes?** Even if you define several decision scopes, only one API request is simulated.
* **Do the selected test profiles stay listed in the Simulation tab?** Yes. The profiles selected remain listed as test profiles in the Simulation tab from session to session until they are removed using Manage profile.
* **What do I need to do after I change profiles or update decision scopes?** Each time you change profiles or update decision scopes, you need to refresh the results using the View results button.
* **What do I replace when copying the request or response payloads into my own code?** Make sure you replace `{USER_TOKEN}` and `{API_KEY}` with valid values.

**Related pages:**

* If you are using the new Decisioning capability: [Get started with Decisioning](/help/using/experience-decisioning/gs-experience-decisioning.md)
* If you are not sure which capability you are using: [Compare Decision management and Decisioning](/help/using/experience-decisioning/gs-decision.md)
* For the Decisioning API and its request properties: [Deliver offers using the Decisioning API](/help/using/offers/api-reference/offer-delivery-api/decisioning-api.md)
* For the capping count: [capping](/help/using/offers/offer-library/add-constraints.md)
* To create the test profiles needed for simulation: [create test profiles](/help/using/audience/creating-test-profiles.md)
* For Adobe Experience Platform identity namespaces: [Get Started with Identities in Journey Optimizer](/help/using/audience/get-started-identity.md)
* To learn more about decisions: [decisions](/help/using/offers/offer-activities/create-offer-activities.md)

**Personas:**

* **marketer:** Can select test profiles with Manage profile by choosing an identity namespace and entering an identity value. Can add decision scopes by selecting a placement and a decision, and adjust the number of offers to request. Can display the best available offers for each decision according to the selected test profile with View results. The page states that up to 30 offers can be requested. Where: "Intents".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Select the Simulation tab from the Decision management > Offers menu.
* **Success check:** The best available offers are displayed according to the selected profile for each decision.
* **Previous:** You must have test profiles available to simulate which offers will be delivered to them: [create test profiles](/help/using/audience/creating-test-profiles.md)

+++

<!-- ai-section-version: 1 | source-hash: 952d92d7 -->
