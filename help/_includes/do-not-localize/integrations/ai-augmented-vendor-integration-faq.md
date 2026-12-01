---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page answers frequently asked questions about Integrations in Adobe Journey Optimizer, covering configuration, authentication, supported channels and formats, permissions, and troubleshooting.

**Intents:**

* Understand how Integrations pull content and data from third party systems into campaigns and journeys to personalize messages.
* As an administrator, create, test and activate an integration from Configurations > Integrations > Manage > Create Integration.
* As a marketer, add an active integration to a Text or HTML component with Add personalization and map attributes.
* Check which channels, API response formats and API patterns Integrations support.
* Troubleshoot a test connection that fails or stays invalid, or an integration that marketers do not see in the picker.

**Glossary:**

* **Integrations** *(product-specific)*: The Journey Optimizer feature that connects external data sources so you can pull content and data from third party systems into your campaigns and journeys, and personalize messages using that data.
* **Response payload step** *(product-specific)*: The configuration step where you paste a sample JSON response so the system can detect data types and you can choose which fields are exposed for personalization in messages. You can limit which fields are available to marketers during authoring.
* **Retrieval API**: An API that targets specific content.
* **Listing API**: An API that uses broad list or pagination patterns.

**Guardrails:**

* For API call responses, JSON and HTML are supported for field mapping. Raw binary image output is not available for this workflow.
* Retrieval APIs are supported. Listing APIs are not supported for this integration model.
* Responsibility for securing endpoints lies with the third party platform and your team.

**Prerequisites and permissions:**

* To start using Integrations, users need to be granted the Manage AJO integration configuration and View AJO integration configuration permissions.

**Applicability:**

* Applies: journeys and campaigns, for outbound channels (for example email, mobile message, and push), within current product limits.
* Applies: Fragments (the Integrations feature is supported in Fragments).

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Experience Platform
* Do not confuse: "Integrations" ≠ "Sources". Integrations are for personalization fields in message content that you drive from APIs. Sources and other data ingestion capabilities serve different purposes (for example batch data ingestion and profile enrichment).

**FAQ:**

* **Who configures Integrations, and who uses them in content?** Administrators create and activate the technical configuration. Marketers use Add personalization in Text or HTML components, open Integrations, choose an active integration, and map attributes.
* **Which authentication types are supported?** No Authentication, API key, Basic Auth, and OAuth 2.0 (with payload configuration for OAuth where applicable).
* **What does an administrator provide when configuring an integration?** A name and description, an API endpoint URL (optionally with path variables), path template values, GET or POST, optional headers and query parameters, an authentication method, policy settings (such as timeout and optional cache or retry), and a sample JSON response to map fields. Then run Send test connection and Activate when valid.
* **How do marketers map values to variables in the configuration?** With Pills mode in the personalization editor, you can map values to variables in the configuration (such as header or query parameters, or path variables in the URL).
* **Do Integrations replace Adobe Journey Optimizer connectors to Experience Platform Sources?** No. Use each capability for its intended scope.
* **Which vendors can I integrate with?** You can integrate with any third party platform that exposes a compatible API endpoint. Illustrative vendor patterns and configuration examples can help you model compatible APIs.

**Troubleshooting:**

* **Test connection fails or stays invalid:** Verify the endpoint URL, HTTP method, path templates, headers and query parameters, authentication, and policy timeout, and use Send test connection after adjustments. For payload issues, ensure the sample reflects valid JSON and that selected fields match what the API returns.
* **Marketers do not see the integration in the picker:** Integrations must be activated after a successful test. Only active integrations appear when marketers open Integrations. If the integration is still draft or inactive, complete activation first.

**Examples:**

* Integrations use cases: rewards points from loyalty systems, product price information, recommendations from recommendation engines, and logistics updates such as delivery status.

**Related pages:**

* For an overview of what Integrations do: Learn more on the Integrations overview (integrations/integrations.md)
* For creating and configuring an integration, authentication types, response payload mapping, test connection and activation: Learn more on creating an integration (integrations/integrations.md)
* For personalization with Integrations in message content: Learn more on personalization with Integrations (integrations/integrations.md)
* For supported channels, response formats and retrieval versus listing APIs: Learn more on supported channels (integrations/integrations.md)
* For Integrations permissions: Learn more on Integrations permissions (integrations/integrations.md)
* For vendor integration examples and procedures: Learn more on vendor integration examples (integrations/vendor-integration.md)
* For Fragments: Learn more on Fragments (integrations/aem-fragments-gs.md)

**Personas:**

* **marketer:** Can use Add personalization on a Text or HTML component in campaign or journey content, go to Integrations, select an integration, and save. Can map values to variables in the configuration with Pills mode in the personalization editor. The page states that only active integrations appear when marketers open Integrations. Where: "Configuration".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** In campaign or journey content, use Add personalization on a Text or HTML component, then go to Integrations and select an integration.

+++

<!-- ai-section-version: 1 | source-hash: b22c5a62 -->
