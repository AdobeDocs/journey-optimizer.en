---
solution: Journey Optimizer
product: journey optimizer
title: Exclusions list
description: Learn more about exclusions occurring during sending
feature: Reporting
topic: Content Management
role: User
level: Intermediate
exl-id: a34ba1a8-87d5-4f9c-a181-2f49e74e8f09
TQID: 'https://experienceleague.adobe.com/Fz8Ld7Ga9jq9VNQx1RBoZSH0JonnXhy-0fBv7-zmWsw'
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: b49ca41f-eb7a-4f4b-abeb-a97c06fd0c04
    internal-label: Track and monitor
  - id: a9f73820-6899-47c2-a597-3fec28ab756a
    internal-label: Reporting
subfeature_v2:
  - id: d145add9-d5b9-481b-aa8a-e15e6bb7f813
    internal-label: Performance monitoring
  - id: a7289281-9ae4-47b1-b8cf-4028b98af776
    internal-label: Deliverability
  - id: b5afe8bf-bda6-41b5-ba06-922638872d63
    internal-label: Metrics catalog
role_v2:
  - id: b69b2659-1057-424e-8fc5-ed9e016dc554
    internal-label: User
level_v2:
  - id: b5a62a22-46f7-4f0d-b151-3fc640bef588
    internal-label: Intermediate
topic_v2:
  - id: aa2f3246-cb95-4b30-8899-fdf7d73550cc
    internal-label: Reporting
  - id: bcc5edb5-84c3-4940-9f84-ed88b6c16274
    internal-label: Experimentation
---
# Exclusion reasons {#exclusion-list}

>[!BEGINSHADEBOX]

**On this page:** Understand the exclusion reasons, error codes, and affected channels that prevent messages from being sent, and learn how exclusions are counted in your campaign reports.

>[!ENDSHADEBOX]

## How exclusions are counted in Campaign reports

When viewing campaign reports, note that the *Exclusions* metric is calculated as follows:

**Exclusions = Unique Exclusions + Duplicate Exclude Events**

This means that if a profile is excluded multiple times (for example, due to multiple exclusion events for the same profile), each event is counted in the Exclusions total. As a result, the sum of *Delivered* and *Exclusions* may exceed the original targeted audience size. This behavior is expected and reflects the way exclusion events are tracked in the system.

**Example:**

- Targeted audience: 94,000 profiles
- Delivered: 69,000
- Exclusions: 37,000 (includes duplicate exclude events)
- Total (Delivered + Exclusions): 106,000

The total exceeds the targeted audience because duplicate exclusion events are included in the Exclusions count.

For more details on the specific exclusion reasons, see the table below.

The exclusion reason is stored in the `messageExclusion.reason` field of the message feedback events. For the fields of these events, see the [AJO schemas](https://experienceleague.adobe.com/en/tools/ajo-schemas){target="_blank"}. To query the exclusions of a send, see the example in [Exclusion reporting](../configuration/allow-list.md#reporting).

## Exclusion reasons list

|Exclusion reason | Error code | Channel | Explanation |
|-|-|-|-|
| RuntimeDispatchError | 050301 | All Channels | Generic exclusion event for any Runtime dispatch error.|
| RuntimeRenderingError | 050302 | All Channels | Generic exclusion event for any Runtime rendering error. |
| NamespaceErrorForExperimentation | 050017 | All Channels | An exclusion event is generated when Namespace in Experiment is different from the namespace of the profile. |
| ExperimentationHoldoutExclusion | 050018 | All Channels | This exclusion event is generated when the qualified Treatment for an Experiment is "Holdout". |
| ExcludedForControlRules | 050002 | All Channels | This exclusion event is generated when delivery of the current message results in violation of control rules, e.g. the number of emails allowed in one month. |
| DirectMailNoVariantDefined | 050062 | DirectMail | An exclusion event is generated when the direct mail variant is not defined. |
| DirectMailNoMessageFoundForTreatment | 050061 | DirectMail  | An exclusion event is generated when the experiment is enabled for the message and no message is found for the qualified treatment. |
| EmailNoConsent | 050101 | Email | An exclusion event is generated when the user has opted out of receiving Marketing emails. |
| Suppressed | 050107 | Email | Exclusion due to one of the Suppression reasons. |
| EmailSuppressed | 050102 | Email | An exclusion event is generated when the target email is suppressed. |
| DomainSuppressed | 050105 | Email | An exclusion event is generated when the domain of the targeted email is suppressed. |
| NotAllowed | 050108 | Email  | An exclusion event is generated when the allowed list is enabled and the targeted email is excluded from the allowed list. |
| EmailNotAllowed | 050103 | Email | An exclusion event is generated when the allowed list is enabled and the targeted email is excluded from the allowed list. |
| DomainNotAllowed | 050106 | Email | An exclusion event is generated when the allowed list is enabled and the domain of the targeted email is excluded from the allowed list.|
| EmailNoSubscriberIdFoundInProfile | 050025 | Email  | An exclusion event is generated when subscriberId is not found in the profile for a subscription email. |
| EmailNoAddressFoundInProfile | 050020 | Email | An exclusion event is generated when the email address is not found in the execution address. |
| EmailNoAddressDefinedInPreset | 050021 | Email | An exclusion event is generated when the execution address is not defined in the configuration. |
| EmailNoVariantDefined | 050026 | Email  | An exclusion event is generated when no variant is defined in the email message. |
| EmailNoMessageFoundForTreatment | 050027 | Email | An exclusion event is generated when the experiment is enabled for the message and no message is found for the qualified treatment. |
| EmailMalformedAddress | 050024 | Email | An exclusion event is generated when the email contains a malformed address. |
| UnsubscribeLinkNotValid | 050081 | Email | An exclusion event is generated when the List-Unsubscribe mailTo subject length is greater than the RFC limit of 998 characters. |
| AttachmentResolutionFailed | 050083 | Email | An exclusion event is generated when one or more PDF attachments encounter a permanent resolution or retrieval failure. The affected email is excluded and is not sent. |
| InAppNoVariantDefined | 050041 | InApp | An exclusion event is generated when no variant is defined for InApp message. |
| InAppNoMessageFoundForTreatment | 050042 | InApp | An exclusion event is generated when the experiment is enabled for the message and no message is found for the qualified treatment. |
| PushNoTokenFoundInProfile | 050030 | Push | An exclusion event is generated when the profile does not have push tokens. |
| PushNoValidTokenFoundForApps | 050031 | Push | An exclusion event is generated when no valid token is found for the targeted apps in the configuration. **Important:** When using a production certificate, the `pushNotificationDetails.platform` attribute in the user profile must be set to `apns`. If using a sandbox certificate, set it to `apnsSandbox`. A mismatch between the platform attribute and the certificate type will trigger this exclusion. |
| PushMalformedProfile | 050034 | Push | An exclusion event is generated when pushNotificationDetails in the profile is malformed. |
| PushNoConsent | 050111 | Push  | An exclusion event is generated when the user has opted out of marketing push notifications. |
| PushNoApplicationDefinedInPreset | 050033 | Push  | An exclusion event is generated when the configuration does not contain any application to target. |
| PushNoVariantDefined | 050035 | Push  | An exclusion event is generated when no variant is defined. |
| PushNoMessageFoundForTreatment | 050036 | Push | An exclusion event is generated when the experiment is enabled for the message and no message is found for the qualified treatment. |
| SMSNoConsent | 050104 | SMS | An exclusion event is generated when the user has opted out of marketing SMS. |
|SMSFromNumberNotDefinedInPreset| 050152 | SMS  | An exclusion event is generated when "FromNumber" is not defined in the configuration. |
| SMSNoToNumberDefinedInProfile | 050153 | SMS | An exclusion event is generated when "ToNumber" is not defined in the configuration. |
| SMSNoVariantDefined | 050154 | SMS  | An exclusion event is generated when no variant is defined. |
| SMSNoMessageFoundForTreatment | 050155 | SMS | An exclusion event is generated when the experiment is enabled for the message and no message is found for the qualified treatment. |
| WebNoVariantDefined | 050041 | Web | An exclusion event is generated when no variant is defined for a web message. |
| WebNoMessageFoundForTreatment | 050042 | Web | An exclusion event is generated when the experiment is enabled for the message and no message is found for the qualified treatment. |

{{$include /help/_includes/do-not-localize/reports/ai-augmented-exclusion-list.md}}
