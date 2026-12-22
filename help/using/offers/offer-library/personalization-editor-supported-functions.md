---
solution: Journey Optimizer, Experience Platform
product: Journey Optimizer
title: Supported functions in the personalization editor
description: Learn which personalization editor functions are supported when personalizing offer content in Decision management (Offer Decisioning).
badge: label="Legacy" type="Informative"
feature: Decision Management
topic: Integrations
role: User
level: Intermediate
version: Journey Orchestration
exl-id: c4df41a2-d740-437c-acc3-957508c4a1c0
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
---
# Supported functions in the personalization editor {#personalization-editor-supported-functions}

>[!IMPORTANT]
>
>This page covers the supported personalization editor functions for the legacy **Decision Management** capability. If you are using the new **Decisioning** capability, refer to [Get started with Decisioning](../../experience-decisioning/gs-experience-decisioning.md).
>
>Not sure which capability you are using? [Compare Decision management and Decisioning](../../experience-decisioning/gs-decision.md).

In Decision management, you use the **personalization editor** when you [add representations](add-representations.md) and personalize **offer content** (images, text, links in your offers).

The Offer Decisioning backend supports only a **subset** of the functions available in the personalization editor when personalizing that content. This page lists every function you can safely use in the editor for offer content. Expand each section to see the supported operators, helpers, and functions.

>[!NOTE]
>
>This function list applies **only to personalizing offer content** (representations). Decision rules and ranking formulas use different editors and are not limited to this subset.

## Supported functions list {#supported-functions-list}

+++ Operators

* Arithmetic: `+` `-` `*` `/` `%`
* Logical: `and` `or` `!`
* Comparison: `=` `!=` `>` `>=` `<` `<=`

+++

+++ Helpers

* Each
* With
* If
* Unless
* Let
* Default fallback value
* fragment
* externalDataLookup (Alpha)
* Inline
* Url
* Execution Metadata
* valueAtPath

+++

+++ String functions

| Display name | Internal name |
|--------------|---------------|
| Lower case | lowerCase |
| Upper case | upperCase |
| Camel case | camelCase |
| Title case | titleCase |
| Trim | trim |
| Left Trim | leftTrim |
| Right Trim | rightTrim |
| Is Empty | isEmpty |
| Equals Ignore Case | equalsIgnoreCase |
| Not Equal With Ignore Case | notEqualWithIgnoreCase |
| Replace | replace |
| Replace All | replaceAll |
| Concat | concat |
| Split | split |
| Encode64 | encode64 |
| Length | length |
| MD5 | md5 |
| SHA256 | sha256 |
| Like | like |
| Starts with | startsWith |
| Does not start with | doesNotStartWith |
| Ends with | endsWith |
| Does not end with | doesNotEndWith |
| Contains | contains |
| Does not contain | doesNotContain |
| Equals | equals |
| Not equal to | notEqualTo |
| Matches | matches |
| Regular expression group | regexGroup |
| String to number | stringToNumber |
| String to date | stringToDate |
| To Date Time | toDateTime |
| To Date Time Only | toDateTimeOnly |
| Extract email domain | extractEmailDomain |
| Extract email username | extractEmailUsername |
| Is Not Empty | isNotEmpty |
| Index Of | indexOf |
| Last Index Of | lastIndexOf |
| Sub string | substr |
| To Bool | toBool |
| String to integer | string_to_integer |
| Mask | mask |
| Get format currency | formatCurrency |
| Get unicode value of character | charCodeAt |
| Get Qr Code for any text | qrCode |

+++

+++ Array, list and set functions

| Display name | Internal name |
|--------------|---------------|
| Distinct | distinct |
| In | in |
| Not in | notIn |
| Intersects | intersects |
| Subset of | subsetOf |
| Superset of | supersetOf |
| Includes | includes |
| Sort and get first N in array | topN |
| Sort and get last N in array | bottomN |
| First item | head |
| Count | count |
| Sum | sum |
| Average | average |
| Minimum | min |
| Maximum | max |

+++

+++ Map functions

| Display name | Internal name |
|--------------|---------------|
| Get | get |
| Keys | keys |
| Values | values |

+++

+++ Object functions

| Display name | Internal name |
|--------------|---------------|
| Is null | isNull |
| Is not null | isNotNull |

+++

+++ Math functions

| Display name | Internal name |
|--------------|---------------|
| To Percentage | toPercentage |
| Round Up | roundUp |
| Round down | roundDown |
| To Precision | toPrecision |
| Absolute | absolute |
| Random | random |
| To Hexadecimal | toHexString |
| Get number to locale | formatNumber |
| To String | toString |
| To Int | toInt |
| To Long | toLong |

+++

+++ Date time functions

| Display name | Internal name |
|--------------|---------------|
| Now | now |
| Get CurrentZonedDateTime | getCurrentZonedDateTime |
| To Date | toDate |
| To Time | toTime |
| To Date Time | toDateTime |
| To Date Time Only | toDateTimeOnly |
| To Date Only | toDateOnly |
| To Time Only | toTimeOnly |
| To Time Zone | toTimeZone |
| Format date | formatDate |
| Format date time | formatDateTime |
| Format time | formatTime |
| Parse date | parseDate |
| Parse date time | parseDateTime |
| Parse time | parseTime |
| Add Days | addDays |
| Add Months | addMonths |
| Add Years | addYears |
| Add Hours | addHours |
| Add Minutes | addMinutes |
| Add Seconds | addSeconds |
| Subtract Days | subtractDays |
| Subtract Months | subtractMonths |
| Subtract Years | subtractYears |
| Subtract Hours | subtractHours |
| Subtract Minutes | subtractMinutes |
| Subtract Seconds | subtractSeconds |
| Difference in Days | diffDays |
| Difference in Months | diffMonths |
| Difference in Years | diffYears |
| Difference in Hours | diffHours |
| Difference in Minutes | diffMinutes |
| Difference in Seconds | diffSeconds |
| Start of day | startOfDay |
| End of day | endOfDay |
| Is Before | isBefore |
| Is After | isAfter |

+++

+++ URL functions

| Display name | Internal name |
|--------------|---------------|
| Encode URL | encodeUrl |
| Decode URL | decodeUrl |
| Get URL query param | getUrlQueryParam |
| Get URL protocol | getUrlProtocol |
| Get URL host | getUrlHost |

+++

>[!NOTE]
>
>If you use a function that is not in the list above when personalizing offer content, the expression may fail at runtime or produce unexpected results. For the full set of functions available in [!DNL Journey Optimizer] personalization, see [Helper functions list](../../personalization/functions/functions.md). Only the subset documented on this page is supported for personalizing content in Offer Decisioning.

{{$include /help/_includes/do-not-localize/offers/ai-augmented-offer-library-personalization-editor-supported-functions.md}}
