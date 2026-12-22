---
title: Design Inbox
description: Design inbox list and expanded views, templates, and interaction behavior for Inbox messages in Adobe Journey Optimizer.
feature: Content Cards
topic: Content Management
role: User
level: Beginner
exl-id: 0ab71b21-0085-4a93-b319-3c960bd8f7dd
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: d0a62d3c-b79e-47e4-929e-40ef3cffa037
    internal-label: Communication channels
  - id: dc22c819-3f29-4e91-8b7d-5c6719831141
    internal-label: Content management
subfeature_v2:
  - id: bd995268-c4fc-41c8-8f09-eb370effe46e
    internal-label: Inbox channel
  - id: bc543dba-f0db-4234-b5da-877a5c1664e2
    internal-label: Content cards
role_v2:
  - id: b69b2659-1057-424e-8fc5-ed9e016dc554
    internal-label: User
level_v2:
  - id: e8ccd51f-da0d-4e3b-939b-e30d5ebb1ea5
    internal-label: Beginner
---
# Design an Inbox {#inbox-design}

>[!BEGINSHADEBOX]

**On this page:** Configure your Inbox channel's layout, capacity, unread indicators, and empty state so messages render on-brand and readable, giving targeted profiles a clear, consistent experience in light and dark modes.

>[!ENDSHADEBOX]

Inbox design governs how each message is rendered to targeted profiles within the inbox surface. The configuration encompasses the inbox template, list and expanded presentations, and read-state indicators that distinguish new messages from those already viewed.

For the complete procedure to create an inbox campaign, refer to [Create an Inbox](inbox-create.md).

1. Open the **[!UICONTROL Content]** tab of the [Inbox campaign you created](inbox-create.md).

1. Set the **[!UICONTROL Container title]**.

1. Select an inbox layout:

   * **[!UICONTROL List layout]**: shows each content card in a vertical list so profiles can scroll through messages and open them one at a time.

   * **[!UICONTROL Carousel layout]**: shows cards in a horizontal carousel so profiles can swipe or move sideways through highlights without leaving the inbox surface.
   
    ![Inbox layout options in the Inbox settings pane](assets/inbox-design-1.png)

1. Specify the inbox **capacity**, the maximum number of content cards the inbox is configured to hold.

1. Toggle **[!UICONTROL Unread settings]** and configure how unread messages are indicated:

   * **[!UICONTROL Unread icon image URL]**: Provide the image shown next to or on unread items; add a dark-mode URL so the icon stays visible and on-brand when the app or site uses a dark theme.

   * **[!UICONTROL Background colors]**: Set colors for light and, if needed, dark mode so the unread treatment matches your brand and remains readable against the inbox background.

   * **[!UICONTROL Placement]**: Use the drop-down to choose where the unread icon appears to align with your layout.

    ![Unread settings section in the Inbox settings pane](assets/inbox-design-2.png)

1. Under **[!UICONTROL Empty state]**, configure what profiles see when there are no messages to display:

   * **[!UICONTROL Message text]**: Short text that explains the inbox is empty or suggests a next step.

   * **[!UICONTROL Image URL]**: Optional illustration or graphic for light mode that reinforces the empty state instead of showing a blank area.

   * **[!UICONTROL Dark image URL]**: Optional image tuned for dark mode so the empty state looks correct without low contrast or harsh edges.

    ![Empty state settings section in the Inbox settings pane](assets/inbox-design-3.png)

1. Click the ![rail icon](assets/do-not-localize/Smock_Rail_18_N.svg) to open the preview panel and review how the empty inbox appears.

    ![Empty state preview button above the inbox preview](assets/inbox-design-5.png)

1. In the **[!UICONTROL Data]** section, click **[!UICONTROL Add meta]** to add custom key/value pairs to the payload.

1. Click the ![Dark mode preview](assets/do-not-localize/Smock_StarOutline_18_N.svg) icon to open a dark mode preview of the inbox and confirm your dark theme colors and images.

    ![Dark mode preview button above the inbox preview](assets/inbox-design-4.png)

When you are ready, review your settings and activate the campaign. After activation, you can use it with [Content cards](../content-card/create-content-card.md).

{{$include /help/_includes/do-not-localize/inbox/ai-augmented-inbox-design.md}}

