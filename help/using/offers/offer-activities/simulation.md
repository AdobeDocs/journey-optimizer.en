---
solution: Journey Optimizer, Experience Platform
product: Journey Optimizer
title: Create simulations
description: Learn how to simulate which offers will be delivered for a given placement in order to validate your decisioning logic
badge: label="Legacy" type="Informative"
feature: Decision Management
topic: Integrations
role: User
level: Intermediate
exl-id: da9e898b-8e5d-43da-9226-5c9ccb78e174
version: Journey Orchestration
TQID: 'https://experienceleague.adobe.com/8ukemQq3fMq5LCEGdkLlHYj0iZXatFD32-BIeAPYTGA'
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
  - id: edbd1a0e-46c8-49da-8c10-dba9ec80bba9
    internal-label: Experience Platform
feature_v2:
  - id: ad78185d-8f79-40ad-9bad-cbde74af74ee
    internal-label: Guardrails and limitations
  - id: a4cb03e1-327e-499d-9de8-e0c0db8a63a2
    internal-label: Decision capabilities
  - id: a984631b-2bae-4860-9b15-69c41a799dcb
    internal-label: APIs and SDKs
subfeature_v2:
  - id: a7a194a0-75e2-4913-8a83-14714fbf68e6
    internal-label: Decisioning API
  - id: eb547372-2a95-4d13-b0fd-f720c9895880
    internal-label: Edge Decisioning
  - id: b4e198c6-7f7a-437c-9abd-3255b73e0994
    internal-label: Decision management limitations
role_v2:
  - id: b69b2659-1057-424e-8fc5-ed9e016dc554
    internal-label: User
level_v2:
  - id: b5a62a22-46f7-4f0d-b151-3fc640bef588
    internal-label: Intermediate
topic_v2:
  - id: a004cc84-67b9-4a33-a3a7-8ec7273ef4dc
    internal-label: Metadata
  - id: c1579802-ddd4-4214-8a91-97b2066abe11
    internal-label: Troubleshooting
---
# Create simulations {#create-simulations}

>[!IMPORTANT]
>
>This page covers simulations for the legacy **Decision Management** capability. If you are using the new **Decisioning** capability, refer to [Get started with Decisioning](../../experience-decisioning/gs-experience-decisioning.md).
>
>Not sure which capability you are using? [Compare Decision management and Decisioning](../../experience-decisioning/gs-decision.md).

>[!CONTEXTUALHELP]
>id="ajo_decisioning_simulation"
>title="Simulate offer decisions"
>abstract="Simulation allows you to simulate which offers will be delivered to a test profile for a given placement. This enables you to test and refine various versions of your offers with no impact on the targeted recipients."

## About simulation {#about-simulation}

To validate your decisioning logic, you can simulate which offers will be delivered to a test profile for a given placement.

<!--Simulation allows you to view the results of offer decisions as a selected profile.-->

This enables you to test and refine various versions of your offers with no impact on the targeted recipients.

>[!NOTE]
>
>This capability simulates a single request to the [!DNL Decisioning] API. Learn more about [Deliver offers using the Decisioning API](../api-reference/offer-delivery-api/decisioning-api.md).

To access this feature, select the **[!UICONTROL Simulation]** tab from the **[!UICONTROL Decision management]** > **[!UICONTROL Offers]** menu.

![Offers screen with the Simulation tab and the Decision management > Offers menu item highlighted; the empty tab shows Test profile, Manage profile, Settings and Add decision scope.](../assets/offers_simulation-tab.png)

>[!NOTE]
>
>As simulation does not generate any decision event, the [capping](../offer-library/add-constraints.md#capping) count is not impacted.

<!--
➡️ [Discover this feature in video](#video)
-->

## Select test profiles {#select-test-profiles}

>[!CONTEXTUALHELP]
>id="ajo_decisioning_simulation_test_profile"
>title="Add test profiles"
>abstract="You can add a test profile by selecting an identity namespace and a corresponding identity value. You must have test profiles already available to be able to use them for simulation."

First you need to select the test profiles that you are going to use for simulation. 

>[!CAUTION]
>
>You must have test profiles available to simulate which offers will be delivered to them. Learn how to [create test profiles](../../audience/creating-test-profiles.md).

1. Click **[!UICONTROL Manage profile]**.

    ![Simulation tab with the Manage profile button highlighted next to the empty Test profile drop-down, the cursor on the button.](../assets/offers_simulation-manage-profile.png)

1. Select the identity namespace you want to use to identify test profiles. In this example, we will use the **Email** namespace.

    >[!NOTE]
    >
    >An identity namespace defines the context of an identifier such as an email address or CRM ID. Learn more about Adobe Experience Platform identity namespaces [in this section](../../audience/get-started-identity.md){target="_blank"}.

1. Enter the identity value and click **[!UICONTROL View]** to list the available profiles.

    ![Add profile dialog with the Email identity namespace and an identity value entered, the cursor on the View button, and one matching profile listed in the results table.](../assets/offers_simulation-add-profile.png)

1. Add other profiles if you want to test different profile data, and save your selection.

    ![Add profile dialog listing five test profiles with full name, ID, email, job title, loyalty tier, loyalty points and gender columns, the cursor on the Save button.](../assets/offers_simulation-save-profiles.png)

1. Once added, all profiles are listed in the drop-down list under **[!UICONTROL Test profile]**. You can switch between the saved test profiles to display the results for each selected profile.

    ![Test profile drop-down open on the Simulation tab, listing five saved test profiles with one checked, next to Manage profile, Profile details, Settings and View results.](../assets/offers_simulation-saved-profiles.png)

    >[!NOTE]
    >
    >The profiles selected will remain listed as test profiles in the **[!UICONTROL Simulation]** tab from session to session until they are removed using **[!UICONTROL Manage profile]**.

1. You can click the **[!UICONTROL Profile details]** link to display the selected profile data.

## Add decision scopes {#add-decision-scopes}

Now select the offer decisions that you want to simulate on your test profiles.

1. Select **[!UICONTROL Add decision scope]**.

    ![Empty Simulation tab with the Add decision scope button highlighted at the bottom, the cursor on the button.](../assets/offers_simulation-add-decision.png)

1. Select a placement from the list.

    ![Add decision scope dialog with the Placement drop-down open and listing the available placements, and the Open offer decisions link at the top right.](../assets/offers_simulation-add-decision-scope.png)

1. The available decisions are displayed.

    * You can use the search field to refine the selection.
    * You can click the **[!UICONTROL Open offer decisions]** link to open the list of all the decisions that you created. Learn more about [decisions](create-offer-activities.md).
    
    Select the decision of your choice and click **[!UICONTROL Add]**.

    ![Add decision scope dialog with a placement selected and one decision listed with start date, end date, offer collection and last modified date; the decision is checked and the cursor is on the Add button.](../assets/offers_simulation-add-decision-scope-add.png)

1. The decision scope you just defined displays in the main workspace.

    You can adjust the number of offers that you want to request. For example, if you select 2, the best 2 offers will display for this decision scope.

    ![Decision scopes list with one decision, its placement and the Request offer field set to 2 and highlighted.](../assets/offers_simulation-request-offer.png)

    >[!NOTE]
    >
    >You can request up to 30 offers.

1. Repeat the steps above to add as many decisions as you need.

    ![Decision scopes list with one decision and the Add decision button highlighted at the top right, the cursor on the button.](../assets/offers_simulation-add-more-decisions.png)

    >[!NOTE]
    >
    >Even if you define several decision scopes, only one API request is simulated.

## Define simulation settings {#define-simulation-settings}

To edit the default settings for your simulations, follow the steps below.

1. Click **[!UICONTROL Settings]**.

    ![Simulation tab with one decision scope added and the Settings button highlighted next to the View results button, the cursor on Settings.](../assets/offers_simulation-settings.png)

1. In the **[!UICONTROL Deduplication]** section, you can choose to allow duplicate offers across decisions and/or placements. It means that multiple decisions/placements may get assigned the same offer.

    ![Settings dialog with the Deduplication section highlighted, showing the switches Deduplication of offers across decisions and Deduplication of offers across placements both turned on.](../assets/offers_simulation-settings-deduplication.png)

    >[!NOTE]
    >
    >By default, all Deduplication flags are enabled for simulation, which means that the decision engine allows duplicates and thus can make the same proposition across multiple decisions/placements. Learn more about the [!DNL Decisioning] API request properties in [this section](../api-reference/offer-delivery-api/decisioning-api.md).

1. In the **[!UICONTROL Response format]** section, you can choose to include metadata in the code view. Check the corresponding option, and select the metadata of your choice. They will be displayed in the request and response payloads when selecting **[!UICONTROL View code]**. Learn more in the [View simulation results](#simulation-results) section.

    ![Settings dialog showing the Simulation response format section with the Include metadata in code view switch on and seven options checked: Decision name, Offer name, Offer attributes, Offer priority, Placement name, Channel type and Content type.](../assets/offers_simulation-settings-response-format.png)

    >[!NOTE]
    >
    >When turning on the option, all items are selected by default.

1. Click **[!UICONTROL Save]**.

>[!NOTE]
>
>Currently for simulation data you can only use the **[!UICONTROL Hub]** API.

<!--
In the **[!UICONTROL API for simulation]** section, select the API you want to use: **[!UICONTROL Hub]** or **[!UICONTROL Edge]**.
Hub and Edge are two different end points for simulation data.

In the **[!UICONTROL Context data]** section, you can add as many elements as needed.

    >[!NOTE]
    >
    >This section is hidden if you select Edge API in the section above. Hub allows the use of Context data, Edge does not.

Context data allows the user to add contextual data that could affect the simulation score.
For instance, let's say the customer has an offer for a discount on ice cream. In the rules for that offer, it can have logic that would rank it higher when the temperature is above 80 degrees. In simulation, the user could add context data: temperature=65 and that offer would rank lower, of they could add temperature=95 and that would rank higher.
-->

## View simulation results {#simulation-results}

Once you have added a decision scope and selected a test profile, you can view the results.

1. Click **[!UICONTROL View results]**.

    ![Simulation tab with two decision scopes listed and the View results button highlighted at the top right, the cursor on the button.](../assets/offers_simulation-view-results.png)

1. The best available offer(s) are displayed according to the selected profile for each decision.

    Select an offer to display its details.

    ![Simulation results listing the best offers under each decision scope with name, type and score columns, and the Offer information panel open on the right for the selected offer.](../assets/offers_simulation-offer-details.png)

1. Click **[!UICONTROL View code]** to display the request and response payloads. [Learn more](#view-code)

1. Select another profile from the list to display the results of the offer decisions for a different test profile.

1. You can add, remove or update the decision scopes as many times as needed.

>[!NOTE]
>
>Each time you change profiles or update decision scopes, you need to refresh the results using the **[!UICONTROL View results]** button.

## View code {#view-code}

1. Use the **[!UICONTROL View code]** button to display the request and response payloads.

    ![Simulation results with the View code button highlighted next to Settings and View results, the cursor on it, and the Offer information panel open on the right.](../assets/offers_simulation-view-code.png)

    The code view shows the developer information for the current user. By default, the **[!UICONTROL Response payload]** is displayed.

    ![Developer information dialog with the Request payload tab selected, showing a curl POST command with headers and a JSON body that contains proposition requests and profile identity data.](../assets/offers_simulation-request-payload.png)

1. Click **[!UICONTROL Response payload]** or **[!UICONTROL Request payload]** to navigate between the two tabs.

    ![Developer information dialog with the Request payload and Response payload tabs highlighted, the Response payload tab selected, showing a JSON response with propositions, activity, placement and fallback entries.](../assets/offers_simulation-response-payload.png)

1. To use the request payload outside of [!DNL Journey Optimizer] - for troubleshooting purpose for example, copy it using the **[!UICONTROL Copy to clipboard]** button on top of the code view.

    ![Request payload in the Developer information dialog with the Copy to clipboard icon highlighted at the top right of the code block and its tooltip displayed.](../assets/offers_simulation-copy-payload.png)
    
    <!--You cannot copy the response payload. ACTUALLY YES YOU CAN > to confirm with PM/dev? -->

    >[!NOTE]
    >
    >When copying the request or response payloads into your own code, make sure you replace {USER_TOKEN} and {API_KEY} with valid values. Learn how to retrieve these values in the [Adobe Experience Platform APIs](https://experienceleague.adobe.com/docs/experience-platform/landing/platform-apis/api-authentication.html){target="_blank"} documentation.

{{$include /help/_includes/do-not-localize/offers/ai-augmented-offer-activities-simulation.md}}
