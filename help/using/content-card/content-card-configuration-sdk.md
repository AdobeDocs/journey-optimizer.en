---
title: Content cards configuration Web SDK
description: Configure content cards support in Web SDK
feature: Channel Configuration, Content Cards
topic: Content Management
role: Admin
level: Experienced
exl-id: bb67b55f-2eac-4775-a9f5-78288009477e
TQID: 'https://experienceleague.adobe.com/g6SvbQdYTKgvcbEggw4RmjGY-25x7Abm-byZ4UqT4NE'
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: d556b755-390a-43f0-be32-a08cf6236126
    internal-label: Configuration
  - id: d0a62d3c-b79e-47e4-929e-40ef3cffa037
    internal-label: Communication channels
  - id: a984631b-2bae-4860-9b15-69c41a799dcb
    internal-label: APIs and SDKs
  - id: dc22c819-3f29-4e91-8b7d-5c6719831141
    internal-label: Content management
subfeature_v2:
  - id: cf64c7f6-7428-4ae5-b158-8df9771f38f4
    internal-label: Channel configurations
  - id: bc543dba-f0db-4234-b5da-877a5c1664e2
    internal-label: Content cards
  - id: c96d2aa5-76a2-443d-8d23-5de95577c909
    internal-label: Mobile SDK
  - id: 3c5473a1-8c61-58ed-83fe-e928ccbe0743
    internal-label: Channel Configuration
role_v2:
  - id: c66ffd68-0f65-42bb-aa23-b4020f12e0bd
    internal-label: Admin
level_v2:
  - id: d378ca77-2da1-4f39-ad92-1917fe974a38
    internal-label: Experienced
topic_v2:
  - id: e0eb8757-182f-49f3-94a4-1587d16f5094
    internal-label: Personalization
---
# Configure content cards support in Web SDK {#content-card-configuration-sdk}

>[!BEGINSHADEBOX]

**On this page:** Set up and run the sample that fetches and renders content cards with the Adobe Experience Platform Web SDK so you can deliver client-side personalized content on your web pages.

>[!ENDSHADEBOX]

This sample showcases how to retrieve Content Cards from Adobe Journey Optimizer (AJO) using Adobe Experience Platform. By leveraging the [Adobe Experience Platform Web SDK](https://experienceleague.adobe.com/en/docs/experience-platform/web-sdk/home), the personalization content is fetched and rendered entirely on the client side.

Upon the initial page load, the page displays its default state. However, if you interact with the **Deposit Funds** or **Share on social media** buttons, additional content cards will appear. These cards are triggered by client-side conditions, ensuring they are displayed only when specific actions are taken.

![Sample web page in its default state with two content cards](assets/content-card-web-1.png)

## Running the sample {#run-sample}

>[!PREREQUISITES]
>
>You need to install node and npm. [Refer to this documentation](https://docs.npmjs.com/downloading-and-installing-node-js-and-npm)
>
>To use disqualification rules with content cards, Web SDK version 2.28.0 or later is required.
>
>To disqualify a card when the user dismisses it without calling the `evaluateRulesets` command, Web SDK version 2.37.0 or later is required. [Learn more](#dismiss-content-cards)


To run the content card sample locally over HTTPS, follow these steps:

1. Set up local SSL certificates for HTTPS. These samples require locally signed SSL certificates to serve content over HTTPS:

    1. Install `mkcert` on your computer.

    1. After installation, run `mkcert -install` to install the `mkcert root` certificate.

1. Clone the repository to your local machine.

1. Open a terminal and navigate to the sample's folder.

1. Install the required dependencies by running `npm install`.

1. Start the application by running `npm start`.

1. Open your web browser and go to `https://localhost`.

## How it works {#setup}

To fetch and display content cards in the sample using the Web SDK, follow these steps:

1. Include and configure the [Web SDK](https://experienceleague.adobe.com/en/docs/experience-platform/web-sdk/home) on the page using settings from the `.env` file in the sample folder.

    ```
    <script src="https://cdn1.adoberesources.net/alloy/2.18.0/alloy.min.js" async></script>
    alloy("configure", {
        defaultConsent: "in",
        edgeDomain: "{{edgeDomain}}",
        edgeConfigId: "{{edgeConfigId}}",
        orgId:"{{orgId}}",
        debugEnabled: false,
        personalizationStorageEnabled: true,
        thirdPartyCookiesEnabled: false
    });
    ```

1. Use the `sendEvent` command to fetch personalized content.

    ```
    alloy("sendEvent", {
        renderDecisions: true,
        personalization: {
            surfaces: ["web://alloy-samples.adobe.com/#content-cards-sample"],
        },
    });
    ```

1. Subscribe to content cards for a specific surface using the `subscribeRulesetItems` command. Each time rulesets are evaluated, handle the result object in the callback, which will contain `propositions` with content card data.

    ```
    const contentCardManager = createContentCardManager("content-cards");

    alloy("subscribeRulesetItems", {
        surfaces: ["web://alloy-samples.adobe.com/#content-cards-sample"],
        schemas: ["https://ns.adobe.com/personalization/message/content-card"],
        callback: (result, collectEvent) => {
            const { propositions = [] } = result;
            contentCardManager.refresh(propositions, collectEvent);
        },
    });
    ```

1. Manage rendering of content cards and send `interact` and `display` events using the `contentCardsManager` object found in `script.js`. Extract, sort, and process content cards from the received propositions.

    ```
    const createContentCard = (proposition, item) => {
        const { data = {}, id } = item;
        const {
            content = {},
            meta = {},
            publishedDate,
            qualifiedDate,
            displayedDate,
        } = data;

        return {
            id,
            ...content,
            meta,
            qualifiedDate,
            displayedDate,
            publishedDate,
            getProposition: () => proposition,
        };
    };

    const extractContentCards = (propositions) =>
        propositions
            .reduce((allItems, proposition) => {
            const { items = [] } = proposition;

            return [
                ...allItems,
                ...items.map((item) => createContentCard(proposition, item)),
            ];
        }, [])
        .sort(
            (a, b) =>
                b.qualifiedDate - a.qualifiedDate || b.publishedDate - a.publishedDate
        );

    const contentCards = extractContentCards(propositions);
    ```

1. Render the content cards based on the details defined for each campaign. Each card includes a `title`, `body`, `imageUrl`, and other custom data values.

    ```
    const renderContentCards = () => {
        const contentCardsContainer = document.getElementById(containerElementId);
        contentCardsContainer.addEventListener("click", handleContentCardClick);

        let contents = "";

        contentCards.forEach((card) => {
            const { id, title, body, imageUrl, meta = {} } = card;
            const { buttonLabel = "" } = meta;

            contents += `
                <div class="col">
                    <div data-id="${id}" class="card h-100">
                        <img src="${imageUrl}" class="card-img-top" alt="...">
                        <div class="card-body d-flex flex-column">
                            <h5 class="card-title">${title}</h5>
                            <p class="card-text">${body}</p>
                            <a href="#" class="mt-auto btn btn-primary">${buttonLabel}</a>
                        </div>
                    </div>
                 </div>
             `;
        });

        contentCardsContainer.innerHTML = contents;
        collectEvent(
            "display",
            contentCards.map((card) => card.getProposition())
         );
    };
    ```

1. When the `subscribeRulesetItems` callback is invoked, a convenience function called `collectEvent` is also provided. This function is used to send Experience Edge events to track interactions, displays, and other user actions. In this sample, `collectEvent` tracks when a content card is clicked. Additionally, if the button on the content card is clicked, the browser is directed to the `actionUrl` specified by the campaign.

    ```
    const handleContentCardClick = (evt) => {
        const cardEl = evt.target.closest(".card");

        if (!cardEl) {
            return;
        }

        const isAnchor = evt.target.nodeName === "A";
        const card = contentCards.find((card) => card.id === cardEl.dataset.id);

        if (!card) {
            return;
        }

        collectEvent("interact", [card.getProposition()]);

        if (isAnchor) {
            evt.preventDefault();
            evt.stopImmediatePropagation();
            const { actionUrl } = card;
            if (actionUrl && actionUrl.length > 0) {
                window.location.href = actionUrl;
            }
        }
    };
    ```

## Key Observations {#key-observations}

### personalizationStorageEnabled 

The `personalizationStorageEnabled` option is set to `true` in the `configure` command. This ensures that previously qualified content cards are stored and continue to be displayed across user sessions.

### Triggers

Content cards support custom triggers evaluated on the client side. When a trigger rule is met, additional content cards are displayed. This sample uses four different campaigns, one for each content card, all sharing the same surface: `web://alloy-samples.adobe.com/#content-cards-sample`. The table below outlines the trigger rules for each campaign and how to satisfy them.

<table>
    <tr>
        <th>Trigger rule</th>
        <th>Card</th>
        <th>How to satisfy the trigger rule</th>
    </tr>
    <tr>
        <td>None</td>
        <td><img src="assets/content-card-web-2.png" alt="Content card titled New Episode! with a Listen now button"></td>
        <td>sendEvent command. No client side rule to satisfy.</td>
    </tr>
    <tr>
        <td>None</td>
        <td><img src="assets/content-card-web-3.png" alt="Content card titled Did you know? with a Learn more button"></td>
        <td>sendEvent command. No client side rule to satisfy.</td>
    </tr>
    <tr>
        <td><img src="assets/content-card-web-4.png" alt="Trigger rule with Manual trigger and Custom trait action equals deposit-funds"></td>
        <td><img src="assets/content-card-web-5.png" alt="Content card titled Start investing with a Download free e-book button"></td>
        <td><img src="assets/content-card-web-6.png" alt="evaluateRulesets command with decisionContext action set to deposit-funds"></td>
    </tr>
    <tr>
        <td><img src="assets/content-card-web-7.png" alt="Trigger rule with Manual trigger and Custom trait action equals social-media"></td>
        <td><img src="assets/content-card-web-8.png" alt="Content card titled Ka-ching! with a Tell another friend button"></td>
        <td><img src="assets/content-card-web-9.png" alt="evaluateRulesets command with decisionContext action set to social-media"></td>
    </tr>
</table>

The `evaluateRulesets` command is triggered when clicking the "Deposit Funds" and "Share on social media" buttons. Each button specifies the relevant `decisionContext` to fulfill the rules defined for the respective campaigns.

```

document.getElementById("action-button-1").addEventListener("click", () => {
    alloy("evaluateRulesets", {
        renderDecisions: true,
        personalization: {
            decisionContext: {
                action: "deposit-funds",
            },
        },
    });
});

document.getElementById("action-button-2").addEventListener("click", () => {
    alloy("evaluateRulesets", {
        renderDecisions: true,
        personalization: {
            decisionContext: {
                action: "social-media",
            },
        },
    });
});

```

### Dismiss content cards {#dismiss-content-cards}

When a user dismisses a content card, send a `dismiss` event for the card's proposition with the `collectEvent` function, in the same way the sample sends the `display` and `interact` events. If the delivery rules of the card disqualify it on dismiss, the card does not come back after the page reloads.

```
const handleContentCardDismiss = (card) => {
    collectEvent("dismiss", [card.getProposition()]);
};
```

This requires Web SDK version 2.37.0 or later. No other call is needed.

With an earlier version, sending the `dismiss` event alone does not disqualify the card. You must also call the `evaluateRulesets` command after sending the event.

{{$include /help/_includes/do-not-localize/content-card/ai-augmented-content-card-configuration-sdk.md}}
