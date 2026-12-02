---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** Adobe Journey Optimizer retries email messages that fail with a temporary Soft bounce error, counts each error for the address, and adds the address to the suppression list when the error counter reaches the error threshold; you can adjust the threshold and the retry time period.

**Intents:**

* Understand how retries and the error counter lead to an email address being added to the suppression list.
* Modify the error threshold from Channels > Email settings > Suppression list, using the Edit suppression rules button.
* Change the retry time period when creating or editing a channel configuration applying to the email channel.
* Understand how errors from different deliveries add up for the same address.

**Glossary:**

* **Soft bounce** *(product-specific)*: A temporary error for a given address that makes an email message fail; several retries are performed after it.
* **Error counter** *(product-specific)*: The count of errors for an email address. Each error increments it, and it is reinitialized when a delivery is successful after a retry.
* **Error threshold** *(product-specific)*: The limit of the error counter. When the error counter reaches it, the email address is added to the suppression list. In the Edit suppression rules screen, it is the allowed number of consecutive soft bounces.
* **Retry time period** *(product-specific)*: The timeframe in which any email message of the delivery that encountered a temporary error or soft bounce will be retried.

**Guardrails:**

* The error threshold is 5 errors in the default configuration (default).
* The error threshold must be an integer value between 1 and 20, meaning that the minimum number of retries is 1 and the maximum number is 20 (hard limit).
* Any error threshold value higher than 10 may cause deliverability reputation issues, as well as IP throttling or blocklisting by ISPs.
* By default, retries are performed for 3.5 days (or 84 hours) from the time the message was added to the email queue (default).
* The retry period cannot exceed 84 hours (hard limit).
* The minimum retry period is 6 hours for marketing emails and 10 minutes for transactional emails.

**Terminology:**

* Canonical name: Retry time period — variants: retry period
* Canonical name: Error threshold — variants: limit threshold, retry threshold

**FAQ:**

* **When is an address suppressed for the same delivery?** At the fifth encountered error within the retry time period, with the default threshold of 5 errors.
* **Are errors from different deliveries counted?** Yes. If there are different deliveries and two errors occur at least 24 hours apart, the error counter is incremented upon each error and the address is also suppressed at the fifth attempt. Errors are cumulative for each address.
* **What happens to the error counter when a delivery is successful after a retry?** The error counter of the address is reinitialized.
* **Where do I change the error threshold?** Go to Channels > Email settings > Suppression list, select the Edit suppression rules button and edit the allowed number of consecutive soft bounces.
* **Can I change how long retries are performed?** Yes. You can change the retry time period when creating or editing a channel configuration applying to the email channel, to ensure that retry attempts are not performed anymore when no longer needed.

**Examples:**

* You send an email on Monday with a retry time period set to 24 hours. The `emma.jones@mail.com` address fails to be delivered, the email is retried up to three times, and retrying stops upon reaching the 24-hour retry period. You send another email on Wednesday that also targets `emma.jones@mail.com`, which fails to be delivered twice. Provided no other delivery was attempted and successful between those two emails, the address is added to the suppression list given the cumulative impact of 3 + 2 errors.
* For a transactional email relating to password reset and containing a link valid for only a day, you may set the retry period to 24 hours.
* For a midnight sale, you may want to define a retry period of 6 hours.

**Related pages:**

* To learn more about the types of errors: [Delivery failure types](/help/using/reports/suppression-list.md)
* For deliverability reputation issues, IP throttling or blocklisting by ISPs that an error threshold higher than 10 may cause: [Get started with deliverability](/help/using/reports/deliverability.md)
* To change the retry time period: [channel configuration](/help/using/configuration/channel-surfaces.md)
* To adjust the email retry parameters when creating a channel configuration: [Configure email settings](/help/using/email/email-settings.md)

**Personas:**

* **admin:** Can modify the error threshold from Channels > Email settings > Suppression list, using the Edit suppression rules button. Can change the retry time period, 3.5 days (or 84 hours) by default, when creating or editing a channel configuration applying to the email channel. Can set a retry period of at most 84 hours, with a minimum of 6 hours for marketing emails and 10 minutes for transactional emails. The page states that any value higher than 10 may cause deliverability reputation issues, as well as IP throttling or blocklisting by ISPs. Where: "Guardrails".

**Onboarding:**

* **Level:** Experienced
* **First minimal step:** Go to Channels > Email settings > Suppression list and select the Edit suppression rules button.

+++

<!-- ai-section-version: 1 | source-hash: e3eead23 -->
