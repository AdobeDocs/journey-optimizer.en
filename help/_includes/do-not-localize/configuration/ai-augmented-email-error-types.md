---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** The page lists the errors that could happen upon sending email deliveries with Journey Optimizer, each with its error label, error type, technical value and description.

**Intents:**

* Identify an email delivery error from its error label or its technical value.
* Find the error type of an email delivery error: Ignored, Hard Bounce, Soft Bounce or Admin.
* Read the description of an email delivery error.
* Locate the email delivery errors in the AJO Message Feedback Event Dataset.
* Find the fields that describe a failure (category, code, and reason) in the Adobe Journey Optimizer Schema Reference.

**Glossary:**

* **AJO Message Feedback Event Dataset** *(product-specific)*: The dataset that contains the message delivery logs, including information on all message delivery from Journey Optimizer, and feedback records from the email ISPs on bounces.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer

**FAQ:**

* **Where can the email delivery errors be found?** In the AJO Message Feedback Event Dataset, which contains the message delivery logs and feedback records from the email ISPs on bounces.
* **Where are the fields that describe a failure documented?** The fields that describe a failure (category, code, and reason) are in the Adobe Journey Optimizer Schema Reference.
* **Which email errors have the Hard Bounce error type?** Invalid Recipient (technical value 10) and Recipient Refused (technical value 15).
* **What does Journey Optimizer do with Auto-Reply messages?** Auto-Reply messages are discarded by Journey Optimizer when received unless forwarding is enabled.
* **Why might a Challenge-Response delivery fail permanently?** Journey Optimizer does not support a challenge-response authentication mechanism.

**Troubleshooting:**

* Undetermined (error type: Ignored, technical value: 1): Unable to classify the SMTP bounce message received from the ISP.
* Invalid Recipient (error type: Hard Bounce, technical value: 10): The recipient's address is not valid.
* Recipient Refused (error type: Hard Bounce, technical value: 15): The recipient's ISP has refused the message, and the ISP may block the sender if the recipient is not suppressed.
* Soft Bounce (error type: Soft Bounce, technical value: 20): The message experienced a temporary failure. It may succeed in future retries.
* DNS Failure (error type: Soft Bounce, technical value: 21): The message delivery experienced a temporary DNS failure. It may succeed in future retries.
* Mailbox Full (error type: Soft Bounce, technical value: 22): The message experienced temporary delivery failure as the recipient's mailbox was full.
* Too Large (error type: Ignored, technical value: 23): The message experienced a temporary delivery failure because the message size exceeded the recipient's limit.
* Timeout (error type: Ignored, technical value: 24): The message delivery failed either because the message validity expired, or it took too long to send to the ISP.
* Admin Failure (error type: Admin, technical value: 25): The delivery failed due to some policy configuration in the email-sending infrastructure.
* Generic Bounce: NO RCPT (error type: Ignored, technical value: 30): The message could not be delivered because the recipient was not identified.
* Generic Bounce (error type: Ignored, technical value: 40): The message experienced a temporary delivery failure for unspecified reasons.
* Mail Block (error type: Ignored, technical value: 50): The delivery experienced temporary failure due to high volume or rate limits by the ISP.
* Spam Block (error type: Ignored, technical value: 51): The delivery experienced temporary failure because the ISP considered the sender's domains or IPs a known spam source.
* Spam Content (error type: Ignored, technical value: 52): The delivery experienced a temporary failure because the ISP classified the email's content as spam.
* Relaying Denied (error type: Soft Bounce, technical value: 54): The message could not be accepted as the destination domain is not allow-listed for relaying.
* Auto-Reply (error type: Ignored, technical value: 60): Auto-Reply messages are discarded by Journey Optimizer when received unless forwarding is enabled.
* Transient Failure (error type: Ignored, technical value: 70): The delivery will be retried at a throttled rate or might be deferred in case of suspension.
* Challenge-Response (error type: Soft Bounce, technical value: 100): The delivery might fail permanently as Journey Optimizer does not support a challenge-response authentication mechanism.

**Related pages:**

* For the dataset where these email delivery errors can be found: [AJO Message Feedback Event Dataset](/help/using/data/datasets-query-examples.md)

**Personas:**

* **admin:** Can review each email delivery error in the table, with its error label, error type, technical value and description. Can find these errors in the AJO Message Feedback Event Dataset, which contains the message delivery logs. The page states that Journey Optimizer does not support a challenge-response authentication mechanism. Where: "Email error types".

**Onboarding:**

* **Level:** Experienced
* **First minimal step:** Look up the email delivery errors in the AJO Message Feedback Event Dataset.

+++

<!-- ai-section-version: 1 | source-hash: 43f1ce43 -->
