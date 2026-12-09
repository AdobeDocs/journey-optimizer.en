---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** Two REST APIs let you manage Loyalty Challenges programmatically: the Loyalty challenge metadata API manages challenges, and the Loyalty challenge state API queries and updates challenge participation state for individual profiles.

**Intents:**

* Create, retrieve, update, publish, archive, and duplicate challenges with the Loyalty challenge metadata API.
* Retrieve all challenges with filtering and sorting with the Loyalty challenge metadata API.
* Automate challenge operations or integrate loyalty program management into your own tools and workflows with the Loyalty challenge metadata API.
* Retrieve all challenge participation records for a profile, or check the state of a specific task within a challenge, with the Loyalty challenge state API.
* Withdraw a profile from one or more challenges with the Loyalty challenge state API.
* Send the headers that all Loyalty Challenges API calls require.

**Glossary:**

* **Loyalty challenge metadata API** *(product-specific)*: The REST API that lets you manage the full lifecycle of challenges outside the Journey Optimizer UI.
* **Loyalty challenge state API** *(product-specific)*: The REST API that lets you interact with challenge participation records at the profile level, to query a profile's current participation status, progress, and task completion.

**Prerequisites and permissions:**

* All Loyalty Challenges API calls require the following headers:
  * `Authorization`: Bearer token from your IMS access token.
  * `x-gw-ims-org-id`: Your IMS organization ID.
  * `x-api-key`: Your client ID (API key).
  * `x-sandbox-name`: The name of the sandbox to target.

**Terminology:**

* Canonical name: Loyalty Challenges APIs. Variants: Loyalty Challenges REST APIs.
* Canonical name: Loyalty challenge metadata API.
* Canonical name: Loyalty challenge state API.
* Do not confuse: "Loyalty challenge metadata API" (manages challenges) ≠ "Loyalty challenge state API" (challenge participation state for individual profiles).

**FAQ:**

* **How many REST APIs are available for Loyalty Challenges?** Two: the Loyalty challenge metadata API and the Loyalty challenge state API.
* **Can I manage challenges outside the Journey Optimizer UI?** Yes. The Loyalty challenge metadata API lets you manage the full lifecycle of challenges outside the Journey Optimizer UI.
* **Can I duplicate a challenge through the API?** Yes. The Loyalty challenge metadata API lets you duplicate an existing challenge including its journey metadata and campaigns.
* **Can I withdraw a profile from a challenge through the API?** Yes. The Loyalty challenge state API lets you withdraw a profile from one or more challenges.
* **Which API do I use to check a profile's progress in a challenge?** The Loyalty challenge state API, which you use to query a profile's current participation status, progress, and task completion.
* **Which headers do Loyalty Challenges API calls require?** `Authorization`, `x-gw-ims-org-id`, `x-api-key` and `x-sandbox-name`. Follow the authentication tutorial to retrieve these credentials.

**Personas:**

* **developer:** Can create, retrieve, update, publish, archive, and duplicate challenges with the Loyalty challenge metadata API. Can retrieve all challenge participation records for a profile, check the state of a specific task, or withdraw a profile from one or more challenges with the Loyalty challenge state API. The page states that all Loyalty Challenges API calls require the `Authorization`, `x-gw-ims-org-id`, `x-api-key` and `x-sandbox-name` headers. Where: "Authentication".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Follow the authentication tutorial to retrieve the credentials for the `Authorization`, `x-gw-ims-org-id`, `x-api-key` and `x-sandbox-name` headers.

+++

<!-- ai-section-version: 1 | source-hash: 7d581a51 -->
