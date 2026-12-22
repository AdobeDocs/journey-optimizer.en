---
solution: Journey Optimizer
product: journey optimizer
title: Create loyalty challenges
description: Learn how to create and configure loyalty challenges in Adobe Journey Optimizer.
feature: Journeys
topic: Content Management
role: User
level: Intermediate
exl-id: c950bee8-4ea9-4b64-810d-91371e8b3e4c
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: df64005d-8f9a-422e-ba4d-c6f6dc3454b4
    internal-label: Use cases
  - id: d998adac-2f81-400b-a669-d07bb196e4eb
    internal-label: Journeys
subfeature_v2:
  - id: d48edf2f-7bae-4df0-a9d4-7cabfb867d23
    internal-label: Loyalty challenges
role_v2:
  - id: b69b2659-1057-424e-8fc5-ed9e016dc554
    internal-label: User
level_v2:
  - id: b5a62a22-46f7-4f0d-b151-3fc640bef588
    internal-label: Intermediate
---

# Create challenges {#create-challenges}

>[!BEGINSHADEBOX]

**On this page:** Learn how to create, configure, publish, and launch loyalty challenges, including their settings, structure, content, messaging, tasks, and rewards.

>[!ENDSHADEBOX]

This page covers the complete process of creating and publishing a loyalty challenge in Adobe Journey Optimizer.

Creating a challenge involves the following steps:

1. **[Create the challenge](#create-the-challenge)** — Select a challenge type and open the challenge editor.
1. **[Configure settings](#settings)** — Define the challenge name, audience, schedule, opt-in rules, and repeat limits.
1. **[Configure structure](#structure)** — Add tasks and rewards (not applicable for Bring your own data challenges).
1. **[Configure content](#configure-content-cards)** *(optional)* — Define how the challenge appears to members using a content card or code-based experience.
1. **[Configure messaging](#configure-messaging)** *(optional)* — Set up channel messages for the Launch, In-progress, and End stages.
1. **[Publish the challenge](#launch)** — Make the challenge available for journey generation.
1. **[Generate and publish the journey](#launch)** — Trigger the auto-generated journey that delivers the challenge to customers.

➡️ [Watch how to create challenges](#video)

## Create the challenge {#create-the-challenge}

To create a loyalty challenge and define its properties, follow these steps:

1. Navigate to **[!UICONTROL Loyalty Challenges]** in Journey Optimizer.

1. Select the **[!UICONTROL Challenges]** tab and select **[!UICONTROL Create Challenge]**.

   ![Create Challenge button on the Challenges tab of the Loyalty page](assets/challenge-create.png)

1. Choose the challenge type:

   * **[!UICONTROL Standard]**: Customers complete any specified number of tasks in any order  
     *Example: Complete 3 out of 5 available tasks*

   * **[!UICONTROL Streak]**: Customers complete the same task multiple times consecutively  
     *Example: Make a purchase on 7 consecutive days*

   * **[!UICONTROL Sequential]**: Customers complete tasks in a defined order  
     *Example: Purchase → Review → Share (must be completed in this sequence)*

   * **[!UICONTROL Bring your own data]**: Select **[!UICONTROL Bring your own data]** when you want the challenge framework such as tasks and rewards to be assembled from your Loyalty Challenges data integration. When this type is selected, the **[!UICONTROL Structure]** tab is read-only. Configure **[!UICONTROL Settings]**, **[!UICONTROL Content]**, and **[!UICONTROL Messaging]** the same way as other challenge types.

      >[!AVAILABILITY]
      >
      >The **[!UICONTROL Bring your own data]** challenge type is currently available to a restricted set of organizations and will be made available more broadly in a future release.

   After selecting a challenge type, the challenge editor opens with these tabs: **[!UICONTROL Settings]**, **[!UICONTROL Structure]**, **[!UICONTROL Content]**, and **[!UICONTROL Messaging]**. Start with **[!UICONTROL Settings]** to define challenge details, audience, schedule, and rules. Then configure **[!UICONTROL Structure]** (tasks and rewards) for all types except **[!UICONTROL Bring your own data]**.

   Your changes are saved automatically a couple of seconds after you stop editing. Challenge start and end dates are optional while you work on a draft, but they are required to publish the challenge.

## Configure challenge settings {#settings}

In the **[!UICONTROL Settings]** tab, configure challenge-level properties: who can participate, when the challenge runs, how members opt in and earn progress, and optional metadata.

### Challenge details {#challenge-details}

>[!CONTEXTUALHELP]
>id="ajo_loyalty_challenge_properties"
>title="Challenge details"
>abstract="Set the challenge name and description. The Challenge ID is assigned automatically when the challenge is created and can be copied for API or integration use."

To define the name and description of your loyalty challenge, follow these steps:

1. In the **[!UICONTROL Challenge details]** section, define the following:

   * **[!UICONTROL Name]**: Enter a descriptive name for your challenge. This name appears in the challenges inventory.
   * **[!UICONTROL Challenge ID]**: A unique identifier assigned when the challenge is created. Use the copy control to reference this ID in APIs or external systems.
   * **[!UICONTROL Description]**: Enter a description that explains the challenge's purpose and goals.

   ![Challenge details section on the Settings tab of the challenge editor](assets/challenge-create-details.png)

### Audience {#audience}

>[!CONTEXTUALHELP]
>id="ajo_loyalty_challenge_audience"
>title="Audience"
>abstract="Choose who can participate in the challenge. Add an Adobe Experience Platform audience, or leave audience empty so all loyalty members are eligible. Optionally require completion of other challenges as prerequisites."

Define who can participate in your loyalty challenge.

1. In the **[!UICONTROL Audience]** section, select **[!UICONTROL Add audience]** to limit the challenge to a specific Adobe Experience Platform audience. [Learn how to work with audiences](../audience/about-audiences.md).

   ![Audience section of the challenge settings with Add audience button](assets/challenge-create-audience.png)

1. Under **[!UICONTROL Challenge prerequisites]**, select **[!UICONTROL Require challenge completion]** to restrict eligibility to members who have already completed one or more selected challenges.

### Schedule {#schedule}

>[!CONTEXTUALHELP]
>id="ajo_loyalty_challenge_schedule"
>title="Challenge schedule"
>abstract="Set the challenge start, end, and time zone. Enable Advanced scheduling to configure enrollment, progress tracking, and completion requirements. If a challenge end date and a deadline based on opt-in are both set, the earlier deadline applies."

Configure when your challenge runs in the **[!UICONTROL Schedule]** section:

   ![Challenge date settings](assets/challenge-schedule-dates.png)

   * **[!UICONTROL Challenge start]**: The date and time when the challenge starts.
   * **[!UICONTROL Challenge end]**: The date and time when the challenge ends. Select **[!UICONTROL No end date]** to run the challenge without a fixed end date, for example when each member's completion deadline is based on their opt-in date.
   * **[!UICONTROL Time zone]**: The time zone used for the challenge schedule. The challenge start and end times use this time zone for all loyalty members.

Enable **[!UICONTROL Advanced scheduling]** to configure enrollment, progress tracking, and completion requirements separately from the challenge dates.

1.  **[!UICONTROL Enrollment]**:

   ![Enrollment settings](assets/challenge-schedule-enrollment.png)

   * **[!UICONTROL Opt-in opens]**: Choose when members can start opting in:

      * **[!UICONTROL When the challenge starts]**: Open enrollment at the challenge start. This is the default.
      * **[!UICONTROL On a specific date]**: Set a date in **[!UICONTROL Opt-in opens on]**.

   * **[!UICONTROL Opt-in closes]**: Choose when enrollment ends:

      * **[!UICONTROL When the challenge ends]**: Close enrollment at the challenge end. This is the default.
      * **[!UICONTROL On a specific date]**: Set a date in **[!UICONTROL Opt-in closes on]**.

1. Configure **[!UICONTROL Progress tracking]**:

   ![Progress tracking settings](assets/challenge-schedule-progress.png)

   * **[!UICONTROL Progress starts counting]**: Choose when task completions begin counting toward challenge progress:

      * **[!UICONTROL As soon as a member opts in]**: Start counting progress when each member joins.
      * **[!UICONTROL When the challenge starts]**: Start counting progress at the challenge start, allowing members to enroll before earning opens.

1. Configure **[!UICONTROL Completion requirements]**:

   ![Completion requirements](assets/challenge-schedule-completion.png)

   * **[!UICONTROL Tasks count towards progress]**: Choose the task-counting hours:

      * **[!UICONTROL Any time during challenge]**: Count tasks at any time during the challenge, once progress tracking begins.
      * **[!UICONTROL During specific hours of the day]**: Restrict task progress to a daily window. Set **[!UICONTROL Start time]** and **[!UICONTROL End time]**. These hours use the point of sale (POS) or the customer's local time zone.

   * **[!UICONTROL Members must finish]**: Choose the completion deadline:

      * **[!UICONTROL By the challenge end date]**: Members must complete the challenge by the configured challenge end date.
      * **[!UICONTROL Within a number of days after opt-in]**: Each member has a personal completion deadline calculated from their opt-in date. Enter the number of days in **[!UICONTROL Days after opt-in]**. For example, with a value of 10, a member who opts in on October 1 has a deadline of October 11, while a member who opts in on October 5 has a deadline of October 15.

      If you also set a **[!UICONTROL Challenge end]** date, each member's deadline is whichever comes first: the challenge end date or their opt-in date plus the configured number of days. For example, if the challenge ends on October 12, the member who opts in on October 5 must complete it by October 12, not October 15. With **[!UICONTROL No end date]**, the completion deadline is determined by each member's opt-in date plus the configured number of days.

### Rules {#rules}

Configure how members opt in and how many times the challenge can be completed.

![Rules section on the Settings tab of the challenge editor](assets/challenge-create-rules.png)

* **[!UICONTROL Opt-in trigger]**:

   * **[!UICONTROL Opt-in method]**: Choose whether customers join the challenge manually or through an event trigger.
   * **[!UICONTROL Event]**: For event-based opt-in, select the event that triggers opt-in. Administrators can click the ![gear](assets/do-not-localize/settings-icon.svg) button to create an event mapping. [Learn how to configure event mappings](loyalty-admin.md#event-mappings)

* **[!UICONTROL Repeat limits]**:

   * **[!UICONTROL Challenge can be completed]**: Choose whether the challenge can be completed once or multiple times. For example, **[!UICONTROL Once]** or a defined number of completions.

   * **[!UICONTROL Number of times it can be completed]**: When repeat is enabled, specify how many times a member can complete the challenge.

* **[!UICONTROL Completion requirements]**:

   * **[!UICONTROL Complete in a single transaction]** *(Standard challenges only)*: When enabled, customers must complete all tasks within a single transaction. When disabled, tasks can be completed across separate transactions.

### Custom metadata {#custom-metadata}

In the **[!UICONTROL Custom metadata]** section, select **[!UICONTROL Add key/value pair]** to add custom metadata. Use metadata for tracking or integration with external systems.

![Custom metadata section with the Add key/value pair button](assets/challenge-create-metadata.png)

## Configure the challenge structure {#structure}

In the **[!UICONTROL Structure]** tab, define the tasks customers must complete and the rewards they earn. This tab is not used for **[!UICONTROL Bring your own data]** challenges.

### Add tasks {#add-tasks}

>[!CONTEXTUALHELP]
>id="ajo_loyalty_challenge_tasks"
>title="Tasks"
>abstract="Select tasks to perform to complete the challenge. Next, configure how the challenge is completed - the available options depend on your challenge type (Standard, Streak, or Sequential)."

Tasks define the specific actions customers must complete to earn rewards. You can configure task types (purchase, spend, or custom event), quantities, product filters, and other attributes.

To add tasks to your challenge, follow these steps:

1. In the **[!UICONTROL Tasks]** section, select **[!UICONTROL Add task]**.

   ![Tasks section on the Structure tab of the challenge editor with Add task button](assets/challenge-create-add-task.png)

1. The **[!UICONTROL Tasks Inventory]** opens. Select one or more tasks from the list and select **[!UICONTROL Add]**. To create a new task, select **[!UICONTROL New]**. [Learn how to create and configure tasks](create-tasks.md).

1. Specify when the challenge is considered completed. Available settings depend on the challenge type:

   +++Standard challenges

   In the **[!UICONTROL Task completion requirement]** drop-down, choose between:

      * **[!UICONTROL Customer chooses 1 task to complete]** - *Customers can select and complete any single task to earn rewards*
      * **[!UICONTROL Customer completes a specific number of tasks]** - *Customers must complete a defined number of tasks. Specify the required number of tasks to complete.*

   +++

   +++Streak challenges

   In the **[!UICONTROL Task completion requirements]** drop-down, choose between:

      * **[!UICONTROL Customer completes 1 task multiple times]** - *Customers must complete the same task on consecutive days without breaks. Example: Purchase on Monday, Tuesday, Wednesday—missing a day breaks the streak.*
      * **[!UICONTROL Customer completes all tasks together multiple times]** - *Customers must complete all the selected tasks together on consecutive days without breaks.*

   In the **[!UICONTROL Streak length]** field, specify the number of consecutive days the requirement must be met. *Example: Set to 7 days for a "7-day purchase streak."*

   +++

   +++Sequential challenges

   In the **[!UICONTROL Task completion requirement]** drop-down, choose between:

   * **[!UICONTROL Customer chooses 1 task to complete]** - *Customers can select and complete any single task to earn rewards*
   * **[!UICONTROL Customer completes a specific number of tasks]** - *Customers must complete a defined number of tasks in the exact order you define. Missing or skipping a task breaks the sequence. Specify the required number of tasks to complete*

   +++

After adding tasks to your challenge, configure the rewards customers will earn for completing them.

### Configure rewards {#rewards}

>[!CONTEXTUALHELP]
>id="ajo_loyalty_challenge_rewards"
>title="Rewards"
>abstract="Choose when customers earn points: when they complete the whole challenge, or at task milestones as they progress. Select your reward provider (your loyalty solution that manages points and rewards), then set amounts: a single total for full completion, or per-task values for milestones, turning rewards on only for the tasks you want to pay out."

Rewards are the loyalty points or benefits customers receive for completing challenges.

To configure when and how rewards are delivered:

1. In the **[!UICONTROL Reward delivery]** drop-down menu, choose when to deliver rewards:

   * **[!UICONTROL Deliver rewards when challenge is completed]**: Award rewards when customers complete the entire challenge  
     *Example: Award 100 points after completing all 5 tasks*

   * **[!UICONTROL Deliver rewards at task completion milestones as challenge progress is made]**: Award rewards incrementally as customers complete individual tasks (only available for challenges requiring more than one task)  
     *Example: Award 10 points after task 1, 20 points after task 2, and 50 points after task 3*

1. Select your reward provider. This is your loyalty solution that manages customer points and rewards. Reward providers are created in the **[!UICONTROL Loyalty configurations]** menu before you author challenges. [Learn how to configure reward providers](loyalty-admin.md#reward-providers)

   ![Reward provider selection in the Rewards section of the Structure tab](assets/challenge-create-reward-type.png)

1. Configure the reward amounts based on your selected delivery method:

   +++Deliver rewards when challenge is completed

   Specify the total reward amount to give when customers complete the entire challenge.

   *In the example below, customers are awarded 100 points when completing the challenge.*

   ![Completion reward of 100 points in the Rewards section of the challenge](assets/challenge-create-reward-total.png)

   +++

   +++Deliver rewards at task completion milestones

   Specify reward amounts for task completion milestones. This option allows you to create progressive rewards that increase customer motivation as they progress through the challenge.

   For any task where you want to deliver a reward, toggle on the reward option and specify how many points to award when customers complete that specific task. You can choose to reward only certain task completions—for example, if you have 10 tasks, you might reward only tasks 1, 5, and 10.

   *In the example below, customers are awarded 10 points when completing the first task, then 50 additional points after completing the second task.*

   ![Task completion milestone rewards of 10 and 50 points in the Rewards section](assets/challenge-create-reward-milestones.png)

   +++

After configuring the challenge structure with tasks and rewards, you can optionally configure how the challenge is represented to customers. If you do not need challenge content, skip this step and proceed directly to [Configure messaging](#configure-messaging).

## Configure challenge content (optional) {#configure-content-cards}

>[!CONTEXTUALHELP]
>id="ajo_loyalty_challenge_content"
>title="Content"
>abstract="Configure how your challenge is represented in locations where loyalty members access challenges and track their progress. Use Add action to choose Content card to display a card-style experience, or Code-based experience to deliver content through your own custom implementation."

The **[!UICONTROL Content]** tab controls how the challenge is represented in locations where loyalty members access challenges and track their progress.

To configure challenge content:

1. Navigate to the **[!UICONTROL Content]** tab and click **[!UICONTROL Add action]**.

1. Choose the action type:

   * **[!UICONTROL Content card]**: Displays the challenge as a card-style experience on customer devices. Select a **[!UICONTROL Channel configuration]** and click **[!UICONTROL Edit content]** to design and personalize the card. [Learn more about content cards](../content-card/create-content-card.md).

      You can use challenge metadata to personalize the card content. [Learn more about personalizing challenge content](../content-card/design-content-card.md#personalize-challenge-content).

   * **[!UICONTROL Code-based experience]**: Delivers challenge content through your own custom implementation using Journey Optimizer's code-based channel. Select a **[!UICONTROL Channel configuration]** and click **[!UICONTROL Edit content]** to define the content. [Learn more about code-based experiences](../code-based/create-code-based.md).

   ![Content tab of the challenge editor with content card and code-based actions](assets/challenge-create-content.png)

   You can add multiple actions to represent the challenge across different surfaces.

➡️ [Watch how to build a challenge content card](#video)

After configuring the content, set up messaging to engage customers throughout the challenge lifecycle.

### Configure messaging {#configure-messaging}

>[!CONTEXTUALHELP]
>id="ajo_loyalty_challenge_messaging"
>title="Messaging"
>abstract="Messaging helps engagement across the challenge lifecycle. On the Messaging tab, add messages for each stage: Launch (announce the challenge and invite participants to join), In-progress (keep participants engaged and completing tasks), and End (celebrate completion and notify participants of their rewards). For each stage, click the add message button, choose a channel, select a channel configuration, then select Edit to design the message content."

Set up multi-channel messages to engage customers at key stages of the challenge lifecycle. Messaging is optional but recommended to maximize customer engagement.

Navigate to the **[!UICONTROL Messaging]** tab and configure messages for each lifecycle stage:

* **[!UICONTROL Launch]**: Announce the challenge and invite participants to join.
* **[!UICONTROL In-progress]**: Keep participants engaged and completing tasks.
* **[!UICONTROL End]**: Celebrate completion and notify participants of their rewards.

For each stage, click the add message button (**[!UICONTROL Add launch message]**, **[!UICONTROL Add in-progress message]**, or **[!UICONTROL Add ended challenge message]**) and choose a channel.

Select the associated **[!UICONTROL Channel configuration]** and click **[!UICONTROL Edit]** to design your message content.

![Messaging tab of the challenge editor with the Edit option of an in-app message](assets/challenge-create-messaging.png)

| Channel | Description |
|---|---|
| **[!UICONTROL In-app]** | Display a message inside your mobile or web app. [About in-app messages](../in-app/get-started-in-app.md) · [Design an in-app message](../in-app/design-in-app.md) |
| **[!UICONTROL Email]** | Send an email notification. [About email](../email/get-started-email.md) · [Design email content](../email/get-started-email-design.md) |
| **[!UICONTROL Push notification]** | Send a push notification to mobile devices. [About push notifications](../push/get-started-push.md) · [Design a push notification](../push/design-push.md) |
| **[!UICONTROL Content card]** | Deliver a persistent card-style message in your app or web surface. [About content cards](../../rp_landing_pages/content-card-landing-page.md) · [Design a content card](../content-card/design-content-card.md) |
| **[!UICONTROL Code-based experience]** | Deliver content through a custom implementation using AJO's code-based channel. [About code-based experiences](../code-based/get-started-code-based.md) · [Create a code-based experience](../code-based/create-code-based.md) |
| **[!UICONTROL Custom action]** | Trigger an external system or custom endpoint. [About custom actions](../action/about-custom-action-configuration.md) |

➡️ [Watch how to set up lifecycle messaging for a challenge](#video)

Your challenge is now fully configured with its settings, structure, content, and messaging. To launch it, you must publish the challenge and its associated journey.

## Launching the challenge {#launch}

You have two options for launching your challenge:

* **[!UICONTROL Publish Challenge]** (available in the **[!UICONTROL ...]** menu) — Use this option to publish the challenge without generating a journey. This allows you to test, preview, and simulate the challenge experience before delivery. Customers will not receive the challenge until you generate and publish a journey.

* **[!UICONTROL Generate Journey]** — Use this option to automatically publish the challenge and create the journey that will orchestrate your challenge delivery to customers.

➡️ [Watch how to publish a challenge and generate a journey](#video)

### Publish the challenge {#publish-challenge}

To publish your configured loyalty challenge, follow these steps:

1. Review your challenge configuration. Your changes are saved automatically.

1. Click the ![More actions](assets/do-not-localize/Smock_More_18_N.svg) icon next to the **[!UICONTROL Generate Journey]** button and select **[!UICONTROL Publish]**.

   ![Publish challenge button in the top bar of the challenge editor](assets/challenge-create-publish.png)

   You are redirected to the challenges inventory. The challenge now appears with a **[!UICONTROL Published]** status.

   When you are ready to deliver the challenge to customers, you can generate the associated journey. For more information, see [Generate the journey](#generate-journey).

   >[!NOTE]
   >
   >If a required field is missing when you publish the challenge or generate the journey, an inline notification lists what is missing. The tabs that contain missing information display a red dot, and the missing fields are highlighted in an error state. Complete these fields, then publish or generate the journey again.

### Generate the journey {#generate-journey}

To generate a journey from your loyalty challenge, follow these steps:

1. Review your challenge configuration. Your changes are saved automatically.

1. Select **[!UICONTROL Generate Journey]** to automatically publish the challenge and create the journey that will orchestrate your challenge delivery.

   ![Generate journey button in the top bar of the challenge editor](assets/challenge-create-generate-journey.png)

   A confirmation message appears. Click **[!UICONTROL Open Journey]** to navigate directly to the generated journey, or **[!UICONTROL Acknowledge]** to dismiss it and access the journey later.

   >[!IMPORTANT]
   >
   >Any changes to the challenge must be made in the Loyalty Challenge editor and will require you to generate a new journey. Any work done directly on the existing challenge journey will be lost if you make changes to the challenge.
   >
   >No journey is generated for challenges configured with **[!UICONTROL No end date]**, since journeys cannot run longer than 90 days. The challenge itself still runs correctly and members can still opt in and complete tasks.

1. Open the generated journey and publish it. The journey appears in **Draft** status with the name format *"Journey: [Challenge Name]"* and can be accessed from:

   * The confirmation message at the previous step — click **[!UICONTROL Open Journey]**.
   * The **challenges inventory** — use the **[!UICONTROL Journey]** column link next to the challenge.
   * The **journeys inventory** — find the journey by name.

   >[!NOTE]
   >
   >If the generated journey starts with a **Read Audience** activity, add a 60-minute [Wait](../building-journeys/wait-activity.md) activity between it and the content card before you publish the journey. Otherwise, some members may not receive the card.

   Once published, the journey starts automatically on your specified challenge start date. [Learn how to publish a journey](../building-journeys/publish-journey.md).

   ![Journeys inventory listing the generated challenge journeys in Draft status](assets/challenge-create-journey.png)

1. Once your challenge is live, monitor program KPIs, challenge results, and task-level metrics in [Loyalty performance](loyalty-performance.md). You can also monitor message delivery in the [journey report](../reports/journey-global-report-cja.md).

>[!BEGINSHADEBOX]

![Coworker icon](../start/assets/coworker-icon.png){width="20"} **Ask Coworker** - If you have access to Coworker, you can also create loyalty challenges with the **Loyalty Challenge Management** skill.

Try this prompt: *Create a challenge encouraging members to try a new seasonal beverage*

[Explore Coworker skills for Loyalty](loyalty-coworker-skills.md#loyalty-challenge-management)

>[!ENDSHADEBOX]

## How-to videos {#video}

Learn how to create and configure loyalty challenges with these step-by-step video tutorials:

**Set up a loyalty challenge** - Create and configure a new loyalty challenge

>[!VIDEO](https://video.tv.adobe.com/v/3496471?quality=12)

**Configure rewards** - Set up reward delivery and fulfillment

>[!VIDEO](https://video.tv.adobe.com/v/3496481?quality=12)

➡️ Watch how to build a challenge content card

>[!VIDEO](https://video.tv.adobe.com/v/3496529?quality=12)

➡️ Watch how to set up lifecycle messaging for a challenge

>[!VIDEO](https://video.tv.adobe.com/v/3497455?quality=12)

➡️ Watch how to publish a challenge and generate a journey

>[!VIDEO](https://video.tv.adobe.com/v/3498577?quality=12)

{{$include /help/_includes/do-not-localize/loyalty-challenges/ai-augmented-create-challenges.md}}

