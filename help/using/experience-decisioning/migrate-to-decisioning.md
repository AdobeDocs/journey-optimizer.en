---
title: Benefits of migrating to Decisioning
description: Learn about the benefits of migrating from Decision management to Decisioning
feature: Decisioning
topic: Integrations
role: User
level: Experienced
exl-id: aedd7845-3d8d-457a-a7f3-03897846b241
TQID: 'https://experienceleague.adobe.com/DQI-YSVEdN4ffTgnj-LG4U59-dbVxB-wnBOqjOiWoS4'
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: a4cb03e1-327e-499d-9de8-e0c0db8a63a2
    internal-label: Decision capabilities
  - id: a984631b-2bae-4860-9b15-69c41a799dcb
    internal-label: APIs and SDKs
  - id: d556b755-390a-43f0-be32-a08cf6236126
    internal-label: Configuration
subfeature_v2:
  - id: e23d48b5-7858-4d45-9c56-9e2b4be8500e
    internal-label: Business rules
  - id: a7a194a0-75e2-4913-8a83-14714fbf68e6
    internal-label: Decisioning API
  - id: eb547372-2a95-4d13-b0fd-f720c9895880
    internal-label: Edge Decisioning
role_v2:
  - id: b69b2659-1057-424e-8fc5-ed9e016dc554
    internal-label: User
level_v2:
  - id: d378ca77-2da1-4f39-ad92-1917fe974a38
    internal-label: Experienced
topic_v2:
  - id: aa2f3246-cb95-4b30-8899-fdf7d73550cc
    internal-label: Reporting
  - id: bcc5edb5-84c3-4940-9f84-ed88b6c16274
    internal-label: Experimentation
  - id: bce87dde-a4ab-44c9-8a18-ad66e4ddb377
    internal-label: Customer experience
  - id: c2be0313-b3ae-45e0-b454-d20bf54b23f2
    internal-label: Measurement
  - id: c7d04a2c-412a-4c9d-9d7a-4456eaa5adeb
    internal-label: Governance
  - id: cdd65e7e-8839-44a2-bc21-0e03623b5dd1
    internal-label: Optimization
  - id: e0eb8757-182f-49f3-94a4-1587d16f5094
    internal-label: Personalization
  - id: eb30f47f-d87a-400f-8f78-63ce7979ff56
    internal-label: Machine learning
  - id: f4e6943a-c91a-4134-a2c7-f4f20cfff2f0
    internal-label: Privacy
---
# Benefits of migrating to Decisioning {#migrate-to-decisioning}

>[!BEGINSHADEBOX]

**On this page:** Understand the capabilities and benefits Decisioning offers over Decision management, along with the available migration tooling, so you can decide whether to migrate.

>[!ENDSHADEBOX]

## What is Decisioning? {#what-is-decisioning}

Journey Optimizer Decisioning is an expansion of decisioning functionality. This new capability unifies key workflow concepts for streamlined authoring and management, introduces experimentation into decisioning, and shifts decisioning items into a schema-based approach for dynamic item rendering.

The next generation decisioning framework and feature set in Adobe Journey Optimizer allows brands to use available data, intelligence, and the context of a customer to determine the best experience for each customer to optimize business value. [Learn more](gs-experience-decisioning.md)

>[!AVAILABILITY]
>
>Decisioning requires the **Decisioning** add-on. Users need a Decisioning-related role, such as Decision managers, to access it. [Learn how to assign the Decision managers role](gs-experience-decisioning.md#prerequisites)

## Why migrate to Decisioning? {#why-migrate}

Decisioning offers significant capabilities and benefits over the legacy Decision management framework:

### AI and machine learning capabilities

* **Custom metrics**: Ability to use custom optimization metrics for AI models. This provides reporting interoperability with [Customer Journey Analytics](https://experienceleague.adobe.com/en/docs/analytics-platform/using/cja-overview/cja-overview){target="_blank"}, standardizes reporting across both platforms, and improves data consistency and reliability. The seamless integration provides a clearer view of performance metrics and adds new capabilities such as creating simple metrics, publishing audiences, asking ad-hoc questions using Insight Builder, and scheduling reports.

* **Lift measurement**: Ability to visualize explore vs exploit traffic in AI models. This enables marketers and data scientists to quantify how AI exploration improves long-term model performance and discoverability of new winning offers. Transparency into traffic allocation builds trust in AI decisions and empowers teams to optimize for both learning and performance over time. [Learn more](../reports/campaign-global-report-cja-code.md#conversion-rate)

* **AI formula builder**: Ability to apply AI model score outputs to existing formula capabilities. This empowers marketers to seamlessly combine AI outputs with deterministic rules and weights for more nuanced optimization strategies, increasing control and flexibility while still leveraging machine-learning intelligence. [Learn more](ranking/ranking-formulas.md)

### Experimentation

Ability to experiment on offers, aspects of a given offer, and/or ranking methods. This allows marketers to run controlled experiments on creative, eligibility, and ranking logic to identify high-performing variants, accelerating learning cycles and driving continuous optimization of the decisioning system.

### Enhanced reporting

Dashboard documenting performance of decision items and selection strategies against key elements of the engagement funnel. An intuitive, out-of-the-box decisioning dashboard quickly shows the value of campaign and journey performance for key KPIs across offer and content delivery, display and click engagement, fallback usage rates, and lift from AI and machine-learning ranking models. [Learn more](cja-reporting.md)

### Operational efficiency

* **Sandbox copy**: Ability to copy over objects between sandboxes (e.g., Dev to Prod). This simplifies deployment and testing workflows by enabling seamless migration of decision logic, offers, and configuration objects between environments, reducing setup time and minimizing human error. [Learn more](../configuration/copy-objects-to-sandbox.md)

* **Schema-based item catalog management**: Ability to define and manage decision items directly to schema-linked datasets, enabling dynamic updates and simplified governance. This streamlines catalog management by syncing decision items with underlying data sources, ensuring content accuracy, enabling faster updates, and supporting governance at scale. [Learn more](items.md)

* **Location-agnostic decisioning**: Ability to make decision logic reusable across placements/locations, decoupling decision selection from delivery. This promotes reusability and efficiency by allowing a single decision model to power multiple placements or surfaces (e.g., web, app, email), centralizing logic and accelerating cross-channel personalization efforts. [Learn more](placements.md)

* **Reusable content fragments**: Ability to define JSON or HTML content blocks (e.g., titles, headers, footers, CTAs) once and reference them within multiple offer objects. This streamlines content authoring and governance by allowing shared components to be centrally managed and automatically updated across offers. [Learn more](../content-management/fragments.md)

### No republishing required: activation-based updates {#activation-no-republishing}

Journey Optimizer Decisioning provides dynamic, activation-based decision management that removes the need to republish journeys or campaigns when decision logic changes. For details on how activation works, see [Decisioning activation and runtime behavior](activation-runtime-behavior.md).

The following table compares how legacy Decision management and Decisioning behave in campaigns and journeys.

| Aspect | Legacy Decision management | Decisioning |
|---|-------------------------------------|----------------------|
| **At publish time** | When using legacy Decision management in a campaign or journey, the decisioning package is **cached at publish time**.<br><br>The cached version includes: eligibility rules, ranking logic, offer collections, included offers. | Not applicable—no caching at publish time. Campaigns and journeys reference the **most recently activated** decisioning entities. Decisioning entities are not cached at publish time. |
| **Impact of post-publish changes** | Updates to rules, ranking, collections, or included offers are **not reflected** in the live execution. The campaign or journey must be **republished** to use updated decision logic.<br><br>This behavior applies to scheduled or recurring campaigns, triggered campaigns, and real-time journeys. | No republication required. Once a decisioning change is activated, it is automatically respected in all referencing campaigns and journeys.|
| **Result** | Decision logic and execution assets become tightly coupled at publish time. | The decisioning lifecycle is separate from the campaign and journey publishing lifecycle. |

Key benefits of Decisioning:

* **No republishing required**

    Decision updates do not require republishing campaigns or journeys, reducing operational overhead and minimizing deployment risk.

* **Real-time optimization**

    * Unitary journey actions evaluate the latest activated logic as each profile arrives.
    * Campaign executions use the most recently activated decisioning entities at runtime.
    * Updates can be activated and reflected in live executions without interruption.

* **Operational agility**

    Marketing teams can update decision rules, modify ranking methods, adjust collections, and add or remove decision items without coordinating campaign or journey republish cycles.

* **Reduced risk of outdated offers**

    Because campaigns and journeys do not cache decision logic:

    * There is less risk of delivering outdated offers.
    * Offer updates can be activated independently of execution artifacts.
    * Governance can focus on controlled activation rather than synchronized republishing.

* **Decoupled decisioning and execution**

    Journey Optimizer Decisioning separates the **decisioning lifecycle** from the **campaign and journey publishing lifecycle**.

    This enables:

    * Faster optimization cycles
    * Reduced operational dependency between teams
    * Cleaner governance boundaries

### Related optimization capabilities

Journey Optimizer also provides the following optimization capabilities. Each one has its own availability and its own documentation.

* **Channel optimization (Limited Availability)**: Add several outbound channels (Email, Push, and Mobile message) to one journey or campaign action. Journey Optimizer delivers through the best channel for each customer, using manual ranking, customer preference, or AI model-based ranking. [Learn more](../building-journeys/channel-optimization.md)

* **Content optimization**: Deliver the best-performing content with targeting, experimentation, or both, in campaigns and journeys. Creating targeting rules from the **[!UICONTROL Rules]** menu is in Limited Availability. [Learn more](../content-management/gs-message-optimization.md)

* **Journey path optimization**: Use the **[!UICONTROL Optimize]** activity to create journey paths based on experimentation, targeting rules, or conditions. Path experimentation and path targeting are in General Availability. [Learn more](../building-journeys/optimize.md)

* **Journey arbitration (Limited Availability)**: Rank journeys with formulas or AI models when a profile qualifies for more journeys than your caps allow. Ranking formulas and AI models require the **Decisioning** add-on. Learn more about [ranking journeys with formulas](../conflict-prioritization/journey-ranking-formulas.md) and [ranking journeys with AI models](../conflict-prioritization/journey-ai-models.md).

### Additional features

* **Policy enforcement**: Business user empowerment to use features like [Data Usage Labeling & Enforcement (DULE)](https://experienceleague.adobe.com/en/docs/experience-platform/data-governance/labels/overview){target="_blank"} and [Consent](../action/consent.md) within Decisioning, enabling privacy shield protection across the decisioning workflow. This ensures decisions automatically respect data usage policies and customer consent preferences. Consent policies are only available to organizations with the Adobe Healthcare Shield or Privacy and Security Shield add-on.

* **Native messaging channel support**: Integrated messaging and decisioning within a single framework across multiple channels: [Code-based experience](../code-based/get-started-code-based.md), [Web](../web/get-started-web.md), [Email](../email/get-started-email.md), [Mobile message](../mobile/get-started-mobile.md), [Push notifications](../push/get-started-push.md), [Custom channels](../custom-channel/get-started-custom-channel.md), and [Direct mail](../direct-mail/get-started-direct-mail.md). Intuitive UI support allows users to insert decisioning components directly in message authoring workflows.

* **Experience Platform dataset lookup (Limited Availability)**: Ability to upload and reference [Adobe Experience Platform datasets](https://experienceleague.adobe.com/en/docs/experience-platform/catalog/datasets/overview){target="_blank"} directly within offer selection rules, ranking, and personalized offer content. This expands flexibility for personalization and targeting by allowing decision logic to use dynamic external data sources. [Learn more](../data/lookup-aep-data.md)

* **Scalability & performance**: Architectural enhancement that moves decision computation from the hub to the edge, significantly reducing latency and improving throughput for high-traffic use cases.

## Example use cases {#use-cases}

| Use Case | Decision Management | Decisioning |
|----------|---------------------|-------------|
| **Multi-placement strategy** | Decision logic tied to a specific placement (e.g., web or email location) | A single strategy powers both homepage and mobile app |
| **Consistent offer attributes** | Each offer manages its own attributes manually; no schema-level consistency | A marketer defines "discountType" and "offerValue" once; every offer inherits these fields automatically |
| **Dynamic AI ranking** | Rankings rely solely on model output or static rules | A marketer can adjust weighting (e.g., 60% AI conversion score + 40% profit margin) to balance revenue and engagement goals |
| **A/B testing strategies** | No built-in experimentation support | A team can A/B test whether "AI + business rules" outperforms "priority-based ranking" |
| **Custom AI metrics** | Optimizes only against click propensity; no visibility into model exploration or lift | Retailer trains a "likelihood to purchase" model and monitors lift across new vs. known products |
| **Content reusability** | Each offer stores full content independently | Updating a header or CTA propagates automatically to hundreds of offers |
| **Integrated authoring** | Decisioning and messaging live in separate frameworks with limited integration | A marketer inserts personalized offers into an email without leaving the message editor |
| **Privacy compliance** | Requires manual coordination with engineering and data teams for enforcement | A marketer builds an offer rule knowing that consent preferences automatically exclude certain profiles |
| **Real-time inventory** | Static data; limited flexibility to use external or contextual datasets | Use a product inventory dataset to suppress offers for out-of-stock items in real time |
| **Scale performance** | Decisions made in the hub with higher latency | Real-time personalization for millions of incoming requests under 100ms response time |

## Migration tooling {#migration-tooling}

A comprehensive set of **Migration Tooling APIs** is available to migrate Decision management entities to Decisioning. These APIs enable seamless migration between sandboxes with automated dependency resolution and rollback capabilities.

The Migration Tooling APIs allow you to:

* **Analyze dependencies** between source and target sandboxes
* **Migrate at different scopes** - sandbox, offer, or decision level
* **Rollback migrations** if issues are discovered

For complete API documentation, including authentication, endpoints, request/response examples, and step-by-step workflows, refer to [this page](decisioning-migration-api.md).

## Related topics {#related-topics}

* [Get started with Decisioning](gs-experience-decisioning.md)
* [Decisioning activation and runtime behavior](activation-runtime-behavior.md)
* [Decisioning guardrails and limitations](decisioning-guardrails.md)
* [Decisioning FAQ](decisioning-faq.md)

{{$include /help/_includes/do-not-localize/experience-decisioning/ai-augmented-migrate-to-decisioning.md}}
