---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how the Destinations channel lets you activate or remove profiles in a destination audience from journeys and campaigns, by configuring the destination in [!DNL Adobe Experience Platform], creating a Destinations channel configuration, and adding the Destination action.

**Intents:**

* Understand the three setup steps of the Destinations channel
* Configure a Facebook Custom Audiences destination in [!DNL Adobe Experience Platform] using the **[!UICONTROL People lists]** option
* Create a Destinations channel configuration in **[!UICONTROL Administration]** / **[!UICONTROL Channels]**
* Add the Destination action to a journey or to a campaign and choose **[!UICONTROL Activate]** or **[!UICONTROL Remove]**
* Understand which reporting is available for the Destination action in [!DNL Journey Optimizer]

**Glossary:**

* **Destinations channel**: A channel that lets you activate or remove profiles in a destination audience as part of a journey or campaign *(product-specific)*
* **Destinations channel configuration**: A configuration created in [!DNL Journey Optimizer] that points to the destination; each configuration creates and uses a Facebook audience *(product-specific)*
* **[!UICONTROL People lists]**: The data type in [!DNL Adobe Experience Platform] that destinations must have to be used in [!DNL Journey Optimizer]; selected from the filters pane to display the available destinations *(product-specific)*
* **[!UICONTROL Marketing action]**: An option selected in the channel configuration to associate consent policies with audience activation using that configuration *(product-specific)*
* **[!UICONTROL Destination]** action: The action type added to a journey or campaign that adds profiles to, or removes profiles from, destination audience membership *(product-specific)*
* **[!UICONTROL Activate]** and **[!UICONTROL Remove]**: The two choices in the Destination action; **[!UICONTROL Activate]** the profile into the destination, or **[!UICONTROL Remove]** the profile from the destination *(product-specific)*

**Guardrails:**

* The Destinations channel is available in Limited Availability for organizations with both [!DNL Real-Time CDP] and [!DNL Journey Optimizer].
* The Destinations channel is available across [!DNL Journey Optimizer] journeys and campaigns, except Orchestrated campaigns.
* The initial release supports Facebook Custom Audiences destinations only.
* Only destinations available with the **[!UICONTROL People lists]** data type in [!DNL Adobe Experience Platform] can be used in [!DNL Journey Optimizer]. Currently, only the **Facebook Custom Audiences** destination is available.
* The destination setup follows the same flow as the standard Facebook destination, but it does not include an **[!UICONTROL Audience]** step because the audience is supplied later by the [!DNL Journey Optimizer] journey or campaign.
* The destination must be created and configured in [!DNL Adobe Experience Platform] before the Destinations channel is configured in [!DNL Journey Optimizer].
* If the same channel configuration is used in multiple journeys or campaigns, profiles are added to and removed from the same Facebook audience. Two separate channel configurations create and use two separate Facebook audiences.
* In a journey, start with an Event or a Read Audience activity before adding the **[!UICONTROL Action]** activity.
* Facebook-specific reporting, such as delivery or audience performance in Facebook, is not available in [!DNL Journey Optimizer] reports.

**Terminology:**

* Canonical name: Destinations channel
* Do not confuse: Destinations channel (the channel) ≠ Destinations channel configuration (the configuration created in **[!UICONTROL Administration]** / **[!UICONTROL Channels]** that points to the destination) ≠ **[!UICONTROL Destination]** action (the action added to a journey or campaign)
* Do not confuse: **[!UICONTROL Activate]** (the profile is added into the destination) ≠ **[!UICONTROL Remove]** (the profile is removed from the destination)
* Do not confuse: [!DNL Journey Optimizer] reports (show the number of profiles processed by the Destination action) ≠ Facebook reporting (used to view Facebook-specific metrics)

**FAQ:**

* **Q: Which destinations can I use with the Destinations channel?** — Only Facebook Custom Audiences destinations are supported in the initial release, and only destinations available with the **[!UICONTROL People lists]** data type can be used.
* **Q: Is the Destinations channel available in Orchestrated campaigns?** — No. It is available across journeys and campaigns, except Orchestrated campaigns.
* **Q: What happens if I use the same channel configuration in several journeys or campaigns?** — Profiles are added to and removed from the same Facebook audience. Two separate channel configurations create and use two separate Facebook audiences.
* **Q: Why does the destination setup not include an Audience step?** — The audience is supplied later by the [!DNL Journey Optimizer] journey or campaign.
* **Q: Where can I see Facebook-specific metrics?** — Use Facebook reporting. [!DNL Journey Optimizer] reports show the number of profiles processed by the Destination action.

**Personas:**

* **marketer:** Can add the Destination action to a journey or a campaign and choose Activate to add the profile into the destination or Remove to take the profile out of it. In a journey, start with an Event or a Read Audience activity, add an Action activity, and select Destination as the action type. In a campaign, open the Actions tab, add a Destination action, enter an Action name, and select the Destination channel configuration. Can also create a Destinations channel configuration under Administration / Channels and select Marketing actions to associate consent policies. The page states that the Destinations channel is available across journeys and campaigns, except Orchestrated campaigns. Where: "Add the destination to a journey or campaign".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Create and configure the Facebook Custom Audiences destination in Adobe Experience Platform by selecting the People lists option from the filters pane and selecting Configure new destination.
* **Success check:** Journey Optimizer reports show the number of profiles processed by the Destination action. Facebook-specific metrics, such as delivery or audience performance, are not in these reports and are viewed in Facebook reporting.
* **Previous:** Start your journey with an Event activity before adding the Action activity: Event (building-journeys/general-events.md); Start your journey with a Read Audience activity before adding the Action activity: Read Audience (building-journeys/read-audience.md)
* **Next:** After configuring the Destinations action, complete the remaining configuration of your journey: journey (building-journeys/journey-gs.md); After configuring the Destinations action, complete the remaining configuration of your campaign: campaign (campaigns/create-campaign.md)

+++

<!-- ai-section-version: 1 | source-hash: e9dd594d -->
