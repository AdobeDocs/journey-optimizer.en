---
title: Code-based implementation samples
description: This page shows samples of the implementation methode for Journey Optimizer code-based feature
feature: Code-based Experiences
topic: Content Management
role: Developer
level: Experienced
exl-id: e5ae8b4e-7cd2-4a1d-b2c0-8dafd5c4cdfd
TQID: 'https://experienceleague.adobe.com/YJlONn7IigQAhIQJLvX58tmAYzvaTCnRdModuGJTeB0'
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: d0a62d3c-b79e-47e4-929e-40ef3cffa037
    internal-label: Communication channels
  - id: a984631b-2bae-4860-9b15-69c41a799dcb
    internal-label: APIs and SDKs
  - id: df64005d-8f9a-422e-ba4d-c6f6dc3454b4
    internal-label: Use cases
  - id: 1210f62b-45d9-5d36-8d8d-0f9049ffa368
    internal-label: Code-based Experiences
subfeature_v2:
  - id: f88eedcc-cf3e-46b8-9e94-0293589325f3
    internal-label: Code based channel
role_v2:
  - id: ff6a42d2-313e-452e-93a6-792e4fad9ff8
    internal-label: Developer
level_v2:
  - id: d378ca77-2da1-4f39-ad92-1917fe974a38
    internal-label: Experienced
topic_v2:
  - id: b5ce8718-c3af-4fdb-a1a9-fca32f83a87c
    internal-label: Implementation
  - id: bcc5edb5-84c3-4940-9f84-ed88b6c16274
    internal-label: Experimentation
  - id: d3cdead0-685a-4489-9250-4bb709942f66
    internal-label: Data collection
  - id: e0eb8757-182f-49f3-94a4-1587d16f5094
    internal-label: Personalization
---
# Code-based implementation methods samples {#implementation-samples}

>[!BEGINSHADEBOX]

**On this page:** Explore client-side, server-side, and hybrid implementation samples for fetching, displaying, and tracking code-based experience content in your application.

>[!ENDSHADEBOX]

Code-based experience supports any type of customer implementation. On this page you can find samples for each implementation method:

* [Client-side](#client-side-implementation)
* [Server-side](#server-side-implementation)
* [Hybrid](#hybrid-implementation)

>[!IMPORTANT]
>
>Follow [this link](https://github.com/adobe/alloy-samples/tree/main/ajo){target="_blank"} to find sample implementations for different personalization and experimentation use cases. Check them out and run them in order to better understand what implementation steps are needed and how the end-to-end personalization flow works.

➡️ Learn more about configuring the Web SDK for code-based experiences and decisioning in [these tutorials](code-based-decisioning-implementations.md#tutorials)

## Client-side implementation {#client-side-implementation}

If you have a client-side implementation, you can use one of the AEP client SDKs: AEP Web SDK or AEP Mobile SDK.

* The steps [below](#client-side-how) describe the process of fetching the content published on the edge by the code-based experience journeys and campaigns in a sample **Web SDK** implementation and displaying the personalized content.

* The steps to implement code-based channel using **Mobile SDK** are described in [this tutorial](https://developer.adobe.com/client-sdks/edge/adobe-journey-optimizer/code-based/tutorial){target="_blank"}.

  >[!NOTE]
  >
  >Sample implementations for mobile use cases are available for [iOS app](https://github.com/adobe/aepsdk-messaging-ios/tree/main/TestApps/MessagingDemoAppSwiftUI){target="_blank"} and [Android app](https://github.com/adobe/aepsdk-messaging-android/tree/main/code/testapp){target="_blank"}.

### How it works - Web SDK {#client-side-how}

To fetch, display, and track code-based experiences with the Web SDK, follow these steps:

1. [Web SDK](https://experienceleague.adobe.com/docs/experience-platform/edge/home.html){target="_blank"} is included on the page.

1. You need to use the `sendEvent` command and specify the [surface URI](code-based-surface.md)<!--( or location/path)--> to fetch personalization content.

    ```javascript
    alloy("sendEvent", {
    renderDecisions: true,
    personalization: {
        surfaces: ["#sample-json-content"],
    },
    }).then(applyPersonalization("#sample-json-content"));
    ```

1. Code-based experience items should be manually applied by the implementation code to update the DOM based on the decision. The sample uses [`applyPersonalization`](https://github.com/adobe/alloy-samples/blob/ac83b6927d007dc456caad2c6ce0b324c99c26c9/ajo/personalization-client-side/public/script.js){target="_blank"}, a helper function defined in the sample application. It is not a Web SDK command.

1. For code-based experience journeys and campaigns, display events must manually be sent to indicate when the content has been displayed. This is done via the `sendEvent` command.

    ```javascript
    function sendDisplayEvent(decision) {
      const { id, scope, scopeDetails = {} } = decision;

      alloy("sendEvent", {

        xdm: {
          eventType: "decisioning.propositionDisplay",
          _experience: {
            decisioning: {
              propositions: [
                {
                  id: id,
                  scope: scope,
                  scopeDetails: scopeDetails,
                },
              ],
              propositionEventType: {
                display: 1
              },
            },
          },
        },
      });
    }
    ```

    Display events require both `eventType` and `propositionEventType`. If either is missing, the display counter does not increment. Tokens are optional in display events. If you omit `propositionAction.tokens`, the display is recorded for all the items of the decision. If you display only some of the items, add `propositionAction` with the `tokens` of the displayed items, as in the interaction example in the next step.

1. For code-based experience journeys and campaigns, interaction events must manually be sent to indicate when a user has interacted with the content. This is done via the `sendEvent` command.

    ```javascript
    function sendInteractEvent(label, proposition) {
      const { id, scope, scopeDetails = {} } = proposition;

      alloy("sendEvent", {
        
        xdm: {
          eventType: "decisioning.propositionInteract",
          _experience: {
            decisioning: {
              propositions: [
                {
                  id: id,
                  scope: scope,
                  scopeDetails: scopeDetails,
                },
              ],
              propositionEventType: {
                interact: 1
              },
              propositionAction: {
                id: label,
                label: label,
                tokens: proposition.items?.[0]?.characteristics?.tokens || []
              },
            },
          },
        },
      });
    }
    ```

    >[!IMPORTANT]
    >
    >The `tokens` field in `propositionAction` is critical for accurate tracking and attribution in Adobe Journey Optimizer Decisioning. These tokens enable:
    >* Proper click attribution for decisioning activities
    >* Accurate reporting of user interactions with decision content
    >* Optimization of offer performance based on user engagement
    >
    >The tokens are typically found in `proposition.items[0].characteristics.tokens` and should always be included when tracking user interactions with decision content.

### Key Observations

**Cookies**

Cookies are used to persist user identity and cluster information. When using a client-side implementation, the Web SDK handles the storing and sending of these cookies automatically during the request lifecycle.

| Cookie                   | Purpose                                                                    | Stored by | Sent by |
| ------------------------ | -------------------------------------------------------------------------- | --------- | ------- |
| kndctr_AdobeOrg_identity | Contains user identity details                                             | Web SDK   | Web SDK |
| kndctr_AdobeOrg_cluster  | Indicates which experience edge cluster should be used to fulfill requests | Web SDK   | Web SDK |

**Request placement**

Requests to Adobe Experience Platform API are required to get propositions and send a display notification. When using a client-side implementation, the Web SDK makes these requests when the `sendEvent` command is used.

| Request                                        | Made by                             |
| ---------------------------------------------- | ----------------------------------- |
| interact request to get propositions           | Web SDK using the sendEvent command |
| interact request to send display notifications | Web SDK using the sendEvent command |

**Flow Diagram**

![Client-side implementation flow from page load to display notifications](assets/code-based-client-side-implementation.png)

## Server-side implementation {#server-side-implementation}

If you have a server-side implementation, you can use the AEP Edge Network API. For identity handling on server-to-server calls, see [Server-to-server collection](https://experienceleague.adobe.com/en/docs/experience-platform/collection/identity/overview#server-to-server){target="_blank"}.

The steps below describe the process of fetching the content published on the edge by the code-based experience journeys and campaigns in a sample Edge Network API implementation for a webpage and displaying the personalized content.

### How it works

The server-side sample fetches and displays personalized content through the following request sequence:

1. The web page is requested and any cookies previously stored by the browser prefixed with `kndctr_` are included.
1. When the page is requested from the app server, an event is sent to the [interactive data collection endpoint](https://experienceleague.adobe.com/docs/experience-platform/edge-network-server-api/data-collection/interactive-data-collection.html) to fetch personalization content. This sample app makes use of some helper methods to simplify building and sending requests to the API (see [aepEdgeClient.js](https://github.com/adobe/alloy-samples/blob/ac83b6927d007dc456caad2c6ce0b324c99c26c9/common/aepEdgeClient.js){target="_blank"}). But the request is simply a `POST` with a payload that contains an event and query. The cookies (if available) from the prior step are included with the request in the `meta>state>entries` array.

      ```javascript
      fetch(
        "https://edge.adobedc.net/ee/v2/interact?dataStreamId=abc&requestId=123",
        {
          headers: {
            accept: "*/*",
            "accept-language": "en-US,en;q=0.9",
            "cache-control": "no-cache",
            "content-type": "text/plain; charset=UTF-8",
            pragma: "no-cache",
            "sec-fetch-dest": "empty",
            "sec-fetch-mode": "cors",
            "sec-fetch-site": "cross-site",
            "sec-gpc": "1",
            "Referrer-Policy": "strict-origin-when-cross-origin",
            Referer: "https://localhost/",
          },
          body: JSON.stringify({
            event: {
              xdm: {
                eventType: "decisioning.propositionFetch",
                web: {
                  webPageDetails: {
                    URL: "https://localhost/",
                  },
                  webReferrer: {
                    URL: "",
                  },
                },
                identityMap: {
                  FPID: [
                    {
                      id: "xyz",
                      authenticatedState: "ambiguous",
                      primary: true,
                    },
                  ],
                },
                timestamp: "2022-06-23T22:21:00.878Z",
              },
              data: {},
            },
            query: {
              identity: {
                fetch: ["ECID"],
              },
              personalization: {
                schemas: [
                  "https://ns.adobe.com/personalization/default-content-item",
                  "https://ns.adobe.com/personalization/html-content-item",
                  "https://ns.adobe.com/personalization/json-content-item",
                  "https://ns.adobe.com/personalization/redirect-item",
                  "https://ns.adobe.com/personalization/dom-action",
                ],
                surfaces: ["web://localhost/","web://localhost/#sample-json-content"],
              },
            },
            meta: {
              state: {
                domain: "localhost",
                cookiesEnabled: true,
                entries: [
                  {
                    key: "kndctr_XXX_AdobeOrg_identity",
                    value: "abc123",
                  },
                  {
                    key: "kndctr_XXX_AdobeOrg_cluster",
                    value: "or2",
                  },
                ],
              },
            },
          }),
          method: "POST",
        }
      ).then((res) => res.json());
      ```

1. The JSON experience from the code-based experience journeys and campaigns is read from the response and used when producing the HTML response.

1. For code-based experience journeys and campaigns, display events must manually be sent in the implementation to indicate when the journey or campaign content has been displayed. In this example, the notification is sent server-side during the request lifecycle.

    ```javascript
    function sendDisplayEvent(aepEdgeClient, req, propositions, cookieEntries) {
      const address = getAddress(req);

      aepEdgeClient.interact(
        {
          event: {
            xdm: {
              web: {
                webPageDetails: { URL: address },
                webReferrer: { URL: "" },
              },
              timestamp: new Date().toISOString(),
              eventType: "decisioning.propositionDisplay",
              _experience: {
                decisioning: {
                  propositions: propositions.map((proposition) => {
                    const { id, scope, scopeDetails } = proposition;

                    return {
                      id,
                      scope,
                      scopeDetails,
                    };
                  }),
                  propositionEventType: {
                    display: 1,
                  },
                },
              },
            },
          },
          query: { identity: { fetch: ["ECID"] } },
          meta: {
            state: {
              domain: "",
              cookiesEnabled: true,
              entries: [...cookieEntries],
            },
          },
        },
        {
          Referer: address,
        }
      );
    }
    ```

1. When the HTML response is returned, the identity and cluster cookies are set on the response by the application server.

### Key Observations

**Cookies**

Cookies are used to persist user identity and cluster information. When using a server-side implementation, the application server must handle the storing and sending of these cookies during the request lifecycle.

| Cookie                   | Purpose                                                                    | Stored by          | Sent by            |
| ------------------------ | -------------------------------------------------------------------------- | ------------------ | ------------------ |
| kndctr_AdobeOrg_identity | Contains user identity details                                             | application server | application server |
| kndctr_AdobeOrg_cluster  | Indicates which experience edge cluster should be used to fulfill requests | application server | application server |

**Request placement**

Requests to Adobe Experience Platform API are required to get propositions and send a display notification. When using a client-side implementation, the Web SDK makes these requests when the `sendEvent` command is used.

| Request                                        | Made by                                                      |
| ---------------------------------------------- | ------------------------------------------------------------ |
| interact request to get propositions           | application server calling the Adobe Experience Platform API |
| interact request to send display notifications | application server calling the Adobe Experience Platform API |

**Flow Diagram**

![Server-side implementation flow from page request to rendered HTML](assets/code-based-server-side-implementation.png)

## Hybrid implementation {#hybrid-implementation}

If you have a hybrid implementation, check out the links below.

* Adobe Tech Blog: [Hybrid Personalization in the Adobe Experience Platform Web SDK](https://blog.developer.adobe.com/hybrid-personalization-in-the-adobe-experience-platform-web-sdk-6a1bb674bf41){target="_blank"}
* SDK Documentation: [Hybrid personalization using Web SDK and Edge Network Server API](https://experienceleague.adobe.com/docs/experience-platform/edge/personalization/hybrid-personalization.html){target="_blank"}

## Debug edge network API calls with Adobe Experience Platform assurance {#debugging-edge-api-assurance}

When directly using the Edge Network API for code-based experiences (not using Web SDK or Mobile SDK), you can debug your API calls with Adobe Experience Platform Assurance by including the Assurance session ID as a validation token header.

1. Get your Assurance session ID from an active Adobe Experience Platform Assurance session, or create one using the Assurance API.

1. Add the `x-adobe-aep-validation-token` header with your Assurance session ID to route your Edge Network API requests through the Assurance session.

    **Example:**

    ```bash
    curl -v 'https://edge.adobedc.net/ee/v1/interact?configId={DATASTREAM_ID}&requestId={REQUEST_ID}' \
    --header 'Content-Type: application/json' \
    --header 'x-adobe-aep-validation-token: {ASSURANCE_SESSION_ID}' \
    --data-raw '{
        "xdm": {
          "identityMap": {
                "ECID": [
                    {
                        "id": "{ECID_VALUE}"
                    }
                ]
            }
        },
        "events": [
            {
                "xdm": {
                    "eventType": "test",
                    "timestamp": "{TIMESTAMP}"
                }
            }
        ]
    }'
    ```

1. Once configured, open your Assurance session and select the **[!UICONTROL Edge Delivery]** view to see Edge Network API requests and responses in real-time, including request payloads, response content, personalization propositions, and error messages.


<!--
## Implementation guides and tutorials {#implementation-guides}

To help you get started with implementing code-based experiences, refer to the comprehensive step-by-step tutorials below:

* **Mobile SDK implementation**: Follow [this tutorial](https://developer.adobe.com/client-sdks/edge/adobe-journey-optimizer/code-based/tutorial){target="_blank"} to learn how to set up code-based experiences on mobile apps using the Adobe Experience Platform Mobile SDK.

* **Web SDK implementation**: Learn how to configure the Web SDK for decisioning and code-based experiences in [these tutorials](code-based-decisioning-implementations.md#tutorials).

* **Decisioning implementation**: To learn how to implement decisioning capabilities on a code-based campaign, follow [this use case tutorial](https://experienceleague.adobe.com/en/docs/journey-optimizer/using/decisioning/experience-decisioning/experience-decisioning-uc){target="_blank"}.
-->

{{$include /help/_includes/do-not-localize/code-based/ai-augmented-code-based-implementation-samples.md}}
