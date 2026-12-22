---
solution: Journey Optimizer
product: journey optimizer
title: Coworker for journeys
description: Discover the CX Enterprise Coworker skills available for building, generating content for, and analyzing journeys in Adobe Journey Optimizer, with in-depth guidance and sample prompts.
feature: Overview
topic: Artificial Intelligence
role: User
level: Beginner
mini-toc-levels: 1
exl-id: 932218c2-64c1-466e-afc4-120b6d8fe37f
feature_v2:
  - id: baecb07f-ce89-4ebb-9cd9-0f7c053f944f
    internal-label: Journey management
subfeature_v2:
  - id: b15c7c2e-788c-4eb7-86a8-390565b0d2c9
    internal-label: Journey design
---

# Coworker for journeys {#journeys-coworker-skills}

>[!BEGINSHADEBOX]

**On this page:** See what Coworker can do for your journeys, with prompts to try for each skill.

>[!ENDSHADEBOX]

Describe the journey you want in plain language: Coworker builds it, writes its messages, and tests every path. Once the journey is live, Coworker shows you where profiles drop off, why, and what to fix. New to Coworker? Start with [Use Coworker in Journey Optimizer](../start/coworker.md).

| Skill | What it does |
| --- | --- |
| [Journey Create](#journey-create) | Builds a journey from a description or a flowchart image. |
| [Channel Content Create](#channel-content-create) | Writes the email, push, and mobile messages of your journey. |
| [Journey Simulation](#journey-simulation) | Tests every path of a journey with simulated profiles. |
| [Journey tools](#journey-tools) | Compares two versions of a journey. |
| [Journey Analyze](#journey-analyze) | Finds drop-offs, overlaps, errors, and anomalies, and recommends fixes. |
| [Trace Journey Profile](#trace-journey-profile) | Follows profiles step by step through a published journey. |
| [Journey Execution Timeline](#journey-execution-timeline) | Times each stage of a Read Audience journey batch. |

## Journey Create {#journey-create}

Describe your journey in a prompt, or upload a flowchart image, and Coworker builds it for you: the event or audience that starts it, its conditions, its waits, and its messages.

| You want to | Ask Coworker |
| --- | --- |
| Start a journey from an event | *Create a journey triggered when the game score reaches 50. Send a Mobile message to loyalty reward members saying that they are eligible for a free slice of pizza from the partner sponsor.* |
| Target an audience | *Build a loyalty appreciation journey for SUV owners, including a thank you push notification with a free carwash offer and a follow-up push notification reminder if the first notification is not interacted with within 1 day.* |
| React to a business event | *Create a journey that sends a message when a product is back in stock for a selected audience.* |
| Welcome profiles who join an audience | *Create a welcome journey for profiles as they enter the New Customers audience.* |
| Add branches | *Branch this journey based on each customer's loyalty tier.* |
| Start from an image | *Create a journey from this uploaded journey flowchart image.* |

>[!BEGINSHADEBOX]

**Good to know:**

* **Permissions**: to use every Journey Create feature, you need **Manage Journeys** to create journeys, **View Journey Events, Data Sources and Actions** so that Coworker can search journey events and custom actions, **View Segments** so that Coworker can search audiences, and **Manage Segments** to create audiences.
* **Tips**: give the channels, the conditions of each branch, the wait times, and the start date. To use a custom action, give its exact name, for example: *When a user enters my store location send a welcome message using custom action ExternalPush. Wait 2 days and then send a follow up message using custom action ExternalEmail with a survey on their visit.* Then check the expressions that Coworker creates, to make sure that the right fields and values are used.
* **Currently not supported**: advanced journey analytics, cross-journey orchestration, A/B testing configuration, InAudience expression generation, dataset lookup nodes, wave sending settings, schedule recurrence options, namespace selection for audiences, custom action field mapping, and complex data transformations.
* For the manual steps, see [Unitary events](../event/about-events.md#unitary-events), [Read Audience activity](read-audience.md#about-segment-trigger-activity), [Business events](../event/about-events.md#business-events), [Audience qualification events](audience-qualification-events.md#about-segment-qualification), and [Conditions](conditions.md).

>[!ENDSHADEBOX]

### How-to videos {#journey-create-videos}

Learn how Coworker builds a cross-channel journey from a prompt, creates email and SMS content, simulates its branching paths, and analyzes diagnostics in this video.

>[!VIDEO](https://video.tv.adobe.com/v/3504706?quality=12)

More videos: [turn a plain-language description into a journey](https://video.tv.adobe.com/v/3496867?quality=12){target="_blank"} and [turn a flowchart image into a ready-to-edit journey](https://video.tv.adobe.com/v/3504865?quality=12){target="_blank"}.

## Channel Content Create {#channel-content-create}

>[!AVAILABILITY]
>
>This feature is available for all customers in Limited Availability. Contact your Adobe representative to gain access.

Ask Coworker to write the messages of your journey, for one channel or several at once, and to refine them until they sound right. You can start from a template, and open the result in Content Designer to finish the design yourself.

| You want to | Ask Coworker |
| --- | --- |
| Write a message | *Generate email content for my welcome journey. Create a welcome email for new customers with a friendly tone and include a 10% discount offer.* |
| Start from a template | *Show me available email templates for my seasonal campaign journey.* |
| Write for several channels at once | *Generate coordinated email, push, and mobile content for my event-triggered journey.* |
| Finish the design yourself | *Open the email content in Content Designer so I can customize the design.* |
| Change the tone or a detail | *Regenerate the push notification content with a more casual tone.* |
| See the channels of a journey | *Show me the channels used in my Welcome journey.* |

>[!BEGINSHADEBOX]

**Good to know:**

* Say which channel the content is for (email, push, or mobile message), and give the tone you want (friendly, formal, casual, or urgent), the target audience, and the key messages.
* Use the **Regenerate** action to refine the content until it meets your requirements.
* For the manual steps, see [Get started with Generate Content](../content-management/gs-generative.md), [Use content templates](../content-management/use-content-templates.md), [Get started with email design](../email/get-started-email-design.md), and [Refine and finalize](../content-management/generative-full-content.md#refine-finalize).

>[!ENDSHADEBOX]

## Journey Simulation {#journey-simulation}

Check a journey's logic before it goes live. Coworker generates the simulated profiles and events needed to test each path, runs a quick simulation, and shows you the status, the simulated users, the logs, and the results, step by step and branch by branch.

| You want to | Ask Coworker |
| --- | --- |
| Run a quick simulation | *Simulate my onboarding journey* |
| Get a summary of a run | *Can you summarise this simulation run?* |
| See the results | *What are the results of this simulation* |

>[!BEGINSHADEBOX]

**Good to know:**

* This skill runs a Quick Simulation: a fast, automated check of a journey's logic. It does not fully replace the manual simulation experience. For granular control over simulated users and scenarios, use the [manual simulation experience in Journey Optimizer](simulate-journey-gs.md).
* In this Quick Simulation experience, you cannot choose an existing saved simulated user for a run, edit a simulated user before rerunning a simulation, create, browse, update, or delete persistent simulated users through chat, or target a specific path or custom test case.
* For the manual steps, see [Quick simulation](simulate-journey.md#quick-simulation) and [View results](simulate-journey.md#viewing-results).

>[!ENDSHADEBOX]

### How-to video {#journey-simulation-videos}

Learn how to simulate a journey in Coworker with automatically generated test profiles and events in this video.

>[!VIDEO](https://video.tv.adobe.com/v/3507004?quality=12)

## Journey tools {#journey-tools}

Compare any two versions of a journey in Coworker Chat. Coworker lists the nodes that were added, removed, modified, or moved, with field-level details, the changed connections, the journey-level property changes, and roll-up counts. [Learn more about journey versions](publish-journey.md#journey-versions)

| You want to | Ask Coworker |
| --- | --- |
| Compare two versions | *What changed between version 1.0 and 2.0 of the 'Welcome Series' journey?* |
| Check one change | *Has the wait duration of my wait activity changed between the last two journey versions?* |

### How-to video {#journey-tools-videos}

Learn how to use Coworker to compare two versions of a journey and review the changes to activities, branches, and journey properties in this video.

>[!VIDEO](https://video.tv.adobe.com/v/3507163?quality=12)

## Journey Analyze {#journey-analyze}

Ask how your journeys are doing. Coworker finds where profiles drop off, which audiences and schedules overlap, why custom actions fail, and whether a sudden change is a real anomaly, then explains what it found and recommends what to fix.

| You want to | Ask Coworker |
| --- | --- |
| Find where profiles drop off | *Show where users are dropping off in journey Fourth of July Campaign.* |
| Spot audiences used too often | *Which audiences are used in more than X journeys?* |
| Detect schedule conflicts | *Is journey [Journey Name] running in conflict with any other journey?* |
| Get operational insights | *How many live journeys do I have?* |
| Fix failing custom actions | *Why are custom actions failing in journey [Journey Name]?* |
| Investigate an anomaly | *Why did entries drop for my Welcome journey yesterday?* |
| Improve a journey's performance | *What should I change to improve the performance of journey [Journey Name]?* |
| Clean up your journeys | *Show me stale draft journeys.* |

>[!BEGINSHADEBOX]

**Good to know:**

* **Permissions**: these skills are available for all customers who have access to Coworker. To use all their features, you need **View Journeys** to view journey insights, **Manage Journeys** to create journeys, **View Segments** to view audience insights, and **Manage Segments** to create audiences.
* **Anomalies**: Coworker compares a journey's entry, exit, and message-send counts with historical baselines, confirms a flagged change with a deterministic statistical check, and runs bounded, read-only diagnostics on journey execution data to find the likely root cause. It shows what each check looked for and found, with its recommendation.
* **Journey hygiene**: Coworker looks for journeys with missing or generic names, draft journeys more than 30 days old that were never published or modified, live journeys more than 90 days old, journeys with 50 or more nodes, closed journeys more than 90 days old, and similar action and event names.
* **Tips**: be specific. Instead of *What are my journeys?*, ask *List all journeys created in the last month.* Combine these insights with the Audience and Data Insights capabilities for a complete view of journey performance.
* To check this yourself in Journey Optimizer, see [Journey report](../reports/journey-global-report-cja.md#journey-canvas), [View identified conflicts](../conflict-prioritization/conflicts.md#view), [Filter your journeys](journey-ui.md#journey-filter), [Monitor your custom actions](../action/reporting.md), and [Available alerts](../reports/alerts.md#available-alerts).

>[!ENDSHADEBOX]

### Let Coworker start the analysis {#journey-analyze-alerts}

>[!AVAILABILITY]
>
>AI Recommendations is available in Limited Availability for a set of organizations. Contact your Adobe representative to request access.

Coworker can also investigate anomalies and custom action errors without a prompt. When the **Journey Anomaly Detected** or **Custom action error rate exceeded** alert is triggered, an **[!UICONTROL AI Recommendations]** card appears on the Journey Optimizer home page. Select the card to open Coworker with the analysis and the recommended next steps already prepared, then continue the conversation to explore the findings. [Learn more about AI Recommendations](../start/user-interface.md#cx-enterprise-coworker)

## Trace Journey Profile {#trace-journey-profile}

See how profiles moved through a published journey: how many reached each node and which branch they took, which profiles errored and why, or the full path of a single profile, with the value checked at each condition.

| You want to | Ask Coworker |
| --- | --- |
| Count profiles at each step | *How many profiles reached each step of [Journey Name] this week?* |
| See how profiles split at a node | *How many profiles entered the 'Loyalty Tier Check' node in [Journey Name] and how did they split?* |
| Find the profiles that errored | *Which profiles errored in [Journey Name] in the last 7 days, at which node, and why?* |
| Follow one profile | *Show me profile [ID or email]'s path through [Journey Name], including why it went down each branch.* |

>[!BEGINSHADEBOX]

**Good to know:**

* Trace Journey Profile is read-only and based on journey step events. It does not export lists or edit journeys.
* The errored-profile lookup and the single-profile trace return profile-level data.
* It works on published journeys only. It does not support journeys that were never published (draft-only) or B2B journeys.
* For fallout analysis, volume anomalies, or custom action error trends, use [Journey Analyze](#journey-analyze).
* To check this yourself in Journey Optimizer, see [Live report in the journey canvas](report-journey.md) and [Check how people navigate through the journey](troubleshooting-execution.md#checking-how-people-navigate-through-the-journey).

>[!ENDSHADEBOX]

## Journey Execution Timeline {#journey-execution-timeline}

Find out how long a batch of a Read Audience journey took, end to end: when the audience export, the journey execution, and the delivery started and ended, and the P95 and P99 times for profiles to enter, exit, or complete the journey.

| You want to | Ask Coworker |
| --- | --- |
| Get the duration of a batch | *How long did the Read Audience journey [Journey Name] take to execute?* |
| See the timeline of each batch | *Show me the audience export, journey execution, and delivery timelines for [Journey Name] by batch.* |
| Get profile-level P95 and P99 | *What is the P95 and P99 for how long profiles took to enter and exit [Journey Name]?* |
| Find the slowest batch and why | *Which batch of [Journey Name] took longest, and which stage caused the delay?* |

>[!BEGINSHADEBOX]

**Good to know:**

* Journey Execution Timeline supports **Read Audience journeys** (batch or scheduled export) only. Before answering, it validates the journey against the journey model. For any other journey type, it stops and does not approximate a result.
* Audience export latency is measured from the creation of the export job to the first profile entry. It does not cover the processing stages that occur after the export job is created.
* The time at which a notification is received or displayed on the recipient's device is not reliably available from standard Journey Optimizer datasets, so the skill reports this metric as unavailable instead of estimating it.
* The skill is read-only and cannot change journey configuration.
* For per-node timing and drop-offs, volume anomalies, custom action errors and latency, or audience and schedule conflicts, use [Journey Analyze](#journey-analyze).
* To check this yourself in Journey Optimizer, see [Queries related to the Read Audience](../reports/query-examples.md#read-segment-queries) and [Timing and data propagation](read-audience.md#timing-and-data-propagation).

>[!ENDSHADEBOX]

{{$include /help/_includes/do-not-localize/building-journeys/ai-augmented-journeys-coworker-skills.md}}
