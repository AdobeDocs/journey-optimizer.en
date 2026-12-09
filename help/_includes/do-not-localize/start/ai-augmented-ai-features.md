---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page gives an overview of the AI and machine learning features of Adobe Journey Optimizer: Coworker and its skills, the MCP server, AI Assistant and its agents, AI-powered content generation, and AI-related capabilities such as Formula optimization, Send-Time Optimization and AI models for decisioning.

**Intents:**

* Understand what Coworker is, how it relates to AI Assistant, and which Coworker skills exist for Journey Optimizer.
* Connect Journey Optimizer to MCP-compatible AI applications through the MCP server to query campaigns, journeys, offers, and channel configurations.
* Open and use AI Assistant to ask product knowledge questions and get operational insights about journeys.
* Use Journey Agent and the Experimentation Agent in AI Assistant, and learn about the Audience Agent and Agent Orchestrator.
* Find the generative AI features for content (text, images, full content, variations, personalization expressions, brand alignment, templates).
* Identify the AI-related capabilities across Journey Optimizer and the data they need, such as Formula optimization, Send-Time Optimization, and AI models for decisioning.

**Glossary:**

* **Coworker** *(product-specific)*: Adobe's conversational experience that integrates with your business applications and automates customer experience and marketing workflows across your Adobe applications. You describe a business goal in natural language, and Coworker plans, executes, and validates the work. It keeps what AI Assistant's agents already do (product knowledge, operational and data insights) and adds the enterprise harness, skills, governance, and memory needed to complete the work end to end.
* **Coworker skills** *(product-specific)*: dedicated Coworker capabilities in Journey Optimizer for Journeys, Loyalty, Content Management, Decisioning, Channels, and Orchestrated campaigns. For Content Management, they discover, create, update, clone, and publish templates, fragments, landing pages, and inline message variants using 15 read/write MCP tools.
* **MCP server** *(product-specific)*: the Journey Optimizer server that uses the Model Context Protocol so that MCP-compatible AI applications such as Claude Web, Claude Desktop, and Cursor can query campaigns, journeys, offers, and channel configurations with plain-language prompts, with no API calls or UI navigation required.
* **AI Assistant** *(product-specific)*: the in-product conversational guide to Journey Optimizer, powered by generative AI and specialized agents for journey optimization and experimentation. It opens from the AI Assistant icon in the top bar, in a panel on the right side of the screen.
* **Product Knowledge**: the AI Assistant capability for questions about Journey Optimizer features and concepts.
* **Operational Insights (Beta)**: the AI Assistant capability that gives real-time information about your journeys.
* **Show sources**: the AI Assistant option that gives access to the documentation related to a response.
* **Journey Agent** *(product-specific)*: the AI agent that includes two skills in AI Assistant, Analyze and Create, to optimize existing journeys or build new ones from natural language prompts.
* **Journey analyze skill** *(product-specific)*: helps you optimize journey performance through natural language analysis: Journey Fallout Analysis, Audience Overlap Detection, Schedule Conflict Detection, and Operational Insights.
* **Journey create skill** *(product-specific)*: helps you build journeys from natural language prompts, translating your goals into structured journey configurations (event- and audience-based starts, conditional logic, multi-channel messaging, scheduling).
* **Experimentation Agent** *(product-specific)*: the AI agent for running and managing digital experiments across websites, emails, push messages, and applications: performance analysis, insights generation, opportunities discovery, content analysis, and recommendation generation.
* **Audience Agent** *(product-specific)*: an agent for conversational audience exploration and management across Adobe Experience Platform, including duplicate detection and size tracking.
* **Agent Orchestrator** *(product-specific)*: coordinates multiple specialized agents to solve complex, multi-step marketing challenges; it automatically determines which agents to involve and sequences their work.
* **Generate Content** *(product-specific)*: the generative AI feature to create and personalize content (subject lines, body text, images, and complete message variations). It also generates new personalization expressions, explains existing code, or fixes issues from the Personalization Editor or from the Email Designer toolbar (Add expression).
* **Full Content Generation**: generates complete content experiences (text and images) in one flow for email, web, landing pages, and push.
* **Image Generation**: generates custom images using Adobe Firefly.
* **Formula optimization** *(product-specific)*: Journey Optimizer analyzes Decisioning rules and ranking formulas expressed in PQL syntax and suggests simplifications that preserve the original logic. The AI suggests a shorter expression that returns the same result on simulated profiles. You can replace the original PQL with the optimized version directly from the Optimize window (One-click apply).
* **Optimize indicator**: the red Optimize indicator that appears next to a rule or formula when a simplification is found; it opens a side-by-side comparison of the original and AI-suggested expressions.
* **Validation report** *(product-specific)*: in Formula optimization, a downloadable analysis (TSV) showing how each simulated profile is evaluated against both versions before you apply the change.
* **Experiment Accelerator** *(product-specific)*: helps you run experiments faster with AI-driven insights and recommendations, identifying winning content variations more quickly (listed under Content experimentation).
* **Send-Time Optimization** *(product-specific)*: uses AI to predict the optimal time to send each message; it analyzes historical engagement data (opens and clicks) to predict when each customer is most likely to engage, and automatically schedules delivery within your specified time window.
* **Image to HTML** *(product-specific)*: transforms static image designs (JPEG, PNG) into editable HTML email templates using AI-powered conversion.
* **GenStudio for Performance Marketing**: Adobe GenStudio for Performance Marketing integrates with Journey Optimizer to create AI-powered email content and import templates into Journey Optimizer for orchestration; you export Journey Optimizer templates to GenStudio, generate variations with AI, and bring them back for deployment.
* **Brand alignment**: AI-powered scoring that measures how well your content aligns with your brand guidelines (tone, voice, and messaging consistency).
* **AI models for decisioning** *(product-specific)*: intelligent ranking models that rank offers by conversion rate (conversions ÷ impressions), automatically showing each customer the offer most likely to convert.
* **Auto-optimization**: AI model type that learns from the overall, non-personalized performance of your offers to automatically improve conversion over time.
* **Personalized optimization**: AI model type that uses customer profile attributes, behavior, and audience membership to predict the best offer for each individual.

**Guardrails:**

* MCP server: all operations are currently read-only.
* Formula optimization: only rules and ranking formulas whose PQL expression is larger than 2 KB (UTF-8 encoded) are targeted for analysis; smaller expressions are not analyzed.
* Auto-optimization minimum data: at least 2 offers with 100+ display events and 5+ click events each within the last 14 days. Offers below this threshold are treated as new and only served through exploration traffic.
* Personalized optimization: uses a rolling 30-day window. By default, offers with fewer than 1,000 impressions or 50 conversions will not get a model trained for them (default). Up to 5 audiences can be selected to train a single model.

**Prerequisites and permissions:**

* AI Assistant: you must agree to the Adobe Experience Cloud Generative AI User Guidelines before using AI Assistant.
* Coworker: once an organization is enabled, administrators control who can use Coworker, and Coworker respects your Journey Optimizer permissions.
* Journey Agent permissions: View Journeys (view insights into journeys in AI Assistant), Manage Journeys (create new journeys in AI Assistant), View Segments (view insights into audiences and search existing audiences), Manage Segments (create new audiences in AI Assistant), View Journey Events, Data Sources and Actions (required for the Create skill to search journey events and custom actions).
* Experimentation Agent permissions: View Experiments (view insights into experiments in AI Assistant), Manage Experiment Metadata (create new experiments in AI Assistant). The Experimentation Agent is available with the Journey Optimizer Experimentation Accelerator license.
* Formula optimization: uses the same generative AI access controls as Generate Content; users must be granted the Generate Content permission on the AI Assistant resource.

**Applicability:**

* Operational insights in AI Assistant: currently applies only to Journeys, with data from your current sandbox.
* GenStudio for Performance Marketing: limited availability, email channel only.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO.
* Canonical name: Adobe CX Enterprise Coworker — variants: Coworker.
* Canonical name: Model Context Protocol — Acronym: MCP.
* Canonical name: Send-Time Optimization — Acronym: STO — variants: Send-Time optimization.
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Platform.
* Canonical name: Journey analyze skill — variants: Analyze skill, Journey Analyze Agent (link text on the page).
* Canonical name: Journey create skill — variants: Create skill, Journey Create Agent (link text on the page).
* Do not confuse: "Coworker" ≠ "AI Assistant". AI Assistant is being succeeded by Coworker; organizations are being transitioned on a rolling basis, and some organizations may retain access to AI Assistant until they are enabled for Coworker.
* Do not confuse: "Coworker skills" for journeys (Coworker) ≠ "Journey Agent" skills Analyze and Create (AI Assistant).
* Do not confuse: "Generate Content" (the generative AI feature) ≠ the "Generate Content" permission on the AI Assistant resource.

**FAQ:**

* **What is the difference between Coworker and AI Assistant?** Coworker is an evolution of AI Assistant: it keeps what AI Assistant's agents already do and adds the enterprise harness, skills, governance, and memory needed to complete the work end to end, not just answer questions.
* **Can the MCP server change my campaigns or journeys?** No. All MCP server operations are currently read-only.
* **What can I ask AI Assistant?** Product Knowledge questions about Journey Optimizer features and concepts, and Operational Insights (Beta) questions about your journeys, which are currently only available for Journeys and reflect data from your current sandbox.
* **Which permissions does Journey Agent need?** View Journeys, Manage Journeys, View Segments, Manage Segments, and View Journey Events, Data Sources and Actions (required for the Create skill).
* **Why does a rule or ranking formula not show the Optimize indicator?** The Optimize indicator appears when a simplification is found, and only rules and ranking formulas whose PQL expression is larger than 2 KB (UTF-8 encoded) are targeted for analysis.
* **Which channels does Generate Content support?** Generate Content is available for email, push notifications, mobile messages, and web experiences.

**Examples:**

* Product Knowledge prompt in AI Assistant: "How many live activities can I have in one sandbox?"
* Operational Insights prompt in AI Assistant: "Give me a list of all scheduled journeys"
* Journey analyze skill prompt: "Perform a fallout analysis for journey [Journey Name]"
* Journey create skill prompt: "Build a journey targeting my day hikers audience with three emails over two weeks, starting 12/20."
* Experimentation Agent prompt: "For my [Experiment Name], what treatment is leading?"

**Best practices:**

* Content generation: be specific and provide clear, detailed prompts for better results.
* Content generation: upload brand assets (PDFs, images, or ZIP files, max 50MB) to maintain brand consistency.
* Content generation: use brand-specific custom templates with up to 8-10 images.
* Content generation: rate outputs to help improve the AI models, and always review AI-generated content for accuracy before publishing.
* Send-Time Optimization: best for marketing campaigns and newsletters, promotional messages, educational content, and engagement campaigns; not recommended for time-sensitive operational messages (order confirmations, password resets), urgent notifications (flight delays, emergency alerts), or event-based messages with specific timing requirements.
* Auto-optimization: a good fit when offers change often, since the model retrains roughly every 6 hours.
* Personalized optimization: choose it when you need a different ranking per customer rather than one overall winner. Adobe recommends at least 1,000 impressions and 100 conversion events per offer per week (recommended).

**Personas:**

* **marketer:** Can open AI Assistant from the AI Assistant icon in the top bar, ask Product Knowledge and Operational Insights (Beta) questions, select Show sources, and rate responses. Can build journeys from natural language prompts with the Journey create skill, and run fallout, audience overlap and schedule conflict analyses with the Journey analyze skill. The page states that operational insights are currently only available for Journeys and reflect data from your current sandbox. Where: "AI Assistant and AI Agents".

**Onboarding:**

* **Level:** Beginner
* **First minimal step:** Select the AI Assistant icon in the top bar to open the assistant panel on the right side of your screen.
* **Success check:** The assistant panel opens on the right side of your screen.
* **Next:** To provide clear, detailed prompts for better results when generating content: [Learn prompt best practices](/help/using/content-management/ai-assistant-prompting-guide.md); To generate complete content experiences (text and images) in one flow for email, web, landing pages, and push: [Generate full content with AI](/help/using/content-management/generative-full-content.md)

+++

<!-- ai-section-version: 1 | source-hash: 413efd8c -->
