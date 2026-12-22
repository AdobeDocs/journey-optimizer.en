---
title: Conflict management & prioritization
description: Learn how to leverage Journey Optimizer conflict & prioritization tools.
role: User
level: Beginner
exl-id: 9dc0cd89-d29a-42d2-a73f-d95f9c39c86e
TQID: 'https://experienceleague.adobe.com/vx-CmsYwj7QyN2sVMrpJ9VUNDgnXq8qt1nT9lHOFV3s'
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: fd59660e-de8a-4bfb-85dc-7fa546030c49
    internal-label: Conflict & prioritization
  - id: d556b755-390a-43f0-be32-a08cf6236126
    internal-label: Configuration
  - id: bb359667-ec7d-4d4b-8663-5850fc219d32
    internal-label: Administration
subfeature_v2:
  - id: e23d48b5-7858-4d45-9c56-9e2b4be8500e
    internal-label: Business rules
  - id: f3fe4813-f254-4f8f-99cc-24bd67f119e1
    internal-label: Rules set configuration
  - id: e30b0a1a-b594-47b8-af94-1e3a2be6df11
    internal-label: Get started
role_v2:
  - id: b69b2659-1057-424e-8fc5-ed9e016dc554
    internal-label: User
level_v2:
  - id: e8ccd51f-da0d-4e3b-939b-e30d5ebb1ea5
    internal-label: Beginner
topic_v2:
  - id: bce87dde-a4ab-44c9-8a18-ad66e4ddb377
    internal-label: Customer experience
  - id: c7d04a2c-412a-4c9d-9d7a-4456eaa5adeb
    internal-label: Governance
---
# Conflict management & prioritization {#conflict-prioritization}

>[!BEGINSHADEBOX]

**On this page:** Discover how conflict detection, priority scores, and rule sets work together so you can avoid overlapping communications and control how often customers are messaged.

>[!ENDSHADEBOX]

In Journey Optimizer, managing the volume and timing of campaigns and journeys is essential to avoid overwhelming customers with too many interactions. Conflict management and prioritization tools help you deliver thoughtful, well-timed communications—preventing customer fatigue and ensuring the right messages reach your audience. By using conflict detection, priority scores, and rule sets, you can streamline campaigns and journeys to avoid overlaps and balance frequency across channels.

These tools are available for campaigns and for unitary, Audience Qualification, and Read audience journeys. Whether you are setting limits on how often messages are sent or deciding which campaigns take precedence, these features work together to simplify decision-making and optimize your marketing strategy.

## Where to start {#where-to-start}

| Your goal | Tool | Action |
|-----------|------|--------|
| See if journeys or campaigns overlap (timeline, audience, channel) | **Conflict detection** | [Identify potential conflicts](conflicts.md) |
| Decide which message wins when a profile qualifies for several | **Priority scores** | [Assign priority scores](priority-scores.md) |
| Limit how often or how many messages a profile receives | **Rule sets** (frequency capping, journey capping, quiet hours) | [Set message & journey capping rules](../../rp_landing_pages/capping-rules-landing-page.md) |

**Typical flow:** Use conflict detection to spot overlaps, then apply priority scores and rule sets to control which messages are sent and how often.

## Conflict management & prioritization tools {#tools}

### Conflict detection tool

With the **conflict detection tool**, you can identify potential overlaps in journeys and campaigns. This is crucial as too many simultaneous communications can lead to customer fatigue. Journey Optimizer allows you to monitor elements such as timelines, audience overlap, and channel configurations. By identifying conflicts early, you can refine your campaigns to avoid bombarding customers with multiple messages at the same time.

[Learn how to detect potential conflicts in journeys & campaigns](conflicts.md)

### Priority scores

**Priority scores** help you control which campaigns or journeys take precedence when a customer qualifies for multiple communications. This is especially useful for inbound channels such as web and mobile, where only one campaign can be shown at any given time. By assigning a priority score to each journey or campaign, you can ensure that the most important message is delivered first.

[Learn how to assign priority scores to journeys & campaigns](priority-scores.md)

### Rule sets

Rule sets allow you to **group together multiple rules** and apply them to the journeys and campaigns of your choice. This provides improved granularity to limit how often and how many journeys a customer can enter within a certain time frame, or to control how often users receive messages depending on the type of communication.

* **Journey capping & arbitration** – Limit how often and how many journeys a customer can enter within a certain time frame. You can cap the number of journey entries for a profile or limit the number of journeys a customer can be enrolled in at the same time. Use arbitration settings to decide which journey a customer should enter if they qualify for multiple journeys, using priority scores to determine the best fit. [Learn how to work with journey capping & arbitration](journey-capping.md)

* **Frequency capping by channel and communication type** – Set frequency capping by communication type (e.g., Sales, Promotional) to prevent overloading customers with similar messages. Control frequency across multiple channels, automatically excluding over-solicited profiles. [Learn how to set frequency capping by channel and communication type](channel-capping.md)

* **Quiet hours** – Define time-based exclusions so no messages are sent during specific periods (Email, Mobile message, Push, WhatsApp, custom channels). [Learn how to set quiet hours](quiet-hours.md)

[Learn how to work with rule sets](rule-sets.md)

## Guardrails & limitations {#guardrails}

* **Campaigns & priority scores** - In campaigns, priority score is available for the **web**, **in-app**, and **code-based** inbound channels only.

* **Profile counter update latency** - It can take up to 10 minutes after a customer has entered a journey for the profile counter value to be updated. If a profile enters two journeys within a short window, the second journey may not correctly recognize that the frequency cap has already been reached, potentially allowing the profile to enter both journeys.

* **Namespaces and capping** - Capping is supported for all identity namespaces, regardless of the namespace priority defined in the sandbox. Capping is applied independently per namespace: counters for one namespace are tracked separately and do not affect capping for any other namespace.

* **Simultaneous activations in audience qualification journeys** - When multiple audience qualification journeys are activated by the same audience qualification event, counts for entry capping will not be accurate. If counts are below the cap, the journey will continue to arbitrate, but it will not be able to get the most up-to-date counts with simultaneous activations.

## Additional resources

* **[Identify potential conflicts](conflicts.md)** - Learn how to detect and resolve conflicts between overlapping campaigns and journeys.
* **[Assign priority scores](priority-scores.md)** - Understand how to assign and use priority scores to control message delivery precedence.
* **[Work with rule sets](rule-sets.md)** - Learn how to build and apply rule sets for conflict management and message governance.
* **[Journey capping & arbitration](journey-capping.md)** - Set up journey-level capping rules and arbitration.
* **[Frequency capping by channel](channel-capping.md)** - Set channel-level frequency caps to prevent over-messaging.
* **[Set quiet hours](quiet-hours.md)** - Define time-based exclusions for message delivery.
* **[Rank journeys using formulas](journey-ranking-formulas.md) and [AI models](journey-ai-models.md)** - Learn how to build formulas and AI models to rank journeys when caps apply.
* **[Conflict management tutorials](https://experienceleague.adobe.com/en/docs/journey-optimizer-learn/tutorials/conflict-management/identify-potential-conflicts){target="_blank"}** - Step-by-step video tutorials.
* **[Journey Optimizer use cases](../building-journeys/jo-use-cases.md)** - Browse practical patterns, including frequency capping and journey suppression logic.

{{$include /help/_includes/do-not-localize/conflict-prioritization/ai-augmented-gs-conflict-prioritization.md}}
