---
title: Helpers
description: Helpers
feature: Personalization
topic: Personalization
role: Developer
level: Experienced
exl-id: b08dc0f8-c85f-4aca-85eb-92dc76b0e588
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: fda7be7c-b81e-42c0-95a9-616e5b893c03
    internal-label: Build expressions
  - id: e27fbada-1278-56f5-ac8f-e77b392cb15b
    internal-label: Personalization
role_v2:
  - id: ff6a42d2-313e-452e-93a6-792e4fad9ff8
    internal-label: Developer
level_v2:
  - id: d378ca77-2da1-4f39-ad92-1917fe974a38
    internal-label: Experienced
---
# Helpers {#gs-helpers}

## Default fallback value{#default-value}

The `Default Fallback Value` helper is used to return a default fallback value if an attribute is empty or null. This mechanism works for Profile attributes and Journey events.

**Syntax**

```sql
Hello {%=profile.personalEmail.name.firstName ?: "there" %}!
```

In this example, the value `there` is displayed if the `firstName` attribute of this profile is empty or null.

## Conditions{#if-function}

The `if` helper is used to define a conditional block.
If the expression evaluation returns true, the block is rendered otherwise it is skipped.

**Syntax**

```sql
{%#if contains(profile.personalEmail.address, ".edu")%}
<a href="https://www.adobe.com/academia">Check out this link</a>
```

Following the `if` helper, you can enter an `else` statement to specify a block of code to be executed, if the same condition is false.
The `elseif` statement will specify a new condition to test if the first statement returns false.


**Format**

```sql
{
    {
        {%#if condition1%} element_1 
        {%else if condition2%} element_2 
        {%else%} default_element 
        {%/if%}
    }
}
```

**Examples**

1. **Render different store links based on conditional expressions**

    ```sql
    {%#if profile.homeAddress.countryCode = "FR"%}
    <a href="https://www.somedomain.com/fr">Consultez notre catalogue</a>
    {%else%}
    <a href="https://www.somedomain.com/en">Checkout our catalog</a>
    {%/if%}
    ```

1. **Determine email address extension**

    ```sql
    {%#if contains(profile.personalEmail.address, ".edu")%}
    <a href="https://www.adobe.com/academia">Checkout our page for Academia personals</a>
    {%else if contains(profile.personalEmail.address, ".org")%}
    <a href="https://www.adobe.com/orgs">Checkout our page for Non Profits</a>
    {%else%}
    <a href="https://www.adobe.com/users">Checkout our page</a>
    {%/if%}
    ```

1. **Add a conditional link**

    The following operation will add a link to the 'www.adobe.com/academia' website for profiles with '.edu' email addresses only, to the 'www.adobe.com/org' website for profiles with '.org' email addresses, and the default URL 'www.adobe.com/users' for all other profiles:

    ```sql
    {%#if contains(profile.personalEmail.address, ".edu")%}
    <a href="https://www.adobe.com/academia">Checkout our page for Academia personals</a>
    {%else if contains(profile.personalEmail.address, ".org")%}
    <a href="https://www.adobe.com/orgs">Checkout our page for Non Profits</a>
    {%else%}
    <a href="https://www.adobe.com/users">Checkout our page</a>
    {%/if%}
    ```

1. **Conditional content based on audience membership**

    ```sql
    {%#if profile.segmentMembership.get("ups").get("5fd513d7-d6cf-4ea2-856a-585150041a8b").status = "existing"%}
    Hi! Esteemed gold member. <a href="https://www.somedomain.com/gold">Checkout your exclusive perks </a>
    {%else if profile.segmentMembership.get("ups").get("5fd513d7-d6cf-4ea2-856a-585150041a8c").status = "existing"%}
    Hi! Esteemed silver member. <a href="https://www.somedomain.com/silver">Checkout your exclusive perks </a>
    {%/if%}
    ```

>[!NOTE]
>
>To learn more about audiences and the segmentation service, refer to [this section](../../audience/about-audiences.md).


## Unless{#unless}

The `unless` helper is used to define a conditional block. By opposition to the `if`  helper, if the expression evaluation returns false, the block is rendered.

**Syntax**

```sql
{%#unless unlessCondition%} element_1 {%else%} default_element {%/unless%}
```

**Example**

Render some content based on email address extension:

```sql
{%#unless endsWith(profile.personalEmail.address, ".edu")%}
Some Normal Content
{%else%}
Some edu specific content
{%/unless%}
```

## Each{#each}

The `each` helper is used to iterate over an array.
The syntax of the helper is `{{#each ArrayName}}` YourContent `{{/each}}`.
We can refer to the individual array items by using the keyword **this** inside the block. The index of the array's element can be rendered by using `{{@index}}`. 

**Syntax**

```sql
{{#each profile.productsInCart}}
    <li>{{this.name}}</li>
{{/each}}
```

**Example**

```sql
{{#each profile.homeAddress.city}}
  {{@index}} : {{this}}<br>
{{/each}}
```

**Example**

Render a list of products that this user has in their cart:

```sql
{{#each profile.products as |product|}}
    <li>{{product.productName}} {{product.productRating}}</li>
{{/each}}
```

>[!NOTE]
>
>You can also use the `each` helper to iterate over arrays returned from custom action responses. For an example of iterating over nested arrays from a custom action response, see [Using custom action responses in native channels](../../action/action-response.md#response-in-channels).

## With{#with}

The `with` helper is used to change the evaluation token of template-part.

**Syntax**

```sql
{{#with profile.person.name}}
{{this.firstName}} {{this.lastName}}
{{/with}}
```

The `with` helper is useful to define a shortcut variable too.

**Example**

Use with for aliasing long variable names to shorter ones:

```sql
{{#with profile.person.name as |name|}}
 Hi {{name.firstName}} {{name.lastName}}!
 Checkout our trending products for today!
{{/with}}
```

## Let{#let}

The `let` function allows an expression to be stored as a variable to be used later in a query.

**Syntax**

```sql
{% let variable = expression %} {{variable}}
```

**Example**

The following example lets you calculate the total sum of prices for products in the cart with prices between 100 and 1000.

```sql
{% let sum = 0%}
    {{#each profile.productsInCart as |p|}}
        {%#if p.price>100 and p.price<1000%}
            {%let sum = sum + p.price %}
        {%/if%}
    {{/each}}
{{sum}}
```

## Abort {#abort}

>[!AVAILABILITY]
>
>This feature is currently in Limited Availability.

The `abort` helper stops message delivery when it is reached during rendering.

Use a conditional block such as `{%#if%}` to control when the helper runs. When `abort` is executed, delivery is aborted.

**Syntax**

```handlebars
{{abort code='code' description='description'}}
```

**Parameters**

| Parameter | Description |
| --- | --- |
| `code` | Optional abort code included in the raised error. |
| `description` | Optional human-readable reason for aborting. |

**Example**

```handlebars
{%#if profile.person.email = ""%}
  {{abort code='ERR_001' description='Missing email'}}
{%/if%}
Hello {{profile.person.name.firstName}}!
```

In this example, rendering proceeds when `email` is present. When the condition matches, delivery is aborted with the provided `code` and `description`.

## Parse JSON {#parse-json}

The `parseJson` helper parses a JSON string and stores the parsed object in a template variable so you can access fields directly in personalization expressions.

**Syntax**

```handlebars
{{parseJson jsonStr=jsonStringPath result="variableName"}}
```

**Parameters**

| Parameter | Description |
| --- | --- |
| `jsonStr` | The JSON string to parse. This can be a data reference or a literal JSON string. |
| `result` | The variable name that stores the parsed object. |

**Example**

```handlebars
{{parseJson jsonStr=targetResponse.options.content result="offerContent"}}
{{offerContent.title}}
```

## Value at path {#value-at-path}

The `valueAtPath` helper assigns a value from a data path to a template variable. You can optionally use an index to extract a specific element from arrays or collections.

**Syntax**

```handlebars
{{valueAtPath path idx=indexPath result="value"}}
```

**Parameters**

| Parameter | Description |
| --- | --- |
| `path` | The source path from which to extract the value (positional parameter). |
| `idx` | Optional 0-based index used to extract a specific element from an array or collection. |
| `result` | The variable name that stores the extracted value. |

**Limitations**

* The `idx` value must identify an existing item in the array or collection. Index counting starts at 0, so the first item is at index 0. If the index is outside the available range, rendering throws an exception.
* The `path` parameter must be a data path. PQL expressions are not supported.

**Example**

```handlebars
{{valueAtPath targetResponse.prefetch.mboxes idx=0 result="firstMbox"}}
{{firstMbox.name}}
```

## Url {#url}

The `url` helper is used to track links, shorten URLs and insert [deep links](../../email/deeplinks.md) in your mobile message content.

**Syntax**

```sql
{{url originalUrl='<your_url>' type='<DEEPLINK>' action='CLICK'}}
```

**Parameters**

| Parameter | Description |
|---|---|
| `originalUrl` | The URL to shorten. |
| `type` | The link type. Use `DEEPLINK` to open a specific screen in a mobile app. |
| `action` | The tracking action. Use `CLICK` to track clicks on the link. |

**Example**

```sql
  {{url originalUrl='https://www.mybusiness.com/offers/summer-sale' type='DEEPLINK' action='CLICK'}}
```

## Dataset lookup {#dataset-lookup}

>[!AVAILABILITY]
>
>This feature is currently available to all customers as a limited availability release.

The `datasetLookup` helper retrieves data from Adobe Experience Platform record datasets during personalization so you can use field values that are not stored on the profile or in the event payload.

**Syntax**

```sql
{{datasetLookup datasetId="datasetId" id="key" result="store" required=false}}
```

Reference retrieved fields with `{{result.fieldId}}`, where `result` is the value you pass to the `result` parameter.

For dataset enablement, parameter details, examples, and testing, see [Use Adobe Experience Platform data for personalization](../aep-data-perso.md).

## Execution Metadata {#execution-metadata}

The `executionMetadata` helper allows to dynamically capture and store custom key-value pairs into the message execution context.

>[!NOTE]
>
>* The Execution Metadata function is not supported by [custom actions](../../action/action.md) and in inbound channels (Web, Code-based experience, In-App Message, Content Cards).
>* The Execution Metadata function is not visible when the content itself is displayed.

**Syntax**

```
{{executionMetadata key="your_key" value="your_value"}}
```

In this syntax, `key` refers to the metadata name and `value` is the metadata to persist.

**Use case**

With this function, you can append contextual information to any native action from your campaigns or journeys. This enables you to export real-time delivery contextual data to external systems for various purposes such as tracking, analytics, personalization and downstream processing.

For instance, you can use the Execution Metadata helper to append a specific ID to each delivery sent to each profile. This information is generated during runtime and the enriched execution metadata can then be exported for downstream reconciliation with an external reporting platform.

**How it works**

Select any element from your channel content inside a campaign or a journey and, using the personalization editor, add the `executionMetadata` helper to this element.


Upon runtime, the metadata value is added to the existing **[!UICONTROL Message Feedback Event Dataset]** with the following schema addition:

```
"_experience": {
  "customerJourneyManagement": {
    "messageExecution": {
      "metadata": {
        "your_key": "your_value"
      }
    }
  }
}
```

Learn more on datasets in [this section](../../data/get-started-datasets.md).

**Limitations**

* You can pass a maximum of 50 key-value pairs per action.
* The total metadata payload is limited to 2 KB per action. If the 2 KB limit is exceeded, the message is still delivered, but any key-value pair can be truncated.
* Metadata is not captured for profiles excluded from the action. When a profile is excluded from receiving a message, no metadata entry is created for that profile in the dataset.

**Example**

```
{{executionMetadata key="firstName" value=profile.person.name.firstName}}
```

In this example, assuming `profile.person.name.firstName` = "Alex", the resulting entity is:

```
{
  "key": "firstName",
  "value": "Alex"
}
```

>[!NOTE]
>
>In Orchestrated campaigns, you can also use execution metadata in queries and in personalization, for example to send a follow-up message to the recipients who received a message tagged with a given campaign ID. [Learn more](../../orchestrated/retarget.md#feedback-metadata)
>
>This capability is only available for a set of organizations (Limited Availability). To gain access, contact your Adobe representative.

## Encrypt {#url-parameter-encryption-helper}

>[!AVAILABILITY]
>
>This capability is currently only available for the Email channel.

The `Encrypt` function lets you encrypt any expression value at render time—commonly a profile attribute, a token, or even a stringified JSON structure you build in the expression—before it is written into a query parameter on tracking links or landing pages.

Values that would appear as plain text in the URL (including PII or other sensitive data) are not readable when the link is inspected or forwarded. Only the values you wrap with this helper are encrypted; the rest of the URL is unchanged.

**Use case**

This helper allows you to protect sensitive profile data (PII) before including it in rendered output.

**Prerequisite**

An administrator must create at least one active key in the sandbox-level key registry. [Learn how to create and manage keys](../url-parameter-encryption.md#create-keys)

>[!NOTE]
>
>Using a revoked or otherwise non-active key should cause the personalization to fail at render time so a message is not sent with an invalid key.

**Syntax**

```text
{{encrypt dataPath keyName="keyName" version="version" result="variableName"}}
```

**Usage**

This helper encrypts sensitive data and stores the result in a template variable. <!--The encryption is performed using the AES-256-GCM algorithm.-->

You can apply the helper to one parameter, several, or all parameters in a link, depending on your URL design and length constraints.

* **Input**: `dataPath` (data reference that must resolve to a string), `keyName` (encryption key identifier), `version` (optional key version), `result` (variable name for encrypted output)
* **Output**: Makes the encrypted value available in the specified `result` variable.
* **Result format**: The result variable contains a dot-separated string: `keyName.version.nonce.authTag.cipherText` (all segments except `keyName` and `version` are URL-safe Base64 encoded without padding).
* **Static key requirements**: The `keyName` and `version` must be static string literals (dynamic references are not supported).
* **Default version**: The `version` parameter is optional; if omitted, the encryption key service resolves the default version

**Examples**

| Example expression | Result |
| --- | --- |
| `{{encrypt profile.person.email keyName="email-key" version="1" result="enc"}}{{enc}}` | `email-key.1.RkFrZU5vbmNlQUJD.T3V0cHV0QXV0aFRhZ0Fh.am9obkBleGFtcGxlLmNvbQ` |
| `{{encrypt profile.person.name.firstName keyName="pii-key" version="2" result="encName"}}{{encName}}` | `pii-key.2.U29tZVJhbmRvbUlW.QXV0aGVudGljYXRpb25UYQ.Sm9obg` |

**Guardrails**

* Decryption is handled outside [!DNL Journey Optimizer] on your landing pages, apps, or APIs. Plan key lifecycle and rotation with your security team so historical payloads can still be decrypted where needed.

* Revoked keys must not be used for new encryption. Follow your security policy for rotation and decommissioning.

* The encryption process being ressource-intensive, using the `Encrypt` function may impact throughput at render time.

{{$include /help/_includes/do-not-localize/personalization/ai-augmented-functions-helpers.md}}
