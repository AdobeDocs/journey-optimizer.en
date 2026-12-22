---
solution: Journey Optimizer
product: journey optimizer
title: Configure a custom action
description: Learn how to configure a custom action
feature: Journeys, Actions, Custom Actions
topic: Administration
role: Developer, Admin
level: Experienced
keywords: action, third-party, custom, journeys, API
exl-id: 4df2fc7c-85cb-410a-a31f-1bc1ece237bb
TQID: 'https://experienceleague.adobe.com/q4zuwxmF2Gr5P5IkdZCKFHoA18-GGrlLD0f-WPCQ3q4'
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: d556b755-390a-43f0-be32-a08cf6236126
    internal-label: Configuration
  - id: b3538224-471e-4c63-a444-9b19d89ae29c
    internal-label: Activities
  - id: d998adac-2f81-400b-a669-d07bb196e4eb
    internal-label: Journeys
  - id: 2cb9b022-32b0-573b-a511-d091a4f355fb
    internal-label: Actions
  - id: bb359667-ec7d-4d4b-8663-5850fc219d32
    internal-label: Administration
subfeature_v2:
  - id: c2beecbb-b93e-4ae3-baa9-72adcdc06781
    internal-label: Action configuration
  - id: cfba2953-2ce9-4b00-a00c-71cd338ae63f
    internal-label: Custom actions
  - id: e30b0a1a-b594-47b8-af94-1e3a2be6df11
    internal-label: Get started
role_v2:
  - id: c66ffd68-0f65-42bb-aa23-b4020f12e0bd
    internal-label: Admin
  - id: ff6a42d2-313e-452e-93a6-792e4fad9ff8
    internal-label: Developer
level_v2:
  - id: d378ca77-2da1-4f39-ad92-1917fe974a38
    internal-label: Experienced
topic_v2:
  - id: c1579802-ddd4-4214-8a91-97b2066abe11
    internal-label: Troubleshooting
  - id: c7d04a2c-412a-4c9d-9d7a-4456eaa5adeb
    internal-label: Governance
  - id: d095671a-1355-40aa-8b5f-06c33c68080b
    internal-label: Security
  - id: eddd9b14-83bd-4ff4-9072-54a4a484abb7
    internal-label: Administration
  - id: f4e6943a-c91a-4134-a2c7-f4f20cfff2f0
    internal-label: Privacy
---
# Configure a custom action {#configure-a-custom-action}

>[!BEGINSHADEBOX]

**On this page:** Connect a third-party REST API to your journeys by setting up a custom action's endpoint, authentication, security, and payload parameters so journeys can call that service.

>[!ENDSHADEBOX]

>[!CONTEXTUALHELP]
>id="ajo_journey_action_custom_configuration"
>title="Custom actions"
>abstract="If you are using a third-party system to send messages or if you want journeys to send API calls to a third-party system, use custom actions to configure its connection to your journey." 

If you are using a third-party system to send messages or if you want journeys to send API calls to a third-party system, use custom actions to configure its connection to your journey. For example you can connect to the following systems with custom actions: Epsilon, Slack, [Adobe Developer](https://developer.adobe.com){target="_blank"}, Firebase, etc.

Custom actions are additional actions defined by technical users and made available to marketers. Once configured, they appear in the left palette of your journey, in the **[!UICONTROL Action]** category. Learn more on [this page](../building-journeys/about-journey-activities.md#action-activities). 


## Configuration steps {#configuration-steps}

Here are the main steps required to configure a custom action:

1. In the ADMINISTRATION menu section, select **[!UICONTROL Configurations]**. In the **[!UICONTROL Actions]** section, click **[!UICONTROL Manage]**. Click **[!UICONTROL Create Action]** to create a new action. The action configuration pane opens on the right side of the screen.

    ![Action configuration pane opened on the right side of the Actions list](assets/custom2.png)

1. Enter a name for your action.

    >[!NOTE]
    >
    >Only alphanumeric characters and underscores are allowed. The maximum length is 30 characters.

1. Add a description to your action. This step is optional.
1. The number of journeys that use this action is displayed in the **[!UICONTROL Used in]** field. You can click the **[!UICONTROL View journeys]** button to display the list of journeys using this action.
1. Define the different **[!UICONTROL Endpoint Configuration]** parameters. See [this page](../action/about-custom-action-configuration.md#url-configuration).
1. Configure the **[!UICONTROL Authentication]** section. This configuration is the same as for data sources. See [this section](../datasource/external-data-sources.md#custom-authentication-mode).

    >[!NOTE]
    >
    >If your endpoint returns both an `access_token` and an `id_token`, use the `tokenInResponse` field to specify which token Journey Optimizer should use as the authentication credential:
    >* `"tokenInResponse": "json://access_token"` — use the access token (default for OAuth 2.0)
    >* `"tokenInResponse": "json://id_token"` — use the ID token (common in OpenID Connect flows)
    >
    >[Learn more about custom authentication](../datasource/external-data-sources.md#custom-authentication-mode)

1. Define the **[!UICONTROL Action parameters]**. See [this page](../action/about-custom-action-configuration.md#define-the-message-parameters).
1. Click **[!UICONTROL Save]**.

    The custom action is now configured and ready to be used in your journeys. See [this page](../building-journeys/about-journey-activities.md#action-activities).

    >[!NOTE]
    >
    >When a custom action is used in a journey, most parameters are read-only. You can only modify the **[!UICONTROL Name]**, **[!UICONTROL Description]**, **[!UICONTROL URL]** fields and the **[!UICONTROL Authentication]** section.

## Limitations{#custom-actions-limitations}

Custom actions come with a few limitations listed on [this page](../start/guardrails.md).

In custom action parameters, you can pass a simple collection, as well as a collection of objects. Learn more about collection limitations on [this page](../building-journeys/collections.md#limitations). 

Also note that the custom action parameters have an expected format (example: string, decimal, etc.). You must be careful to respect these expected formats. Learn more in this [use case](../building-journeys/collections.md).

Custom actions support JSON format only when using [request](../action/about-custom-action-configuration.md#define-the-message-parameters) or [response payloads](../action/action-response.md). 

>[!NOTE]
>
>When an endpoint has a response time greater than 0.75 seconds, its custom action calls are routed through a dedicated slow [custom action service](../configuration/external-systems.md#response-time) instead of the default service.


## Best practices{#custom-action-enhancements-best-practices}

When choosing an endpoint to target using a custom action, be sure that:

* This endpoint can support journey's throughput, using configurations from the [Throttling API](../configuration/throttling.md) or [Capping API](../configuration/capping.md) to limit it. Be cautious that a throttling configuration cannot go below 200 TPS. Any endpoint targeted will need to support at least 200 TPS. Learn more about journey processing rates in [this section](../building-journeys/entry-management.md#journey-processing-rate).
* This endpoint needs to have a response time as low as possible. Depending on your expected throughput, having a high response time could impact the actual throughput.

A capping limit of 300,000 calls over one minute is defined for all custom actions. In addition, the default capping is performed per host and per sandbox. For example, on a sandbox, if you have two endpoints with the same host (e.g., `https://www.adobe.com/endpoint1` and `https://www.adobe.com/endpoint2`), the capping will apply for all endpoints under the adobe.com host. "endpoint1" and "endpoint2" will share the same capping configuration and having one endpoint reach the limit will have an impact on the other endpoint.

>[!NOTE]
>
>The 300,000 calls per minute cap is enforced as a **sliding window** per sandbox and per endpoint for endpoints with response times less than 0.75 seconds. The sliding window can begin at any millisecond, meaning capping errors may occur even if the rate appears below 300k/min when aligned to clock minutes. For endpoints with response times greater than 0.75 seconds, a separate limit of 150,000 calls per 30 seconds (also a sliding window) applies. Learn more about slow endpoints on [this page](../configuration/external-systems.md#response-time).

The default 300,000 calls per minute limit applies at the domain level (i.e. example.com). If you require a higher limit, consult Adobe Support with usage evidence, and confirm your endpoint's throughput. To request a capping increase, provide details of your expected call volume and endpoint capacity. Adobe may customize capping if capacity testing demonstrates the endpoint can handle higher throughput. For best practices, consider restructuring journeys or implementing wait activities to stagger outbound calls and avoid capping errors.

This limit has been set based on customer usage to protect external endpoints targeted by custom actions. If needed, you can override this setting by defining a greater capping or throttling limit through our Capping/Throttling APIs. See [this page](../configuration/external-systems.md).

You should not target public endpoints with custom actions for various reasons:

* Without proper capping or throttling, there is a risk of sending too many calls to a public endpoint that may not support such volume.
* Profile data can be sent through custom actions, so targeting a public endpoint could lead to inadvertently sharing personal information externally.
* You have no control over the data being returned by public endpoints. If an endpoint changes its API or starts sending incorrect information, those will be made available in communications sent, with potential negative impacts.

## Consent and data governance {#privacy}

In Journey Optimizer, you can apply data governance and consent policies to your custom actions to prevent specific fields from being exported to third-party systems or exclude customers who have not consented to receive email, push or mobile communication. For more information, refer to the following pages:

* [Data governance](../action/action-privacy.md).
* [Consent](../action/action-privacy.md).


## Endpoint configuration {#url-configuration}

When configuring a custom action, you need to define the following **[!UICONTROL Endpoint Configuration]** parameters:

![Endpoint configuration section of the custom action configuration pane](assets/action-response1bis.png){width="70%"}

1. In the **[!UICONTROL URL]** field, specify the URL of the external service:

    * If the URL is static, enter the URL in this field.

    * If the URL includes a dynamic path, enter only the static part of the URL, that is, the scheme, the host, the port, and, optionally, a static part of the path.

        Example: `https://xxx.yyy.com/somethingstatic/`

        You will specify the dynamic path of the URL when adding the custom action to a journey. [Learn more](../building-journeys/using-custom-actions.md).

    >[!NOTE]
    >
    >For security reasons, we strongly recommend that you use the HTTPS scheme for the URL. We do not allow the use of Adobe addresses that are not public and the use of IP addresses.
    >
    >Only the default ports are allowed when defining a custom action: 80 for http and 443 for https.

1. Select the call **[!UICONTROL Method]**: it can be either **[!UICONTROL POST]**, **[!UICONTROL GET]** or **[!UICONTROL PUT]**.

    >[!NOTE]
    >
    > The **DELETE** method is not supported. If you need to update an existing resource, select the **PUT** method.

1. Handle potential redirects (302 responses). **Custom actions** automatically follow HTTP 302 redirects on a per-request basis.

1. Define the headers and query parameters:

   * In the **[!UICONTROL Headers]** section, click **[!UICONTROL Add a header field]** to define the HTTP headers of the request message to be sent to the external service. The **[!UICONTROL Content-Type]** and **[!UICONTROL Charset]** header fields are set by default. You cannot delete these fields. Only the **[!UICONTROL Content-Type]** header can be modified. Its value should respect the JSON format. Here is the default value:

    ![Headers section with the default Content-Type header](assets/content-type-header.png)

   * In the **[!UICONTROL Query parameters]** section, click **[!UICONTROL Add a Query parameter field]** to define the parameters you want to add in the URL.

    ![Headers and Query parameters sections of the custom action configuration](assets/journeyurlconfiguration2bis.png)

1. Enter the label or name of the field.

1. Select the type: **[!UICONTROL Constant]** or **[!UICONTROL Variable]**. If you have selected **[!UICONTROL Constant]**, then enter the constant value in the **[!UICONTROL Value]** field. If you have selected **[!UICONTROL Variable]**, then you will specify this variable when adding the custom action to a journey. [Learn more](../building-journeys/using-custom-actions.md).

    ![Header fields in the custom action with Constant and Variable types](assets/journeyurlconfiguration2.png)

    >[!NOTE]
    >
    >After you have added the custom action to a journey, you can still add header or query parameters fields to it if the journey is in draft status. If you do not want the journey to be affected by configuration changes, duplicate the custom action and add the fields to the new custom action.
    >
    >Headers are validated according to field parsing rules. Learn more in [this documentation](https://tools.ietf.org/html/rfc7230#section-3.2.4){_blank}.

## Transport security layer {#tls}

### TLS protocol support {#tls-protocol-support} 

Adobe Journey Optimizer supports TLS 1.3 by default for custom actions. If a client also supports TLS 1.3, communication is conducted over TLS 1.3. Otherwise, the TLS negotiation process may fall back to TLS 1.2.

### mTLS protocol support {#mtls-protocol-support} 

You can use Mutual Transport Layer Security (mTLS) to ensure enhanced security in outbound connections to Adobe Journey Optimizer custom actions. mTLS is an end-to-end security method for mutual authentication that ensures that both parties sharing information are who they claim to be before data is shared. mTLS includes an additional step compared to TLS, in which the server also asks for the client's certificate and verifies it at their end. 

Mutual TLS (mTLS) authentication is supported in custom actions. There is no additional configuration required in the custom action or journey to activate mTLS; it occurs automatically when an mTLS-enabled endpoint is detected. [Learn more](https://experienceleague.adobe.com/en/docs/experience-platform/landing/governance-privacy-security/encryption#mtls-protocol-support).

>[!IMPORTANT]
>
>Adobe periodically rotates the mTLS client certificate used for custom action connections. When a new certificate is issued, your endpoint's trust store must be updated to accept it — otherwise, outbound connections from Journey Optimizer to your service will fail with a certificate mismatch error. To avoid disruption:
>
>* Regularly check the [Adobe Public Certificate API](https://platform.adobe.io/data/core/mtls/v1/certificate/public-certificate) for updated certificates associated with your services.
>* Configure your endpoint to accept **overlapping certificates** (both the old and new certificate simultaneously), so there is no connectivity gap during rotation.
>* Adobe does not currently send proactive notifications when a certificate is rotated. It is your responsibility to monitor for certificate updates and keep your trust store current.
>* Trust validation should be based on the certificate chain up to the Root CA (DigiCert) rather than pinning to a specific leaf certificate fingerprint.

### Certificate-based custom authentication {#certificate-based-auth}

For enterprise APIs that enforce certificate-based identity verification, such as Microsoft Entra ID, custom actions support **Certificate-Based Custom Authentication**. To enable it, set `"subType": "certificateCredential"` in the custom authorization payload configured in the **[!UICONTROL Authentication]** section.

By default, Journey Optimizer uses Adobe's managed certificate to sign a JWT client assertion with `RS256` and automatically exchange it for an access token. No client secret is required for this default option. Omitting `alg` or setting it to `RS256` preserves the existing RSA flow.

>[!AVAILABILITY]
>
>HMAC-signed JWT authentication is available in Limited Availability.

For identity providers that accept `client_secret_jwt`, set the optional `alg` payload field (`HS256`, `HS384`, or `HS512`) and add your OAuth `client_secret` to `body.bodyParams`. Journey Optimizer uses the secret to sign the assertion without sending it in the token request. No Adobe certificate registration is required. Any other value, including lowercase, is rejected when the authentication is tested or executed. See [HMAC configuration requirements](../datasource/external-data-sources.md#hmac-credential).

For the full payload structure, field descriptions, and configuration guardrails, see [Certificate-based custom authentication](../datasource/external-data-sources.md#certificate-credential).

## Define the payload parameters {#define-the-message-parameters}

You can define the payload parameter as detailed below:

1. In the **[!UICONTROL Request]** section, paste an example of the JSON payload to send to the external service. This field is optional and only available for POST and PUT calling methods. 

    Enable the **[!UICONTROL Allow NULL values]** option to keep Null values in the external call. Note that sending arrays of int, string, etc. with Null values within is not fully supported. For example, the following array of integers `[1, null, 2, 3]` is sent as `[1, 2, 3]` even if this option is checked. In addition to that, if such an array is null, it is sent as an empty array.

    ![Allow null values option in the Payloads section of the custom action](assets/null-values.png){width="70%"}

1. In the **[!UICONTROL Response]** section, paste an example of the payload returned when the call succeeds. This field is optional and available for all calling methods. For detailed information on how to leverage API call responses in custom actions, refer to [this page](../action/action-response.md). 

    ![Payloads section of the custom action with a failure response payload defined](assets/response-values.png){width="70%"}

1. (Optional) Select **[!UICONTROL Define a failure response payload]** to enable the error response payload field. When enabled, use the **[!UICONTROL Error Response]** section to paste an example of the payload returned when the call fails. The same requirements apply as for the response payload (field types and format). Learn how to leverage the failure response payload in journeys [here](../action/action-response.md).

    ![Payloads section of the custom action with a failure response payload defined](assets/response-values.png){width="70%"}

>[!NOTE]
>
>Field names in the payload cannot contain a dot `.` character, nor start with a `$` character.
>

![Field configuration screen for the payload fields of a custom action](assets/customactionpayloadmessage2.png)

In this field configuration, you must: 

* Select the parameter type, e.g.: string, integer, etc.

* Define a constant or a variable parameter:

    * **Constant** means that the value of the parameter is defined in the action configuration pane by a technical persona. The value will be always the same across journeys. It does not vary and the marketer cannot see it when using the custom action in the journey. It could be for example an ID the third-party system expects. In that case, the constant value is set in the field on the right of the toggle constant/variable.

    * **Variable** means the value of the parameter can vary. Marketers using this custom action in a journey are free to pass the value they want or to specify where to retrieve the value for this parameter (e.g. from the event, from Adobe Experience Platform, etc.). In that case, the field on the right of the toggle constant/variable is the label marketers will see in the journey to name this parameter.
    
    For optional parameters, enable the **[!UICONTROL Is optional]** option at the end of the line. By checking this option, you mark the parameter as non-mandatory, and let the journey practitioners choose to fill it or not when authoring that custom action in a journey.

>[!NOTE]
>
>If you configure optional parameters while allowing Null values, parameters not filled in by a journey practitioner are sent as Null.
>

<!--
## Comprehensive JSON examples {#json-examples}

This section provides complete JSON examples demonstrating all supported parameter types and configurations for custom actions.

### Example 1: Basic parameter types

This example shows how to use different data types in your custom action payload:

```json
{
  "requestData": {
    "userId": "@{profile.person.name.firstName}",
    "accountId": "ABC123",
    "age": "@{profile.person.age}",
    "isActive": true,
    "loyaltyScore": "@{profile.customField.score}"
  }
}
```

In the action configuration:
* `userId` - Variable parameter (String) - Maps to profile firstName
* `accountId` - Constant parameter (String) - Always sends "ABC123"
* `age` - Variable parameter (Integer) - Maps to profile age
* `isActive` - Constant parameter (Boolean) - Always sends true
* `loyaltyScore` - Variable parameter (Decimal) - Maps to custom profile field

### Example 2: Using system constants and journey context

You can reference journey-specific information and system values:

```json
{
  "metadata": {
    "sandboxName": "prod",
    "executionTimestamp": "@{journey.startTime}",
    "journeyId": "@{journey.id}",
    "journeyName": "@{journey.name}",
    "journeyVersion": "@{journey.version}",
    "stepId": "@{journey.stepId}",
    "profileId": "@{profile.identityMap.ECID[0].id}"
  }
}
```

**Available journey context variables:**

>[!NOTE]
>
>Journey context variables syntax is being verified with Product team. The actual field names may be: journeyUID, journeyVersionName, journeyVersion, currentNodeId, currentNodeName based on Journey Properties documentation.

* `@{journey.id}` - Unique identifier of the journey
* `@{journey.name}` - Name of the journey
* `@{journey.version}` - Version number of the journey
* `@{journey.startTime}` - Timestamp when the journey started for this profile (verification needed)
* `@{journey.stepId}` - Current step identifier
* `@{journey.stepName}` - Name of the current step

### Example 3: Optional and required parameters

Configure parameters that journey practitioners can optionally fill:

```json
{
  "customer": {
    "email": "@{profile.personalEmail.address}",
    "mobilePhone": "@{profile.mobilePhone.number}",
    "preferredLanguage": "@{profile.preferredLanguage}"
  }
}
```

In the action configuration UI:
* Set `email` as **required** (do not check "Is optional")
* Set `mobilePhone` as **optional** (check "Is optional")
* Set `preferredLanguage` as **optional** with default value

>[!TIP]
>
>When a parameter is marked as optional and not filled by the journey practitioner, it will either be omitted from the payload or sent as null (if "Allow NULL values" is enabled).

### Example 4: Working with arrays and collections

Pass collections of data to your custom actions:

```json
{
  "products": [
    {
      "id": "@{product1.id}",
      "name": "@{product1.name}",
      "price": "@{product1.price}"
    },
    {
      "id": "@{product2.id}",
      "name": "@{product2.name}",
      "price": "@{product2.price}"
    }
  ],
  "tags": ["premium", "loyalty", "vip"],
  "categoryIds": ["CAT001", "CAT002"]
}
```

>[!NOTE]
>
>Learn more about passing collections in custom actions on [this page](../building-journeys/collections.md).

### Example 5: Nested objects and complex structures

Build hierarchical data structures:

```json
{
  "customer": {
    "personalInfo": {
      "firstName": "@{profile.person.name.firstName}",
      "lastName": "@{profile.person.name.lastName}",
      "email": "@{profile.personalEmail.address}"
    },
    "address": {
      "street": "@{profile.homeAddress.street1}",
      "city": "@{profile.homeAddress.city}",
      "postalCode": "@{profile.homeAddress.postalCode}",
      "country": "@{profile.homeAddress.country}"
    },
    "preferences": {
      "language": "@{profile.preferredLanguage}",
      "timezone": "@{profile.timeZone}",
      "emailOptIn": "@{profile.consents.marketing.email.val}"
    }
  },
  "context": {
    "channel": "email",
    "campaignId": "CAMPAIGN_2025_Q1",
    "segment": "@{segmentMembership.status}"
  }
}
```

### Example 6: Complete real-world custom action

A comprehensive example integrating multiple concepts:

```json
{
  "event": {
    "eventType": "journey.action.triggered",
    "eventId": "@{journey.stepId}",
    "timestamp": "@{journey.stepTimestamp}",
    "eventSource": "Adobe Journey Optimizer"
  },
  "profile": {
    "id": "@{profile.identityMap.ECID[0].id}",
    "email": "@{profile.personalEmail.address}",
    "firstName": "@{profile.person.name.firstName}",
    "lastName": "@{profile.person.name.lastName}",
    "loyaltyTier": "@{profile.loyaltyTier}",
    "lifetimeValue": "@{profile.lifetimeValue}"
  },
  "journey": {
    "id": "@{journey.id}",
    "name": "@{journey.name}",
    "version": "@{journey.version}",
    "step": "@{journey.stepName}"
  },
  "customData": {
    "offerName": "@{decisioning.offerName}",
    "offerPlacement": "@{decisioning.placementName}",
    "specialPromotion": "WINTER2025"
  },
  "system": {
    "sandbox": "prod",
    "dataStreamId": "YOUR_DATASTREAM_ID",
    "imsOrgId": "@{imsOrgId}"
  }
}
```

**Configuration tips for this example:**
* Mix of constant values (`eventSource`, `specialPromotion`, `sandbox`) and variable parameters
* Uses journey context for tracking and debugging
* Includes profile data for personalization in the third-party system
* Adds decisioning context when using offers
* System metadata for routing and organization-level tracking

### Tips for configuring constants

**Sandbox name:** Use a constant parameter set to your environment name (e.g., "prod", "dev", "stage")

**Execution timestamp:** Use `@{journey.startTime}` or create a variable parameter that journey practitioners can map to `#{nowWithDelta()}` function

**API version:** Use a constant for API version numbers to ensure consistency across journeys

**Authentication tokens:** Never put authentication tokens in the payload - use the Authentication section of the custom action configuration instead

>[!CAUTION]
>
>Field names in the payload cannot contain a dot `.` character, nor start with a `$` character. Ensure your JSON structure follows these naming conventions.
-->

## Additional resources

Browse the sections below to learn more about configuring, using and troubleshooting your custom actions:

* [Get started with custom actions](../action/action.md) - Learn what a custom action is and how it helps you connect to your third-party systems
* [Use custom actions](../building-journeys/using-custom-actions.md) - Learn how to use custom actions in your journeys
* [Custom action troubleshooting](../action/troubleshoot-custom-action.md) - Learn how to troubleshoot a custom action
* [Pass collections into custom action parameters](../building-journeys/collections.md) - Learn how to pass a collection in custom action parameters that is dynamically populated at runtime

{{$include /help/_includes/do-not-localize/action/ai-augmented-about-custom-action-configuration.md}}
