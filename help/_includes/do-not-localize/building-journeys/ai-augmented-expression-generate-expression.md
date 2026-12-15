---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to use AI in the Journey advanced expression editor to generate valid journey expressions from plain language prompts.

**Intents:**

* Generate a journey expression from a natural language description using AI
* Apply a generated expression directly into the advanced expression editor with the Apply button
* Use AI-based expression generation inside Optimize activities, Condition activities, and custom-date Wait activities
* Provide example prompts for event-based conditions and `dateTimeOnly` wait expressions
* Check audience membership using a natural language prompt, such as asking whether a profile is in the Gold Loyalty audience
* Troubleshoot failed generation by revising prompts to reference valid field names and data sources

**Glossary:**

* **Generate expressions with AI**: An AI-powered generative capability embedded in the Journey advanced expression editor that converts plain language prompts into valid journey expressions *(product-specific)*
* **Advanced expression editor**: The Journey Optimizer interface for writing complex expressions in conditions, Wait activities, and action parameter mapping *(product-specific)*
* **dateTimeOnly**: A date-time expression type without timezone, required for custom-date Wait activities *(product-specific)*
* **Optimize activity**: A journey activity that supports branching conditions configurable via the advanced expression editor *(product-specific)*

**Guardrails:**

* Generative AI guardrails and limitations from the main Generate Content documentation apply to this feature
* If the assistant references fields not present in your journey's data sources, it returns an error — revise the prompt to use available field names
* The exact generated expression syntax depends on the fields and activities configured in your specific journey

**Terminology:**

* Canonical name: Generate expressions with AI — Acronym: none — variants: AI expression generation, journey expression generator
* Synonyms: "Generate expressions with AI" = "AI expression generator"
* Do not confuse: Generate expressions with AI (AI-powered generator) ≠ Advanced expression editor (the manual code editor itself)

**FAQ:**

* **Q: Where is Generate expressions with AI available?** — It is available wherever the Journey advanced expression editor opens, including Condition activities, Optimize activities, and Wait activities with a custom date.
* **Q: What happens if AI cannot generate a valid expression?** — An error message appears; you should revise your prompt to use field names and data sources that exist in your journey configuration.
* **Q: How do I insert a generated expression into the editor?** — Click the **Apply** button in the assistant panel to insert it directly at the current cursor position in the advanced expression editor.
* **Q: Can Generate expressions with AI create `dateTimeOnly` expressions for Wait activities?** — Yes; for example prompting "30 days from now at 10 PM as date time only" generates the appropriate `dateTimeOnly` expression.
**Personas:**

* **marketer:** Can open the Advanced expression editor, for example from a branching condition, an Optimize activity, or a Wait activity with a custom date. Can describe the expression in plain language in the text field, select Generate, and review the result in the panel. Can select the Preview icon to review the output before applying, and select Apply to insert the generated expression into the advanced expression editor. Can use the copy control to copy the suggested expression text and paste it elsewhere. The page states that if the assistant cannot generate a valid expression, an error message appears. Can revise the prompt to use field names and data sources available in the journey configuration, then generate again. Where: "Generate an expression".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Open the Advanced expression editor in your journey, for example from a branching condition, an Optimize activity, or a Wait activity with a custom date.
* **Success check:** When the expression is ready, the result is available for review in the panel, and Apply inserts the generated expression into the advanced expression editor.
* **Previous:** Before using this capability, read the guardrails and limitations that apply to generative AI features in Journey Optimizer: [Guardrails and Limitations](/help/using/content-management/gs-generative.md)
* **Next:** For how to configure custom waits and the applicable limits: [Custom wait](/help/using/building-journeys/wait-activity.md); For an overview of the expression editor interface and supported syntax: [Work with the advanced expression editor](/help/using/building-journeys/expression/expressionadvanced.md)

+++
