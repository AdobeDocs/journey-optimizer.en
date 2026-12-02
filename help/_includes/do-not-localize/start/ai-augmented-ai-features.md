---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page gives an overview of the AI and machine learning features across Adobe Journey Optimizer: Coworker skills, the MCP server, AI Assistant and its AI Agents, AI-powered content generation, and AI-related capabilities such as Formula optimization, Send-Time Optimization and AI models for decisioning.

**Intents:**

* Find the Coworker skills that Journey Optimizer provides for Journeys, Loyalty, Content Management, Decisioning, Channels, and Orchestrated campaigns.
* Query campaigns, journeys, offers, and channel configurations with plain-language prompts from MCP-compatible AI applications like Claude Web, Claude Desktop, and Cursor, using the Journey Optimizer MCP server.
* Open AI Assistant from the AI Assistant icon in the top bar to ask Product Knowledge questions and get Operational Insights (Beta) about your journeys.
* Use the Journey Agent skills in AI Assistant to analyze existing journeys (journey fallout analysis, audience overlap detection, schedule conflict detection, operational insights) or to create journeys from natural language prompts, and use the Experimentation Agent for performance analysis, insights generation, opportunities discovery, content analysis and recommendation generation on experiments.
* Use Generate Content to generate full content (text and images in one flow for email, web, landing pages, and push), text based on your brand voice and objectives, images with Adobe Firefly, content variations for A/B testing, and personalization expressions.
* Explore the AI-related capabilities across Journey Optimizer: Formula optimization, Content experimentation, Send-Time Optimization, Image to HTML, GenStudio for Performance Marketing, Brand alignment, and AI models for decisioning.

**Glossary:**

* **Coworker** *(product-specific)*: Adobe's conversational experience that integrates with your business applications, automating customer experience and marketing workflows across your Adobe applications. You describe a business goal in natural language, and Coworker plans, executes, and validates the work. Coworker is an evolution of AI Assistant: it keeps everything AI Assistant's agents already do (product knowledge, operational and data insights) while adding the enterprise harness, skills, governance, and memory needed to complete the work end to end. Organizations are being transitioned from AI Assistant to Coworker on a rolling basis, and some organizations may retain access to AI Assistant until they are enabled for Coworker.
* **AI Assistant** *(product-specific)*: The in-product conversational guide to Adobe Journey Optimizer, powered by generative AI and specialized agents for journey optimization and experimentation. AI Assistant is being succeeded by Coworker.
* **Product Knowledge** *(product-specific)*: The AI Assistant capability to answer questions about Adobe Journey Optimizer features and concepts.
* **Operational Insights (Beta)** *(product-specific)*: The AI Assistant capability that gives real-time information about your journeys.
* **Journey Agent** *(product-specific)*: An AI Agent that includes two skills in AI Assistant, Analyze and Create, to optimize existing journeys or build new ones from natural language prompts.
* **Experimentation Agent** *(product-specific)*: An AI Agent that modernizes how you run and manage digital experiments across websites, emails, push messages, and applications.
* **Audience Agent** *(product-specific)*: An AI Agent for conversational audience exploration and management across Adobe Experience Platform, including duplicate detection and size tracking.
* **Agent Orchestrator** *(product-specific)*: Coordinates multiple specialized agents to solve complex, multi-step marketing challenges. The orchestrator automatically determines which agents to involve and sequences their work.
* **Generate Content** *(product-specific)*: Generative AI to create and personalize content, available for email, push notifications, mobile messages, and web experiences, to help you generate subject lines, body text, images, and complete message variations.
* **Formula optimization** *(product-specific)*: Adobe Journey Optimizer can automatically analyze Decisioning rules and ranking formulas expressed in PQL syntax, and suggest simplifications that preserve the original logic. When a simplification is found, a red Optimize indicator appears next to the rule or formula, opening a side-by-side comparison of the original and AI-suggested expressions, with a downloadable analysis (TSV) showing how each simulated profile is evaluated against both versions. You can replace the original PQL with the optimized version directly from the Optimize window.
* **Experiment Accelerator** *(product-specific)*: Helps you run experiments faster with AI-driven insights and recommendations, identifying winning content variations more quickly.
* **Send-Time Optimization** *(product-specific)*: Analyzes historical engagement data (opens and clicks) to predict when each customer is most likely to engage with your messages. The system automatically schedules delivery within your specified time window.
* **Image to HTML** *(product-specific)*: Transforms static image designs (JPEG, PNG) into editable HTML email templates using AI-powered conversion technology.
* **GenStudio for Performance Marketing** *(product-specific)*: Adobe GenStudio for Performance Marketing, which you integrate with to create AI-powered email content and import templates into Journey Optimizer for orchestration. You export Journey Optimizer templates to GenStudio, generate variations with AI, and bring them back for deployment.
* **Brand alignment** *(product-specific)*: AI-powered scoring that evaluates how well your content aligns with your brand guidelines, measuring tone, voice, and messaging consistency.
* **AI models for decisioning** *(product-specific)*: Intelligent ranking models that rank offers by conversion rate (conversions ÷ impressions), automatically showing each customer the offer most likely to convert.
* **Auto-optimization** *(product-specific)*: A model type that learns from the overall, non-personalized performance of your offers to automatically improve conversion over time. The model retrains roughly every 6 hours, which makes it a good fit when offers change often.
* **Personalized optimization** *(product-specific)*: A model type that uses customer profile attributes, behavior, and audience membership to predict the best offer for each individual, for when you need a different ranking per customer rather than one overall winner.

**Guardrails:**

* All operations of the Journey Optimizer MCP server are currently read-only.
* Operational insights in AI Assistant are currently only available for Journeys and reflect data from your current sandbox.
* Formula optimization: only rules and ranking formulas whose PQL expression is larger than 2 KB (UTF-8 encoded) are targeted for analysis. Smaller expressions are not analyzed.
* The GenStudio for Performance Marketing integration has limited availability and is for the email channel only.
* Brand assets uploaded for AI content generation (PDFs, images, or ZIP files): max 50MB.
* Auto-optimization minimum data requirements: at least 2 offers with 100+ display events and 5+ click events each within the last 14 days. Offers below this threshold are treated as new and only served through exploration traffic.
* Personalized optimization uses a rolling 30-day window.
* Personalized optimization: at least 1,000 impressions and 100 conversion events per offer per week (recommended).
* Personalized optimization: offers with fewer than 1,000 impressions or 50 conversions do not get a model trained for them (default).
* Personalized optimization: up to 5 audiences can be selected to train a single model.

**Prerequisites and permissions:**

* Administrators control who can use Coworker, and Coworker respects your Journey Optimizer permissions.
* You must agree to the Adobe Experience Cloud Generative AI User Guidelines before using AI Assistant.
* Journey Agent, View Journeys permission: to view insights into journeys directly in AI Assistant.
* Journey Agent, Manage Journeys permission: to create new journeys directly in AI Assistant.
* Journey Agent, View Segments permission: to view insights into audiences and search existing audiences.
* Journey Agent, Manage Segments permission: to create new audiences directly in AI Assistant.
* Journey Agent, View Journey Events, Data Sources and Actions permission: required for the Create skill to search journey events and custom actions.
* Experimentation Agent, View Experiments permission: to view insights into experiments in AI Assistant.
* Experimentation Agent, Manage Experiment Metadata permission: to create new experiments in AI Assistant.
* The Experimentation Agent is available with the Journey Optimizer Experimentation Accelerator license.
* Formula optimization uses the same generative AI access controls as Generate Content: users must be granted the Generate Content permission on the AI Assistant resource.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Experience Platform
* Canonical name: Model Context Protocol — Acronym: MCP — variants: Model Context Protocol (MCP)
* Canonical name: Send-Time Optimization — Acronym: STO — variants: Send-Time optimization
* Canonical name: Coworker — variants: Adobe CX Enterprise Coworker
* Canonical name: Journey analyze skill — variants: Analyze skill, Journey Analyze Agent
* Canonical name: Journey create skill — variants: Create skill, Journey Create Agent

**FAQ:**

* **Is AI Assistant being succeeded by Coworker?** Yes. AI Assistant is being succeeded by Coworker. Organizations are being transitioned from AI Assistant to Coworker on a rolling basis, and some organizations may retain access to AI Assistant until they are enabled for Coworker.
* **Who controls who can use Coworker?** Administrators control who can use Coworker, and Coworker respects your Journey Optimizer permissions.
* **Can the MCP server change data in Journey Optimizer?** All operations of the MCP server are currently read-only.
* **What data do Operational insights reflect?** Operational insights are currently only available for Journeys and reflect data from your current sandbox.
* **How do I access the documentation related to an AI Assistant response?** Select Show sources. You can also use thumbs up/down to rate the response quality.
* **Where can I use Generate Content for personalization expressions?** From the Personalization Editor or from the Email Designer toolbar (Add expression), to generate new expressions, explain existing code, or fix issues.
* **Which rules and ranking formulas does Formula optimization analyze?** Only rules and ranking formulas whose PQL expression is larger than 2 KB (UTF-8 encoded).

**Examples:**

* Product Knowledge questions in AI Assistant: "How do I set up a campaign in Adobe Journey Optimizer?", "How do I create a custom action to use in journeys?", "How many live activities can I have in one sandbox?"
* Operational Insights (Beta) questions in AI Assistant: "How many live journeys do I have?", "Give me a list of all scheduled journeys", "How many journeys have been created in the last 7 days?"
* Journey analyze skill prompts: "Perform a fallout analysis for journey [Journey Name]", "Are there any scheduling conflicts for journey [Journey Name]?", "Show me audience overlap conflicts for journey [Journey Name]", "Which audiences are used in more than 5 journeys?"
* Journey create skill prompts: "Create a journey that starts when a customer makes a purchase online and sends a thank you push notification.", "Build a journey targeting my day hikers audience with three emails over two weeks, starting 12/20."
* Experimentation Agent prompts: "What experiments are running for [Campaign Name]?", "For my [Experiment Name], what treatment is leading?", "What do you recommend I do next after this experiment?"

**Best practices:**

* AI content generation: be specific and provide clear, detailed prompts for better results.
* AI content generation: upload brand assets to maintain brand consistency.
* AI content generation: use custom templates, leveraging brand-specific templates with up to 8-10 images.
* AI content generation: rate outputs to help improve the AI models.
* AI content generation: always review AI-generated content for accuracy before publishing.
* Send-Time Optimization is best for marketing campaigns and newsletters, promotional messages, educational content, and engagement campaigns.
* Send-Time Optimization is not recommended for time-sensitive operational messages (order confirmations, password resets), urgent notifications (flight delays, emergency alerts), and event-based messages with specific timing requirements.

**Related pages:**

* For all Coworker skills for journeys: [See all Coworker skills for journeys](/help/using/building-journeys/journeys-coworker-skills.md)
* For all Coworker skills for loyalty: [See all Coworker skills for loyalty](/help/using/loyalty-challenges/loyalty-coworker-skills.md)
* For all Coworker content management tools: [See all Coworker content management tools](/help/using/content-management/content-management-coworker-skills.md)
* For all Coworker skills for Decisioning: [See all Coworker skills for Decisioning](/help/using/experience-decisioning/experience-decisioning-coworker-skills.md)
* For all Coworker skills for channels: [See all Coworker skills for channels](/help/using/channels/channels-coworker-skills.md)
* For all Coworker skills for Orchestrated campaigns: [See all Coworker skills for Orchestrated campaigns](/help/using/orchestrated/orchestrated-campaigns-coworker-skills.md)
* To query campaigns, journeys, and offers from Claude Web, Claude Desktop, or Cursor: [Work with MCP clients](/help/using/integrations/ajo-mcp.md)
* For the channels where Generate Content is available: [email (email/get-started-email.md), push notifications (push/get-started-push.md), mobile messages (mobile/get-started-mobile.md), web](/help/using/web/get-started-web.md)
* To generate complete content experiences (text and images) in one flow: [Generate full content with AI](/help/using/content-management/generative-full-content.md)
* To create copy based on your brand voice and objectives: [Generate text with AI](/help/using/content-management/generative-text.md)
* To generate custom images using Adobe Firefly: [Generate images with AI](/help/using/content-management/generative-image.md)
* To produce multiple variations for A/B testing: [Content experiment with AI](/help/using/content-management/generative-experimentation.md)
* To generate, explain or fix personalization expressions: [Generate content for personalization expressions](/help/using/content-management/generative-personalization-expressions.md)
* To ensure generated content matches your brand guidelines: [Evaluate brand alignment](/help/using/content-management/brands-score.md)
* To leverage your existing email templates: [Work with content templates](/help/using/content-management/content-templates.md)
* For prompt best practices: [Learn prompt best practices](/help/using/content-management/ai-assistant-prompting-guide.md)
* For AI content generation: [Learn more about AI content generation](/help/using/content-management/gs-generative.md)
* For Decisioning rules and their optimization: [Decisioning rules, Optimize Decisioning rules](/help/using/experience-decisioning/rules.md)
* For ranking formulas and their optimization: [ranking formulas, Optimize ranking formulas](/help/using/experience-decisioning/ranking/ranking-formulas.md)
* For Experiment Accelerator: [Learn more about Experiment Accelerator](/help/using/content-management/experiment-accelerator-gs.md)
* For Send-Time Optimization: [Learn more about Send-Time Optimization](/help/using/building-journeys/send-time-optimization.md)
* For Image to HTML: [Learn more about Image to HTML](/help/using/content-management/image-to-html.md)
* For the GenStudio for Performance Marketing integration: [Learn more about GenStudio](/help/using/integrations/genstudio.md)
* For AI models for decisioning: [Learn more about AI models for decisioning](/help/using/experience-decisioning/ranking/ai-models.md)
* To create AI ranking models: [Create AI ranking models](/help/using/experience-decisioning/ranking/create-ai-models.md)

**Personas:**

* **marketer:** Can open AI Assistant from the AI Assistant icon in the top bar and ask questions about Adobe Journey Optimizer features and concepts. Can use the Journey create skill in AI Assistant to build journeys from natural language prompts. Can use the Journey analyze skill for journey fallout analysis, audience overlap detection, and schedule conflict detection. Can use Generate Content to generate subject lines, body text, images, and complete message variations for email, push notifications, mobile messages, and web experiences. The page states that operational insights are currently only available for Journeys and reflect data from your current sandbox. Where: "AI Assistant and AI Agents".

**Onboarding:**

* **Level:** Beginner
* **First minimal step:** Select the AI Assistant icon in the top bar to open the assistant panel on the right side of your screen.
* **Success check:** The assistant panel opens on the right side of your screen.

+++

<!-- ai-section-version: 1 | source-hash: 08b35b07 -->
