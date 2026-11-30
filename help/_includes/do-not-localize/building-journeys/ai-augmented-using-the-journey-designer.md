---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to build a journey in the Adobe Journey Optimizer journey designer by adding events, orchestration and action activities from the palette to the canvas, configuring them and adding paths, and how to use the new canvas experience to add activities, preview content, select multiple activities, copy and paste activities, and detach and join branches.

**Intents:**

* Add activities to the canvas by dragging and dropping them from the palette, by double-clicking an activity to add it at the next available step, or, in the new canvas experience, by selecting the plus (+) icon between two activities and selecting an activity from the list.
* Choose how profiles enter the journey (with an event or with a Read Audience) and, after the first event or Read Audience, combine the different activities to build multi-step cross-channel scenarios.
* Add an alternative path in case of a timeout or an error, and add several paths after event, action and wait activities.
* In the new canvas experience, select multiple activities and run a bulk action on them (Copy, Delete or Save as journey fragment), and paste copied activities by selecting the plus (+) icon and selecting Paste from the dropdown.
* In the new canvas experience, preview, directly on the canvas, the content of every Action activity with a channel selected, and select a thumbnail to see an activity more closely, where you can switch between treatments and variants when the activity uses personalization.
* In the new canvas experience, detach a branch to disconnect it from the rest of the journey without deleting it, and join it back later to reconnect it at a different point.

**Glossary:**

* **Palette** *(product-specific)*: Located on the left-hand side of the screen. All available activities are sorted into the Events, Orchestration and Actions categories, and you can expand or collapse each category by selecting its name.
* **Canvas** *(product-specific)*: The central zone in the journey designer, where you drop your activities and configure them. Adobe Journey Optimizer includes it as an omnichannel orchestration canvas that allows marketers to harmonize marketing outreach with one-to-one customer engagement. The activities are sequenced: when an activity is finished, the flow continues and processes the next activity.
* **Activity configuration pane** *(product-specific)*: Opens on the right-hand side when you select an activity in the canvas to configure it. You fill in the required fields, delete the activity with the Delete icon, and select Cancel to cancel the modifications or Ok to confirm. You can also delete one or several selected activities with the backspace key, and the escape key closes the pane.
* **Show read-only fields** *(product-specific)*: Icon at the top left of the activity configuration pane that shows the read-only fields, which are hidden by default. This setting applies to all activities in all journeys.
* **Show only available items** *(product-specific)*: Filter of the Filter items icon that hides or displays unavailable elements in the palette, for example the events that use a different namespace than the ones used in your journey. By default, unavailable items are hidden; when displayed, they appear greyed out.
* **Show only recent items** *(product-specific)*: Filter that displays only the last five events and actions used, in addition to out-of-the-box ones. It is specific to each user. By default, all items are displayed.
* **Toolbar**: Located in the top right corner of the canvas; it allows you to show or hide the grid, zoom in or out and download a screenshot of the canvas. In the new canvas experience, its icons are Expand all, Download canvas image, Share feedback, Multiple selection (switches to selection mode to select multiple activities), Rotate (changes the orientation of the canvas layout), Fit to screen (adjusts the zoom level to fit the entire journey in view), Zoom out and Zoom in.
* **Validate** *(product-specific)*: For a Draft journey, the button in the journey header that runs configuration checks before testing, simulation, a dry run, publication, or an approval request. It replaces Publish until the journey has a current, passed validation.
* **New canvas experience** *(product-specific)*: A new user interface for the journey canvas, built to scale with your most complex use cases: Performance (handles large journeys with many steps and branches efficiently), Automatic layout (automatically organizes activities for better readability) and Guided authoring (a structured authoring experience). Newly created journeys use it. For journeys created before this change, the New experience button in the journey canvas switches to it, and the Old experience button reverts to the old experience.
* **Content preview** *(product-specific)*: In the new canvas experience, renders the content of every Action activity with a channel selected right on the canvas, as a thumbnail, when you select the Expand all (eye) icon in the canvas toolbar. The preview adapts to each channel; for example, mobile messages display in a device mockup. It is available when you design a journey, during a simulation and in test mode.
* **Events**: Events are what trigger a personalized journey, such as an online purchase. When a journey starts with an event, it is triggered when the event is received, and each person then follows, individually, the next steps defined in the journey; no two individuals are moving along at the same rate or along the same path. Events are configured beforehand.
* **Reaction** *(product-specific)*: An event added after a message to react to tracking data related to the message.
* **Audience Qualification** *(product-specific)*: An event activity that makes individuals enter or move forward in a journey based on Adobe Experience Platform audience entrances and exits.
* **Read Audience** *(product-specific)*: The orchestration activity that sets your journey to listen to an Adobe Experience Platform audience.
* **Journey Fragments** *(product-specific)*: Reusable sets of pre-built journey nodes inserted directly into the canvas, so that teams avoid rebuilding the same logic, such as eligibility checks, channel routing, or welcome sequences, from scratch.
* **Orchestration activities**: Different conditions that help determine the next step in the journey. Besides Read Audience and Journey Fragments, they allow you to add conditions to define several paths, set a waiting time before executing the next activity, or end your journey.
* **Actions**: Actions are what you want to happen as a result of some kind of trigger, like sending a message. They are the piece of journey that the customer experiences, such as an email, mobile or Push message, or a third-party action such as a Slack message. The Action activity with a channel selected allows you to include a message designed in Journey Optimizer, and custom actions send messages with third-party systems.
* **Alternative path** *(product-specific)*: A path added after a Condition or Action activity when you select the Add an alternative path in case of a timeout or an error box in the activity properties, to define a fallback action in case of an error or timeout. The timeout duration is defined by Admin users in the journey properties.

**Guardrails:**

* When starting a new journey, elements that cannot be dropped in the canvas as the first step are hidden: all actions, the condition activity, the wait and the reaction.
* Only events and actions are filtered by the Search field.
* You can add several events in a journey as long as they use the same namespace.
* Only event and wait activities can be set in parallel. If several events are set in parallel, the chosen path is the one of the first event happening.
* In the new canvas experience, Detach edge only appears where detaching makes sense. For example, it is not available on an edge whose target is an End activity shared by more than one branch.
* You can only copy/paste activities within the same instance.
* You cannot copy/paste an event if the destination journey has an event that uses a different namespace.
* Pasted activities may reference data that do not exist in the destination journey. Always check for errors and make the required adjustments.
* You cannot undo an action: to delete pasted activities, you need to select and delete them. Therefore, make sure you only select the activities you need before copying them.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Platform
* Canonical name: new canvas experience — variants: new journey canvas experience, new experience
* Synonyms: "activity" = "node"
* Do not confuse: "Disconnected" ≠ "Branches" (the two lists of the Join section in the plus (+) dropdown): the Disconnected list holds branches not yet connected anywhere in the journey; the Branches list holds branches already used elsewhere in the journey.

**FAQ:**

* **How can profiles enter a journey?** There are two possibilities. When the journey starts with an event, individuals enter the journey unitarily in real-time, and messages included in the journey are sent to the person currently flowing into the journey. When the journey starts with a Read Audience, all individuals belonging to the specified Adobe Experience Platform audience enter the journey, and messages are sent to the individuals belonging to the audience.
* **Why does the list opened from the plus (+) icon not show every activity of the palette?** In the new canvas experience, the list automatically filters to show only the activities that can be added at that specific location in your journey. To see every activity regardless of location, select the Filter items icon and clear the Show only available items option.
* **Is a detached branch deleted?** No. In the new canvas experience, detaching reconnects the edge to a new End activity, capping the chain above the detach point. The detached activity, along with anything downstream of it, is not deleted: it becomes its own disconnected branch on the canvas that you can reuse later.
* **When are the buttons in the top right corner displayed?** Depending on the journey's status, you can perform different actions with the buttons available in the top right corner: Publish, Duplicate, Delete, Test mode, Manage access, Alerts. These buttons appear when no activity is selected, and some buttons appear contextually. The test mode log button appears when test mode is activated.
* **Can I copy activities from a journey that is in read-only?** Yes. You can copy activities from any journey, even ones that are in read-only. You can also copy/paste across different tabs and browsers, and select any activity, even ones that are not linked; linked activities stay linked after being pasted. In the new canvas experience, you can paste activities in the same order they were copied, and they maintain their configuration.
* **Is the content preview personalized?** Each context shows content the way it applies at that stage. When you design a journey, the preview shows the content you authored for each activity. During a simulation, it shows the content rendered for the selected test user, reflecting the personalization values and the path that user follows through the journey. In test mode, the content is visible, but it is not personalized for the test profile you target.

**Troubleshooting:**

* **Warning displayed in the canvas when two activities are disconnected:** place your cursor on the warning icon to display the error message. To fix the issue, move the disconnected activity and connect it to the previous activity. If you are using the new canvas experience, see Join and detach branches instead.

**Examples:**

* Reaction event: send another message if the individual opened the previous message or clicked inside it.
* Audience Qualification event: make all new silver customers enter a journey and send personalized messages.
* Alternative path: if an email takes too long to be sent or is in error, you can decide to send a push notification.

**Best practices:**

* When listening to an event, it is recommended that you do not wait for the event indefinitely; it is not mandatory, just a best practice. To listen to one or several events only during a certain time, place one or several events and a wait activity in parallel.

**Related pages:**

* For journey validation: Learn about journey validation (building-journeys/publish-journey.md)
* To run a simulation: Learn how to run a simulation (building-journeys/simulate-journey.md)
* For events: Learn more about events (event/about-events.md)
* For the Read Audience activity: Learn more about the Read Audience activity (building-journeys/read-audience.md)
* To generate and target audiences in Journey Optimizer: About Adobe Experience Platform audiences (audience/about-audiences.md)
* For journey events: Learn more about journey events (building-journeys/about-journey-activities.md)
* For reaction events: Learn more about reaction events (building-journeys/reaction-events.md)
* For the Audience Qualification event activity: Audience Qualification events (building-journeys/audience-qualification-events.md)
* For Journey Fragments: Learn more about Journey Fragments (building-journeys/journey-fragments.md)
* For orchestration activities: Learn more about orchestration activities (building-journeys/about-journey-activities.md)
* To include a message designed in Journey Optimizer: Learn more about the channel action activities (building-journeys/journey-action.md)
* To send messages with third-party systems: Learn more about custom actions (building-journeys/about-journey-activities.md)
* For the timeout duration defined by Admin users: journey properties (building-journeys/journey-properties.md)
* To listen to one or several events only during a certain time: General events (building-journeys/general-events.md)

**Personas:**

* **marketer:** Can drag and drop activities from the palette into the canvas, or double-click an activity to add it at the next available step. Can start the journey with an event or a Read Audience, then combine the different activities to build multi-step cross-channel scenarios. Can select the Add an alternative path in case of a timeout or an error box in the properties of a Condition or Action activity. Can select the Validate button of a Draft journey to run configuration checks before testing, simulation, a dry run, publication, or an approval request. Can, in the new canvas experience, add an activity by selecting the plus (+) icon between two activities and selecting it from the list. Can, in the new canvas experience, select the Expand all (eye) icon to preview the content of every Action activity with a channel selected. Can, in the new canvas experience, select multiple activities and run the Copy, Delete or Save as journey fragment bulk action on them. Can, in the new canvas experience, detach a branch without deleting it and join it back later to reconnect it at a different point. The page states that, when starting a new journey, all actions, the condition activity, the wait and the reaction are hidden. Where: "Design your journey".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Drag and drop an activity from the palette into the canvas.
* **Success check:** Selecting the activity in the canvas opens the activity configuration pane on the right-hand side.
* **Next:** Validating a Draft journey before testing, simulation, a dry run, publication, or an approval request: Learn about journey validation (building-journeys/publish-journey.md); Including a message designed in Journey Optimizer in the journey: Learn more about the channel action activities (building-journeys/journey-action.md)

+++

<!-- ai-section-version: 1 | source-hash: d83e2207 -->
