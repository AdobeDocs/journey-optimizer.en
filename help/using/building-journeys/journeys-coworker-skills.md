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

**On this page:** Explore Coworker capabilities in Adobe Journey Optimizer for creating journeys, generating channel content, analyzing performance and journey inventory hygiene, tracing profiles through a journey, and simulating journey behavior.

>[!ENDSHADEBOX]

Coworker brings natural-language tools into Adobe Journey Optimizer to help you create and configure journeys, generate channel-specific content, analyze performance, trace profiles through a journey, and simulate journey behavior.

Learn more:

* [Coworker skills for Journey Optimizer](../start/ai-features.md#cx-coworker-skills) — overview of Coworker skills across Journeys, Loyalty, Content Management, and Decisioning in Journey Optimizer.
* [Coworker documentation](https://experienceleague.adobe.com/en/docs/cx-enterprise-ai/experience-cloud-ai/coworker/overview){target="_blank"} — overview of Coworker's Campaigns, Chat, and Projects capabilities.
* [Coworker Chat UI guide](https://experienceleague.adobe.com/en/docs/cx-enterprise-ai/experience-cloud-ai/coworker/chat/ui-guide){target="_blank"} — how to access and navigate Coworker Chat.

## Journey tools {#journey-tools}

➡️ [Discover these tools in video](#journey-tools-videos)

<table style="table-layout: fixed; width: 100%; border-collapse: collapse; border: 1px solid #d9d9d9;">
<colgroup>
<col style="width: 40%;">
<col style="width: 60%;">
</colgroup>
<tr><th style="padding: 12px; border: 1px solid #d9d9d9; background-color: #f5f5f5; text-align: left; vertical-align: top;">Use Case</th><th style="padding: 12px; border: 1px solid #d9d9d9; background-color: #f5f5f5; text-align: left; vertical-align: top;">Sample Prompts</th></tr>
<tr><td style="padding: 12px; border: 1px solid #d9d9d9; vertical-align: top;"><strong>Compare journey versions</strong><br>Compare any two journey versions in Coworker Chat. Review a structured diff of added, removed, modified, and moved nodes with field-level details. Identify changed connections, journey-level property changes, and roll-up counts without opening Journey Optimizer. For more details on how to manage journey versions, see <a href="publish-journey.md#journey-versions">Journey versions</a>.</td><td style="padding: 12px; border: 1px solid #d9d9d9; vertical-align: top;">"What changed between version 1.0 and 2.0 of the 'Welcome Series' journey?"<br><br>"Has the wait duration of my wait activity changed between the last two journey versions?"</td></tr>
</table>

### How-to videos {#journey-tools-videos}

Learn how to use Coworker to compare two versions of a journey and review the changes to activities, branches, and journey properties in this video.

>[!VIDEO](https://video.tv.adobe.com/v/3507163?quality=12)

## Journey Create {#journey-create}

Journey Create enables Journey Optimizer users to build and configure marketing journeys using a natural language interface. With Journey Create, practitioners can quickly create journeys by describing their requirements in conversational prompts. The skill walks users through the different options for creating a journey, allowing marketers to focus on strategy rather than technical configuration.

➡️ [Discover this feature in video](#journey-create-videos)

>[!AVAILABILITY]
>
>You need the following permissions in order to fully use Journey Create features:
>
>**Manage Journeys**: This permission lets you create new journeys directly in Coworker.
>
>**View Journey Events, Data Sources and Actions**: This permission ensures that Coworker can search through Journey Events and Custom Actions. 
>
>**View Segments**: This permission ensures that Coworker can search for audience segments when creating a Journey.
>
>**Manage Segments**: This permission lets you create new audiences directly in Coworker.

### Key use cases

Journey Create offers capabilities that can be leveraged to accelerate marketing execution:

<table style="table-layout: fixed; width: 100%; border-collapse: collapse; border: 1px solid #d9d9d9;">
<colgroup>
<col style="width: 40%">
<col style="width: 60%">
</colgroup>
<tr><th style="padding: 12px; border: 1px solid #d9d9d9; background-color: #f5f5f5; text-align: left; vertical-align: top;">Use Case</th><th style="padding: 12px; border: 1px solid #d9d9d9; background-color: #f5f5f5; text-align: left; vertical-align: top;">Sample Prompts</th></tr>
<tr><td style="padding: 12px; border: 1px solid #d9d9d9; vertical-align: top;"><strong>Event-triggered journey creation</strong><br>Create journeys that activate based on specific customer events. Design automated responses to customer actions in real-time. Build personalized communication flows based on customer behavior.</td><td style="padding: 12px; border: 1px solid #d9d9d9; vertical-align: top;">"<strong>Store visit journey:</strong> Create a journey that starts when a user enters my store location. Send a push notification to welcome users to the store. Wait 2 days and check to see if the user has a valid email address. If the user has a valid email address, send an email survey to ask about their store experience. If the user does not have a valid email address, send a push notification to prompt for registration."<br><br>"<strong>Post-purchase journey:</strong> Create a journey that starts when a customer makes a purchase online. Send a push notification to thank them for their purchase. Next, check to see if they are loyalty members. If the user is a loyalty rewards member, send a second push notification with a 10% discount code. If the user is not a loyalty rewards member, send a push inviting them to sign up for the loyalty program. Wait 2 days and send a follow-up push with a survey about their purchase experience."<br><br>"<strong>Event-based promotion:</strong> Create a journey triggered when the game score reaches 50. Send a Mobile message to loyalty reward members saying that they are eligible for a free slice of pizza from the partner sponsor."</td></tr>
<tr><td style="padding: 12px; border: 1px solid #d9d9d9; vertical-align: top;"><strong>Audience-targeted journey creation</strong><br>Build journeys targeting specific audience segments. Design multi-step communication sequences with strategic timing.</td><td style="padding: 12px; border: 1px solid #d9d9d9; vertical-align: top;">"<strong>Seasonal campaign:</strong> I want to create a journey targeting an audience of day hikers. I want to send an email alerting this audience to my upcoming holiday sale that includes a variety of hiking essentials. Wait 3 days after sending the first email and send a second email that has a 15% coupon with free shipping. Wait 1 week and then send a 3rd email message to show our new sleeping bag and tent collection. Schedule the journey to start on 12/20."<br><br>"<strong>Loyalty appreciation:</strong> Build a loyalty appreciation journey for SUV owners, including a thank you push notification with a free carwash offer and a follow-up push notification reminder if the first notification is not interacted with within 1 day."</td></tr>
<tr><td style="padding: 12px; border: 1px solid #d9d9d9; vertical-align: top;"><strong>Business-event triggered journey creation</strong><br>Create journeys that activate based on a particular business event and target a specified audience (e.g. product back in stock or game score change). Trigger timely, context-aware messages when business conditions change.</td><td style="padding: 12px; border: 1px solid #d9d9d9; vertical-align: top;">"Create a journey that sends a message when a product is back in stock for a selected audience."<br><br>"Build a journey that sends a follow-up when a player's game score changes."</td></tr>
<tr><td style="padding: 12px; border: 1px solid #d9d9d9; vertical-align: top;"><strong>Audience qualification journey creation</strong><br>Create journeys that activate as profiles enter or exit an audience segment definition. Automate entry and exit messaging to support onboarding, retention, and win-back goals.</td><td style="padding: 12px; border: 1px solid #d9d9d9; vertical-align: top;">"Create a welcome journey for profiles as they enter the New Customers audience."<br><br>"Build a win-back journey that starts when a profile exits the Active Customers audience."</td></tr>
<tr><td style="padding: 12px; border: 1px solid #d9d9d9; vertical-align: top;"><strong>Conditional journey flows</strong><br>Create decision branches based on customer attributes. Design split paths that adapt to customer preferences.</td><td style="padding: 12px; border: 1px solid #d9d9d9; vertical-align: top;">"Add a conditional split to send a different message to customers based on their preferred channel."<br><br>"Branch this journey based on each customer's loyalty tier."</td></tr>
<tr><td style="padding: 12px; border: 1px solid #d9d9d9; vertical-align: top;"><strong>Create journey from image</strong><br>Upload a reference image into Coworker and ask to create a journey using the image as reference. Journey creation skill extracts an editable prompt from your reference image.</td><td style="padding: 12px; border: 1px solid #d9d9d9; vertical-align: top;">"Create a journey from this uploaded journey flowchart image."</td></tr>
</table>


With this skill, natural language requirements are translated into structured journey configurations.

### Prompting best practices

To maximize the effectiveness of Journey Create, follow these best practices:

* **Be Specific**: Provide clear details about your journey goals, target audience, and desired actions. Include information about channels, timing, and conditions.
* **Specify Timing**: Clearly indicate wait periods between actions and when the journey should start.
* **Define Conditions**: When using conditional logic, explain the criteria for each branch path.
* **Include Channels**: Specify which communication channels you want to use (push, email, mobile message).
* **Mention Scheduling**: For scheduled journeys, provide the desired start date and time.
* **Custom Actions**: If you are using custom actions in your workflow you need to specify that you are using a custom action along with the exact name of the custom action. Example:
   When a user enters my store location send a welcome message using custom action ExternalPush. Wait 2 days and then send a follow up message using custom action ExternalEmail with a survey on their visit.
* **Validate Expressions**: Make sure to check and validate any expressions that Journey Skills create to ensure that the correct fields and values are used.

### Out of scope skills

The following functionalities are currently not supported:

* Advanced journey analytics 
* Cross-journey orchestration 
* A/B testing configuration 
* InAudience expression generation 
* Dataset lookup nodes 
* Wave sending settings 
* Schedule recurrence options 
* Namespace selection for audiences 
* Custom Action field mapping 
* Complex data transformations 

### Setup best practices

* **Define Clear Objectives**: Before creating journeys, establish clear goals (improving retention, driving conversions, increasing engagement).
* **Prepare Audiences**: Ensure your target audiences are already created and properly segmented.
* **Plan Message Content**: Have your messaging strategy defined before journey creation.
* **Consider Customer Experience**: Design journey flows that respect customer preferences and avoid over-communication.

### How-to videos {#journey-create-videos}

Learn how Coworker turns a plain-language description into a fully drafted journey in this video.

>[!VIDEO](https://video.tv.adobe.com/v/3496867?quality=12)

Learn how Coworker turns a flowchart image into a ready-to-edit journey in this video.

>[!VIDEO](https://video.tv.adobe.com/v/3504865?quality=12)

Learn how Coworker builds a cross-channel journey from a prompt, creates email and SMS content, simulates its branching paths, and analyzes diagnostics in this video.

>[!VIDEO](https://video.tv.adobe.com/v/3504706?quality=12)

## Channel Content Create {#channel-content-create}

>[!AVAILABILITY]
>
>This feature is available for all customers in Limited Availability. Contact your Adobe representative to gain access.

Channel Content Create enables Journey Optimizer users to generate, edit, and manage channel-specific content for journeys using AI-powered content generation.

### Key use cases

<table style="table-layout: fixed; width: 100%; border-collapse: collapse; border: 1px solid #d9d9d9;">
<colgroup>
<col style="width: 40%">
<col style="width: 60%">
</colgroup>
<tr><th style="padding: 12px; border: 1px solid #d9d9d9; background-color: #f5f5f5; text-align: left; vertical-align: top;">Use Case</th><th style="padding: 12px; border: 1px solid #d9d9d9; background-color: #f5f5f5; text-align: left; vertical-align: top;">Sample Prompts</th></tr>
<tr><td style="padding: 12px; border: 1px solid #d9d9d9; vertical-align: top;"><strong>Channel-specific content generation</strong><br>Generate content for email, push notifications, mobile message, and other channels using natural language prompts.</td><td style="padding: 12px; border: 1px solid #d9d9d9; vertical-align: top;">"Generate email content for my welcome journey. Create a welcome email for new customers with a friendly tone and include a 10% discount offer."<br><br>"Generate a push notification for my store visit journey. Create a welcome message that encourages customers to check in and receive a special offer."<br><br>"Generate Mobile content for my event-triggered journey. Create a short message notifying customers about a flash sale with a call-to-action."</td></tr>
<tr><td style="padding: 12px; border: 1px solid #d9d9d9; vertical-align: top;"><strong>Template-based content creation</strong><br>Browse and select from available templates with preview capabilities.</td><td style="padding: 12px; border: 1px solid #d9d9d9; vertical-align: top;">"Show me available email templates for my seasonal campaign journey."<br><br>"Select a template for my email that has a modern, clean design."</td></tr>
<tr><td style="padding: 12px; border: 1px solid #d9d9d9; vertical-align: top;"><strong>Multi-channel content management</strong><br>Generate and manage content for multiple channels within the same journey workflow.</td><td style="padding: 12px; border: 1px solid #d9d9d9; vertical-align: top;">"Create email and mobile content for the welcome journey, tailored to new customers."<br><br>"Generate coordinated email, push, and mobile content for my event-triggered journey."</td></tr>
<tr><td style="padding: 12px; border: 1px solid #d9d9d9; vertical-align: top;"><strong>In-context content editing</strong><br>Open generated content in Content Designer for editing and refinement.</td><td style="padding: 12px; border: 1px solid #d9d9d9; vertical-align: top;">"Open the email content in Content Designer so I can customize the design."</td></tr>
<tr><td style="padding: 12px; border: 1px solid #d9d9d9; vertical-align: top;"><strong>Content refinement and iteration</strong><br>Regenerate content with different tones or styles using the Regenerate action.</td><td style="padding: 12px; border: 1px solid #d9d9d9; vertical-align: top;">"Regenerate the push notification content with a more casual tone."<br><br>"Update the email content to include a promotional code."</td></tr>
<tr><td style="padding: 12px; border: 1px solid #d9d9d9; vertical-align: top;"><strong>Journey canvas integration</strong><br>Select journeys from inventory and view associated channels.</td><td style="padding: 12px; border: 1px solid #d9d9d9; vertical-align: top;">"Show me the channels used in my Welcome journey."<br><br>"Select the Spring Sale journey and show its associated channels."</td></tr>
</table>

### Prompting best practices

* **Be Specific**: Provide clear details about the content type, tone, target audience, and key messaging.
* **Specify Channel**: Clearly indicate which channel you are creating content for (email, push, mobile message).
* **Define Tone**: Specify the desired tone (friendly, formal, casual, urgent).
* **Iterate and Refine**: Use the regenerate action to refine content until it meets your requirements.

## Journey Analyze {#journey-analyze}

Journey Skills enable Journey Optimizer users to analyze and optimize journeys using a natural language interface. With Journey Skills, practitioners can quickly identify and resolve schedule and/or audience conflicts, detect points of user abandonment in a journey, scan for broken configurations and silent failures, and provide actionable recommendations to improve journey health. It empowers practitioners to make data-driven decisions, improve customer engagement, and streamline journey orchestration.

>[!AVAILABILITY]
>
>Journey Skills are available for all customers who have access to Coworker. However, you will need the following permissions in order to fully use the Journey Skills features:
>
>**View Journeys**: This permission lets you view insights into the journey directly in Coworker.
>
>**Manage Journeys**: This permission lets you create new journeys directly in Coworker.
>
>**View Segments**: This permission lets you view insights into the audiences directly in Coworker.
>
>**Manage Segments**: This permission lets you create new audiences directly in Coworker.

### Key use cases

Journey Analyze offers a range of functionalities that can be leveraged to optimize marketing efforts:

<table style="table-layout: fixed; width: 100%; border-collapse: collapse; border: 1px solid #d9d9d9;">
<colgroup>
<col style="width: 40%">
<col style="width: 60%">
</colgroup>
<tr><th style="padding: 12px; border: 1px solid #d9d9d9; background-color: #f5f5f5; text-align: left; vertical-align: top;">Use Case</th><th style="padding: 12px; border: 1px solid #d9d9d9; background-color: #f5f5f5; text-align: left; vertical-align: top;">Sample Prompts</th></tr>
<tr><td style="padding: 12px; border: 1px solid #d9d9d9; vertical-align: top;"><strong>Journey Fallout Analysis</strong><br>Identify where and why customers drop off during a journey. Detect patterns in customer behavior leading to disengagement. Use insights to refine journey design and improve retention.</td><td style="padding: 12px; border: 1px solid #d9d9d9; vertical-align: top;">"I want to analyze the fallout by node for journey Fourth of July Campaign."<br><br>"Perform a fallout analysis for journey Fourth of July Campaign."<br><br>"What is profile loss over the course of journey Fourth of July Campaign?"<br><br>"Show where users are dropping off in journey Fourth of July Campaign."</td></tr>
<tr><td style="padding: 12px; border: 1px solid #d9d9d9; vertical-align: top;"><strong>Journey Audience Overlap Analysis</strong><br>Analyze audience overlap across multiple journeys. Prevent audience fatigue caused by over-targeting. Optimize segmentation to ensure balanced engagement.</td><td style="padding: 12px; border: 1px solid #d9d9d9; vertical-align: top;">"Which audiences are used in more than X journeys?"<br><br>"List all journeys using the [audience name] audience."<br><br>"Show me audience overlap conflicts for journey [Journey Name]."<br><br>"Show overlapping audiences for journey [Journey Name] and other journeys."</td></tr>
<tr><td style="padding: 12px; border: 1px solid #d9d9d9; vertical-align: top;"><strong>Journey Schedule Overlap Analysis</strong><br>Detect timing conflicts between scheduled journeys targeting the same audience. Avoid over-communication and improve scheduling efficiency. Maximize audience impact by ensuring journeys run at optimal times.</td><td style="padding: 12px; border: 1px solid #d9d9d9; vertical-align: top;">"Are there any scheduling conflicts for journey [Journey Name]?"<br><br>"Check for scheduling conflicts involving journey [Journey Name]."<br><br>"Highlight scheduling overlaps between journey [Journey Name] and live journeys."<br><br>"Is journey [Journey Name] running in conflict with any other journey?"</td></tr>
<tr><td style="padding: 12px; border: 1px solid #d9d9d9; vertical-align: top;"><strong>Operational insights</strong><br>Prompt-based Journey Insights – Surface operational insights about journeys , i.e. "show me all live journeys."</td><td style="padding: 12px; border: 1px solid #d9d9d9; vertical-align: top;">"When was [Journey Name] published?"<br><br>"When was [Journey Name] stopped?"<br><br>"List all journeys currently in test mode"<br><br>"How many live journeys do I have?"<br><br>"Give me a list of all scheduled recurring journeys and their expected run times."</td></tr>
<tr><td style="padding: 12px; border: 1px solid #d9d9d9; vertical-align: top;"><strong>Journey Custom Action Error Analysis</strong><br>Identify when custom actions are failing or error rates spike within a journey. Diagnose root causes before failures cascade into broader journey disruption. Use specific remediation steps to restore custom action reliability quickly.</td><td style="padding: 12px; border: 1px solid #d9d9d9; vertical-align: top;">"Why are custom actions failing in journey [Journey Name]?"<br><br>"What is the error rate for custom action [Custom Action Name] in journey [Journey Name]?"<br><br>"Show me the root cause of custom action failures in journey [Journey Name]."<br><br>"Are there any custom action errors affecting journey [Journey Name] right now?"</td></tr>
<tr><td style="padding: 12px; border: 1px solid #d9d9d9; vertical-align: top;"><strong>Analyze Journey Anomalies</strong><br>Detect unexpected spikes, drops, or flatlines in a journey's entry, exit, or message-send counts compared to historical baselines, including when the question is phrased around the number of profiles entering, exiting, or completing the journey. Confirm whether a flagged change is a genuine anomaly using a deterministic statistical check, rather than relying on the raw anomaly flag alone. Run bounded, read-only diagnostics against journey-execution data to identify a likely root cause, surfacing what each check looked for and found alongside the recommendation. Investigate anomaly alerts that reference a specific journey version and timestamp.</td><td style="padding: 12px; border: 1px solid #d9d9d9; vertical-align: top;">"Why did entries drop for my Welcome journey yesterday?"<br><br>"Did exits spike for the Cart Abandonment journey this week?"<br><br>"Sends look low for the Renewal Reminder journey today — what happened?"<br><br>"Why was there a sudden drop in the number of profiles entering my Member Anniversary Thank You journey in the last 30 days?"<br><br>"Fewer profiles than usual are completing my Renewal Reminder journey this month — why?"<br><br>"An anomaly alert was triggered for journey [Journey Version ID] at [timestamp] — investigate."</td></tr>
<tr><td style="padding: 12px; border: 1px solid #d9d9d9; vertical-align: top;"><strong>Business Performance Analysis</strong><br>Analyze journey performance and identify concrete optimization opportunities for underperforming journeys. Surface trends, bottlenecks, and likely drivers behind lower results so you can improve engagement and conversion. Get actionable recommendations to adjust journey design, targeting, or messaging strategy based on business performance insights.</td><td style="padding: 12px; border: 1px solid #d9d9d9; vertical-align: top;">"Analyze the performance of journey [Journey Name] and recommend optimizations."<br><br>"Why is journey [Journey Name] underperforming compared with last month?"<br><br>"What should I change to improve the performance of journey [Journey Name]?"<br><br>"Which parts of journey [Journey Name] are likely limiting conversion or engagement?"</td></tr>
<tr><td style="padding: 12px; border: 1px solid #d9d9d9; vertical-align: top;"><strong>Journey Hygiene Analysis</strong><br>Identify journeys with missing or generic names. Find stale draft journeys that are more than 30 days old, have never been published, and have not been modified. Identify stale live journeys that are more than 90 days old. Find oversized journeys that contain 50 or more nodes. Identify long-existing closed journeys that are more than 90 days old. Find similar action and event names. Get recommendations to clean up and stabilize your journey inventory.</td><td style="padding: 12px; border: 1px solid #d9d9d9; vertical-align: top;">"Audit my journeys configuration."<br><br>"Show me stale draft journeys."<br><br>"Run a hygiene check on journey ABC."<br><br>"Can you audit my journeys for configuration problems?"<br><br>"Run a hygiene check on my custom actions and events."</td></tr>
</table>

### Proactive analysis from journey alerts {#journey-analyze-alerts}

The **Analyze Journey Anomalies** and **Journey Custom Action Error Analysis** skills can also run without a prompt. When the **Journey Anomaly Detected** or **Custom action error rate exceeded** alert is triggered, an **[!UICONTROL AI Recommendations]** card appears on the Journey Optimizer home page. Select the card to open Coworker and review the analysis and recommended next steps already prepared, then continue the conversation to explore the findings. [Learn more about AI Recommendations](../start/user-interface.md#cx-enterprise-coworker)

>[!AVAILABILITY]
>
>AI Recommendations is available in Limited Availability for a set of organizations. Contact your Adobe representative to request access.

### Prompting best practices

To maximize the effectiveness of Journey Analyze, follow these best practices:

* **Be Specific**: Use clear and concise prompts to get targeted insights. For example, instead of asking "What are my journeys?", specify "List all journeys created in the last month."
* **Combine Insights**: Integrate insights from Audience and Data Insights capabilities for a holistic view of journey performance.
* **Iterative Refinement**: Use fallout and overlap analysis to iteratively refine journey design and scheduling.

### Setup best practices

* **Define Clear Objectives**: Before analyzing journeys, establish clear goals (e.g., improving retention, increasing conversions).
* **Monitor Regularly**: Schedule regular reviews of journey performance to identify trends and anomalies.
* **Optimize Segmentation**: Ensure audience segmentation is balanced to avoid fatigue and maximize engagement.

## Journey Execution Timeline {#journey-execution-timeline}

Journey Execution Timeline enables Journey Optimizer users to get the end-to-end timeline of a Read Audience (batch or scheduled export) journey batch, using a natural language interface. The skill shows how long a batch took, when the audience export, the journey execution, and the delivery started and ended, and the profile-level P95 and P99 for entry, exit, or execution time. Before answering, the skill validates the journey against the journey model. If the journey is not a Read Audience journey, the skill stops instead of approximating a result.

### Key use cases

<table style="table-layout: fixed; width: 100%; border-collapse: collapse; border: 1px solid #d9d9d9;">
<colgroup>
<col style="width: 40%">
<col style="width: 60%">
</colgroup>
<tr><th style="padding: 12px; border: 1px solid #d9d9d9; background-color: #f5f5f5; text-align: left; vertical-align: top;">Use Case</th><th style="padding: 12px; border: 1px solid #d9d9d9; background-color: #f5f5f5; text-align: left; vertical-align: top;">Sample Prompts</th></tr>
<tr><td style="padding: 12px; border: 1px solid #d9d9d9; vertical-align: top;"><strong>Journey batch duration</strong><br>Find out how long a Read Audience journey batch took to execute, end to end.</td><td style="padding: 12px; border: 1px solid #d9d9d9; vertical-align: top;">"How long did the Read Audience journey [Journey Name] take to execute?"</td></tr>
<tr><td style="padding: 12px; border: 1px solid #d9d9d9; vertical-align: top;"><strong>End-to-end timeline by batch</strong><br>See when the audience export, the journey execution, and the delivery started and ended for each batch of a Read Audience journey.</td><td style="padding: 12px; border: 1px solid #d9d9d9; vertical-align: top;">"Show me the audience export, journey execution, and delivery timelines for [Journey Name] by batch."</td></tr>
<tr><td style="padding: 12px; border: 1px solid #d9d9d9; vertical-align: top;"><strong>Profile-level P95 and P99</strong><br>Get the P95 and P99 for how long profiles took to enter the journey, exit it, or complete execution.</td><td style="padding: 12px; border: 1px solid #d9d9d9; vertical-align: top;">"What is the P95 and P99 for how long profiles took to enter and exit [Journey Name]?"</td></tr>
<tr><td style="padding: 12px; border: 1px solid #d9d9d9; vertical-align: top;"><strong>Slowest batch and delay cause</strong><br>Identify which batch took the longest and which stage (audience export, journey execution, or delivery) caused the delay.</td><td style="padding: 12px; border: 1px solid #d9d9d9; vertical-align: top;">"Which batch of [Journey Name] took longest, and which stage caused the delay?"</td></tr>
</table>

### Limitations

* Journey Execution Timeline supports **Read Audience journeys** only. For any other journey type, the skill stops and does not approximate a result.
* Audience export latency is measured from the creation of the export job to the first profile entry. It does not cover the processing stages that occur after the export job is created.
* Recipient-side or device-side notification receipt and display timing is not reliably available from standard Journey Optimizer datasets, so the skill reports that metric as unavailable instead of estimating it.
* The skill is read-only and cannot change journey configuration.

The following analyses are handled by the [Journey Analyze](#journey-analyze) skills:

* **Journey Fallout Analysis**: per-node timing, per-node P95 and P99, and drop-off.
* **Analyze Journey Anomalies**: volume and count anomalies.
* **Journey Custom Action Error Analysis**: custom action errors and latency.
* **Journey Audience Overlap Analysis** and **Journey Schedule Overlap Analysis**: audience and schedule conflicts.

## Trace Journey Profile {#trace-journey-profile}

Trace Journey Profile is a read-only skill that returns profile-level execution data for a published journey, based on journey step events. Use it to see how profiles moved through a journey, which profiles errored and why, or the path of a single profile from node to node.

<table style="table-layout: fixed; width: 100%; border-collapse: collapse; border: 1px solid #d9d9d9;">
<colgroup>
<col style="width: 40%">
<col style="width: 60%">
</colgroup>
<tr><td style="padding: 12px; border: 1px solid #d9d9d9; vertical-align: top;"><strong>Node and branch counts</strong><br>See, for each node, how many profiles entered and how many stopped there. See how profiles split across the branches of a node, as counts and percentages.</td><td style="padding: 12px; border: 1px solid #d9d9d9; vertical-align: top;">"Trace profiles through [Journey Name]."<br><br>"How many profiles reached each step of [Journey Name] this week?"<br><br>"How many profiles entered the 'Loyalty Tier Check' node in [Journey Name] and how did they split?"</td></tr>
<tr><td style="padding: 12px; border: 1px solid #d9d9d9; vertical-align: top;"><strong>Errored-profile lookup</strong><br>Find which profiles errored in a journey over a given period (for example, the last 7 days), at which node, and why.</td><td style="padding: 12px; border: 1px solid #d9d9d9; vertical-align: top;">"Which profiles errored in [Journey Name] in the last 7 days, at which node, and why?"</td></tr>
<tr><td style="padding: 12px; border: 1px solid #d9d9d9; vertical-align: top;"><strong>Single-profile trace</strong><br>Follow a profile's node-by-node path through a journey, with timestamps, the attribute value evaluated at each condition node, and the exit point and reason.</td><td style="padding: 12px; border: 1px solid #d9d9d9; vertical-align: top;">"Show me profile [ID or email]'s path through [Journey Name], including why it went down each branch."<br><br>"Trace this profile through the Welcome journey."</td></tr>
</table>

The errored-profile lookup and the single-profile trace return profile-level data.

### Limitations

* Trace Journey Profile works on published journeys only. It does not support journeys that were never published (draft-only) or B2B journeys.
* It is read-only. It does not export lists or edit journeys.
* For fallout analysis, volume anomalies, or custom action error trends, use [Journey Analyze](#journey-analyze).

## Journey Simulation {#journey-simulation}

Journey Simulation skill brings AI-driven Quick Simulation into the chat interface, letting users validate a journey's logic conversationally. Through Coworker, users can generate simulated test data, run and manage a simulation, and review the results.

➡️ [Discover this feature in video](#journey-simulation-videos)

### Key use cases

<table style="table-layout: fixed; width: 100%; border-collapse: collapse; border: 1px solid #d9d9d9;">
<colgroup>
<col style="width: 40%">
<col style="width: 60%">
</colgroup>
<tr><th style="padding: 12px; border: 1px solid #d9d9d9; background-color: #f5f5f5; text-align: left; vertical-align: top;">Use Case</th><th style="padding: 12px; border: 1px solid #d9d9d9; background-color: #f5f5f5; text-align: left; vertical-align: top;">Sample Prompts</th></tr>
<tr><td style="padding: 12px; border: 1px solid #d9d9d9; vertical-align: top;"><strong>Run a quick simulation</strong><br>Start a quick simulation, generating the minimum simulated users and event data needed so that each path is tested. Check the status of a simulation run. List the simulated users included in a run. Retrieve run logs.</td><td style="padding: 12px; border: 1px solid #d9d9d9; vertical-align: top;">"Simulate my onboarding journey"</td></tr>
<tr><td style="padding: 12px; border: 1px solid #d9d9d9; vertical-align: top;"><strong>Review simulation results</strong><br>Return detailed results, including step-by-step path traversal. Return branch outcomes for the simulated run.</td><td style="padding: 12px; border: 1px solid #d9d9d9; vertical-align: top;">"Can you summarise this simulation run?"<br><br>"What are the results of this simulation"</td></tr>
</table>

### Limitations

This feature currently only supports the Quick Simulation flow, and does not fully replace the Journey Optimizer manual simulation experience. Use Quick Simulation for a fast, automated sanity check of a journey's logic. For granular control over simulated users and scenarios, use the [manual simulation experience in Journey Optimizer](simulate-journey-gs.md).

As part of this Quick Simulation experience, users cannot:

* Choose an existing saved simulated user for a run.
* Edit a simulated user before rerunning a simulation.
* Create, browse, update, or delete persistent simulated users through chat.
* Target a specific path or custom test case.

### How-to videos {#journey-simulation-videos}

Learn how to simulate a journey in Coworker with automatically generated test profiles and events in this video.

>[!VIDEO](https://video.tv.adobe.com/v/3507004?quality=12)

{{$include /help/_includes/do-not-localize/building-journeys/ai-augmented-journeys-coworker-skills.md}}
