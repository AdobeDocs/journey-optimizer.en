---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** Journey Optimizer includes a dedicated workspace that imports existing email content, fragments, journeys and transactional email messages from another marketing platform and converts them into Journey Optimizer content templates, fragments, journeys and API-triggered campaign drafts.

**Intents:**

* Set up a connection to a source platform so that content or journeys can be imported through an API.
* Import email content by uploading HTML files or by browsing from a connection, and convert it into a Journey Optimizer content template.
* Import fragments from the Fragments tab, or resolve fragment action items while migrating an email.
* Import journeys by uploading screenshots of the journey flow or by browsing from a connection, resolve their action items and migrate them.
* Import transactional email messages from a connected marketing platform to create API-triggered campaign drafts.
* Track the status of imported items with the KPIs and filters of the workspace overview.

**Glossary:**

* **Connection** *(product-specific)*: The link between Journey Optimizer and a source platform, used to import content or journeys through an API.
* **Base API URL**: The root URL of the source system's API, without any resource path or query string, such as `https://api.example.com`.
* **API Key**: An authentication method that sends a single credential with each request.
* **OAuth 2.0**: An authentication method that uses a token-based protocol, better suited to enterprise and third-party APIs.
* **Client ID**: The public identifier assigned to your application when you registered it with the authorization server.
* **Client Secret**: The confidential credential associated with your client ID, known only to your application and the authorization server.
* **Token URL**: The authorization server endpoint that issues access tokens for the client credentials flow, typically ending in `/oauth/token` or `/token`.
* **Default connection** *(product-specific)*: A connection marked as default from the advanced menu, so that it is pre-selected the next time you import content or journeys.
* **Fragments** *(product-specific)*: Reusable building blocks within an email, such as headers, footers, or promotional blocks, that you build once and reuse across multiple emails.
* **Fragment action item** *(product-specific)*: An item that Journey Optimizer surfaces on an email for each referenced content block it identifies while migrating the email, so that the content block can be resolved without leaving the email migration flow.
* **Action items** *(product-specific)*: Items to resolve before an item can be migrated. For journeys, they are resolved from the Action items panel and include Journey name, Content templates, Channel configurations and Audience segments; the panel header shows a live count of resolved items out of the total.
* **Action required** *(product-specific)*: The status of an item that has unresolved action items and needs your input before it can be migrated.
* **Processing** *(product-specific)*: The status of an item that is currently being migrated.
* **Migrated** *(product-specific)*: The status of an item that was successfully migrated and is available in Journey Optimizer.
* **Failed** *(product-specific)*: The status of an item whose migration could not complete and that needs attention.

**Guardrails:**

* Connection Name: names must start with a letter and can only contain letters, numbers, underscores, or hyphens, between 4 and 50 characters long.
* Client ID, Client Secret and Token URL are required for OAuth 2.0 connections.
* HTML email files must be in `.html` or `.htm` format and no larger than 10 MB.
* Journey screenshots must be in .png, .jpg, .gif or .webp format and no larger than 5 MB.
* For journeys, any missing or invalid information blocks migration and appears inline on the relevant action items.

**Prerequisites and permissions:**

* Availability: the capability is only available for a set of organizations (Limited Availability). To gain access, contact your Adobe representative.
* Permissions to migrate content and journeys: Manage Campaigns, Manage Journeys, Manage Message, Manage Segments, Manage Library items, View and Manage sandboxes and Manage AJO integration configuration.
* A connection is required to import content or journeys through an API. A connection is not required if you upload HTML files or screenshots instead of importing through an API.
* For transactional email campaigns, make sure your source platform is connected to the workspace before you start.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer

**FAQ:**

* **Do I need a connection to import email content or journeys?** A connection is not required if you upload HTML files or screenshots instead of importing through an API.
* **What happens to the scripting syntax of the source email?** The workspace converts the source scripting syntax to Handlebars syntax automatically. Certain source date tokens are mapped automatically and are not surfaced as personalization placeholders to map.
* **Where are the images of an imported email stored?** You select a folder to upload the email's images to Experience Manager Assets, then select Upload assets.
* **How do I import a journey?** From the Journeys tab, upload screenshots of the journey flow or browse and select journeys from your connected marketing platform. Journeys are prepared as editable drafts you can review on a visual canvas before they are migrated, and you resolve each action item before migrating.
* **What does Journey Optimizer check when I migrate a journey?** It runs a final check on the journey, re-validating email templates and confirming the journey name is set. Once the check passes, a confirmation step guards against accidental migrations, and the page then reflects the processing status.
* **What happens if a journey migration completes but some action items could not be applied?** You are told exactly how many and pointed to Journey Optimizer to finish them.
* **Can I delete a journey migration?** Yes. If you no longer need a journey migration, delete it either from the journey list or from the menu inside an open journey.
* **What is created when I migrate a transactional email?** An API-triggered campaign in Journey Optimizer. Review the campaign, then publish it when you are ready to start sending.

**Related pages:**

* For the permissions required to migrate content and journeys: [Learn more on roles and permissions](/help/using/administration/permissions.md)
* For using the migrated content templates: [Learn more on Content template](/help/using/content-management/use-content-templates.md)
* For working with the migrated journey: [Learn more on Journey creation](/help/using/building-journeys/journey-gs.md)
* For the configuration to apply to an imported transactional email: [configurations](/help/using/configuration/channel-surfaces.md)

**Personas:**

* **marketer:** Can import email content from the Email content tab by uploading HTML files or by browsing from a connection. Can map each personalization placeholder to the corresponding profile attribute and add a Subject line. Can import fragments from the Fragments tab. Can import journeys from the Journeys tab by uploading screenshots or by browsing from a connection. Can resolve each item of the Action items panel of a journey, then select Migrate. Can import transactional email messages from the Campaigns tab to create API-triggered campaign drafts. Can track imported items with the KPIs and filters of the workspace overview. The page states that HTML email files must be in .html or .htm format and no larger than 10 MB. Where: "Migrate content and journeys".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Access the workspace directly from the Journey Optimizer homepage.
* **Success check:** Your content template is now available in Journey Optimizer and ready to use in your journeys.

+++

<!-- ai-section-version: 1 | source-hash: 94444182 -->
