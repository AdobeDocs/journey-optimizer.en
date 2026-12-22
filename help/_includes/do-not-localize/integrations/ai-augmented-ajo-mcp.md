---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** The Adobe Journey Optimizer MCP server (Beta) lets you query campaigns, journeys, and offers with plain-language prompts from an MCP-compatible application, through read-only tools.

**Intents:**

* Understand what the Model Context Protocol is and what the Adobe Journey Optimizer MCP server exposes.
* Get a human-readable summary of a journey's branching, conditions, and actions.
* Check campaign statuses and channel configurations in plain language.
* Verify sender domains, unsubscribe settings, and IP pools before using a channel configuration in a journey or campaign.
* See which marketing actions and governance policies are attached to a channel configuration.
* Connect the Adobe Journey Optimizer MCP server to Claude Web, Claude Desktop, or Cursor.

**Glossary:**

* **Model Context Protocol (MCP):** An open standard that lets applications expose back-end tools to large language models (LLMs) in a uniform way.
* **Adobe Journey Optimizer MCP server** *(product-specific)*: The MCP server that surfaces campaign and sandbox operations inside MCP-compatible applications. It surfaces retrieve APIs as plain-language answers.
* **List Campaigns** *(product-specific)*: Tool to browse your Adobe Journey Optimizer marketing campaigns. Supports filtering by status (DRAFT, LIVE, STOPPED, COMPLETED).
* **Get Campaign** *(product-specific)*: Tool to fetch full details and configuration for a specific campaign by ID, including audience targeting, schedule, channel, and content settings.
* **Get All Journeys** *(product-specific)*: Tool to browse all the journeys in your Adobe Journey Optimizer sandbox.
* **Get Journey** *(product-specific)*: Tool to fetch full details for a specific journey by ID, including its branching, conditions, and actions.
* **Visualize your journeys** *(product-specific)*: Tool to render your journeys with interactive tools so you can explore their structure and flow visually.
* **List Channel Configurations** *(product-specific)*: Tool to filter channel configurations by name, status (draft, active, archived, deactivated), or channel type across all AJO channels: Email, Mobile message, Push notification, WhatsApp, Direct Mail, In-App messaging, Web, Code-based experience, Content cards, LINE, Live Activity.
* **Get Channel Configuration** *(product-specific)*: Tool to retrieve full configuration details for a specific channel configuration, including sender/reply-to addresses, subdomains, IP pools, and unsubscribe settings.
* **List Configuration Resources** *(product-specific)*: Tool to list supporting resources referenced by channel configurations, such as push credentials, email subdomains, IP pools, SMS credentials, WhatsApp credentials, direct mail routing, LINE channel settings, and Live Activity registry.
* **Get Configuration Resource** *(product-specific)*: Tool to retrieve full details for a single configuration resource by type and ID.
* **List Marketing Actions** *(product-specific)*: Tool to list available marketing actions for data governance policy enforcement.

**Guardrails:**

* All tools of the Adobe Journey Optimizer MCP server are read-only. Write operations (creating, updating, or deleting objects) are not supported in the current Beta release.
* The Adobe Journey Optimizer MCP server is a Beta feature. Its documentation is subject to change prior to general availability.
* Connecting MCP clients or servers to Adobe products is a customer-elected configuration. Customers are responsible for evaluating the security and suitability of any MCP integration.

**Prerequisites and permissions:**

* An active Adobe Journey Optimizer license.
* Access to a supported MCP-compatible application (currently Claude Web, Claude Desktop, or Cursor).
* The necessary permissions in Adobe Journey Optimizer to view campaigns, journeys and offers: at minimum View permissions for the objects you want to query. No write permissions are required.

**Terminology:**

* Canonical name: Model Context Protocol — Acronym: MCP
* Canonical name: large language model — Acronym: LLM
* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer

**FAQ:**

* **Which MCP clients are supported?** The Adobe Journey Optimizer MCP server is currently available for Claude Web, Claude Desktop, and Cursor.
* **What Adobe Journey Optimizer objects can I access via MCP?** Campaigns, journeys, offers, channel configurations, configuration resources, and sandbox information. Operations are read-only (retrieve APIs).
* **Do I need developer access to use the Adobe Journey Optimizer MCP server?** No. Marketers can interact with it using natural language prompts in any supported MCP client, while developers can also use it in developer tools that support MCP.
* **Is my data sent to the MCP client provider?** When you submit a prompt, the MCP client may send relevant context, including Adobe Journey Optimizer data returned by the MCP server, to its model for processing.
* **Can I use the MCP server in sandbox environments?** Yes. The MCP server respects your Adobe Journey Optimizer sandbox configuration. You can query sandbox-specific data by specifying the sandbox in your prompt or by connecting with credentials scoped to a particular sandbox.
* **Which server endpoint URL do I use in an MCP client?** `https://ajo-mcp.adobe.io/mcp`. In Claude Web or Claude Desktop, go to Connectors and select Adobe Journey Optimizer.

**Examples:**

* Status audit prompt: "Which campaigns/journeys are currently live?"
* Campaign and journey details prompt: "Walk me through everything set up in campaign [ID]."
* Schedule and timing prompt: "Is campaign [ID] a one-time send or recurring?"
* Troubleshooting prompt: "Why might campaign [ID] not be sending?"
* Channel configuration prompt: "What sender address and reply-to are configured for my marketing email config?"
* Governance prompt: "What marketing actions are available in my sandbox?"

**Best practices:**

* To reduce risk, Adobe encourages testing integrations in a sandbox environment prior to productive use, and carefully reviewing and validating all MCP-initiated actions and responses before confirming or relying on them.
* Review the privacy and data-handling policies of your MCP client provider before connecting to production data.

**Personas:**

* **marketer:** Can query campaigns, journeys, and offers using plain-language prompts, without writing API calls or navigating product screens. Can ask which campaigns or journeys are currently live. Can ask the MCP server to review the setup of campaign [ID] for any issues. The page states that all tools are read-only. Where: "Use cases".
* **developer:** Can use the Get Campaign tool to fetch full details and configuration for a specific campaign by ID. Can use the Get Journey tool to fetch full details for a specific journey by ID. Can use the Get Configuration Resource tool to retrieve full details for a single configuration resource by type and ID. The page states that write operations are not supported in the current Beta release. Where: "Available tools".

**Onboarding:**

* **Level:** Beginner, Intermediate
* **First minimal step:** Use the server endpoint URL `https://ajo-mcp.adobe.io/mcp` when setting up the MCP server in your MCP client.

+++

<!-- ai-section-version: 1 | source-hash: 3c6ec255 -->
