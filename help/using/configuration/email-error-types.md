---
solution: Journey Optimizer
product: journey optimizer
title: Email error types
description: Access the list of all possible email errors upon sending deliveries with Journey Optimizer.
feature: Deliverability, Channel Configuration
topic: Administration
role: Admin
level: Experienced
keywords: retries, bounce, soft, ignored, hard, optimizer, error
hide: true
exl-id: a8908b11-2288-4d53-897c-3f99cb5ceab4
TQID: 'https://experienceleague.adobe.com/gWFOruEudtymSOc0spAiYYWlRVFyZW8TdRO453lQ4yI'
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: bb359667-ec7d-4d4b-8663-5850fc219d32
    internal-label: Administration
  - id: d556b755-390a-43f0-be32-a08cf6236126
    internal-label: Configuration
  - id: fe338112-e2ce-4876-8989-fc4d497613f1
    internal-label: Email
  - id: b49ca41f-eb7a-4f4b-abeb-a97c06fd0c04
    internal-label: Track and monitor
subfeature_v2:
  - id: cf64c7f6-7428-4ae5-b158-8df9771f38f4
    internal-label: Channel configurations
  - id: a7289281-9ae4-47b1-b8cf-4028b98af776
    internal-label: Deliverability
  - id: 3c5473a1-8c61-58ed-83fe-e928ccbe0743
    internal-label: Channel Configuration
role_v2:
  - id: c66ffd68-0f65-42bb-aa23-b4020f12e0bd
    internal-label: Admin
level_v2:
  - id: d378ca77-2da1-4f39-ad92-1917fe974a38
    internal-label: Experienced
topic_v2:
  - id: eddd9b14-83bd-4ff4-9072-54a4a484abb7
    internal-label: Administration
---
# Email error types {#email-error-types}

>[!BEGINSHADEBOX]

**On this page:** Review the complete list of email delivery errors in Adobe Journey Optimizer, each with its error label, error type, technical value, and description.

>[!ENDSHADEBOX]

Possible reasons for a delivery failure are multiple. The table below details all the errors that could happen upon sending email deliveries with [!DNL Journey Optimizer], together with their description and error type.

These errors can be found in the [AJO Message Feedback Event Dataset](../data/datasets-query-examples.md#message-feedback-event-dataset) which contains the message delivery logs, including information on all message delivery from [!DNL Journey Optimizer], and feedback records from the email ISPs on bounces. For the fields that describe a failure (category, code, and reason), see the [Adobe Journey Optimizer Schema Reference](https://experienceleague.adobe.com/en/tools/ajo-schemas){target="_blank"}.

| Error label | Error type | Technical value | Description |
| --- | --- | --- | --- |
| **Undetermined** |  Ignored | 1 | Unable to classify the SMTP bounce message received from the ISP. |
| **Invalid Recipient** | Hard Bounce | 10 | The recipient's address is not valid. |
| **Recipient Refused** | Hard Bounce | 15 | The recipient's ISP has refused the message, and the ISP may block the sender if the recipient is not suppressed. |
| **Soft Bounce** | Soft Bounce | 20 | The message experienced a temporary failure. It may succeed in future retries. |
| **DNS Failure** | Soft Bounce | 21 |  The message delivery experienced a temporary DNS failure. It may succeed in future retries. |
| **Mailbox Full** | Soft Bounce | 22 | The message experienced temporary delivery failure as the recipient's mailbox was full. |
| **Too Large** | Ignored | 23 | The message experienced a temporary delivery failure because the message size exceeded the recipient's limit. |
| **Timeout** | Ignored | 24 | The message delivery failed either because the message validity expired, or it took too long to send to the ISP. |
| **Admin Failure** | Admin | 25 | The delivery failed due to some policy configuration in the email-sending infrastructure. |
| **Generic Bounce: NO RCPT** | Ignored | 30 | The message could not be delivered because the recipient was not identified. |
| **Generic Bounce** | Ignored | 40 | The message experienced a temporary delivery failure for unspecified reasons. |
| **Mail Block** | Ignored | 50 | The delivery experienced temporary failure due to high volume or rate limits by the ISP. |
| **Spam Block** | Ignored | 51 | The delivery experienced temporary failure because the ISP considered the sender's domains or IPs a known spam source. |
| **Spam Content** | Ignored | 52 | The delivery experienced a temporary failure because the ISP classified the email's content as spam. |
| **Relaying Denied** | Soft Bounce | 54 | The message could not be accepted as the destination domain is not allow-listed for relaying. |
| **Auto-Reply** | Ignored | 60 | These messages are discarded by [!DNL Journey Optimizer] when received unless forwarding is enabled. |
| **Transient Failure** | Ignored | 70 | The delivery will be retried at a throttled rate or might be deferred in case of suspension. |
| **Challenge-Response** | Soft Bounce | 100 | The delivery might fail permanently as [!DNL Journey Optimizer] does not support a challenge-response authentication mechanism. |

{{$include /help/_includes/do-not-localize/configuration/ai-augmented-email-error-types.md}}
