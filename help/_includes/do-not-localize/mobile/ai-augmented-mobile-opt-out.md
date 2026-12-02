---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** Learn how Adobe Journey Optimizer manages opt-out for SMS, MMS, and RCS messages through native inbound keywords, blocklists, short codes, and alphanumeric sender IDs.

**Intents:**

* Check which standard English-language reply messages Adobe Journey Optimizer handles by default for Short codes, Toll-Free and Long Code messages.
* Keep the default opt-out keywords functional when you define custom opt-out keywords in your SMS API credentials.
* Keep transactional SMS delivery uninterrupted after a customer responds STOP, by using a separate sender ID that has not been previously opted out.
* Give users other instructions to opt out from messages sent via Alphanumeric Sender ID.
* Confirm with your provider that it maintains a blocklist when you use a provider other than Sinch or Twilio and send an SMS via custom channel.

**Glossary:**

* **Native inbound keywords** *(product-specific)*: The standard English-language reply messages that Adobe Journey Optimizer handles by default for Short codes, Toll-Free and Long Code messages. Opt-Out: STOP, QUIT, CANCEL, END, UNSUBSCRIBE, NO. Opt-In: SUBSCRIBE, YES, UNSTOP, START, CONTINUE, RESUME, BEGIN. Help: HELP.
* **Blocklist**: A list that most SMS gateway providers maintain, ensuring that an SMS message is not delivered to an individual who has chosen to opt out.
* **Sender ID**: The sender of the Mobile message. The page names a short code or long number as examples.
* **Alphanumeric Sender ID**: A sender ID for one-way messaging only, which is unable to receive inbound messages.

**Guardrails:**

* Only Sinch and Infobip support Native keywords when used with Journey Optimizer.
* Custom opt-out keywords defined in your SMS API credentials override the default inbound keywords. Unless you include the default keywords explicitly along with your custom keywords in the Opt-Out Keywords field of your SMS configuration, only your custom keywords are recognized, and the default keywords no longer trigger opt-out actions.
* For direct integrations with Twilio, Infobip, or Sinch, Adobe Journey Optimizer stops the send based on the opt-out status.
* Journey Optimizer supports global opt-outs based on incoming keywords with different sender-IDs.
* To allow users to opt out from messages sent via Alphanumeric Sender ID, you must provide other instructions, such as writing to the Support team, calling a Support phone line, or texting another phone number or code.
* Mobile message communications may be subject to various legal compliance requirements depending on their nature, the location from where you are sending your Mobile messages, and the location of your recipients. Consult your legal counsel to ensure that your Mobile messaging communications conform to all applicable legal compliance requirements.

**Prerequisites and permissions:**

* When using Infobip, ensure that the Forwarding action is set to Pull configuration.
* If you plan to use two-way SMS (reply with STOP, QUIT, etc.), ensure that you have first sent at least one one-way SMS to establish the phone number to profile mapping.

**Applicability:**

* Adobe Journey Optimizer SMS STOP, START, HELP keywords: do not apply to Alphanumeric Sender IDs (Alpha Sender IDs).

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Mobile message — variants: SMS
* Canonical name: Alphanumeric Sender ID — variants: Alpha Sender ID, alphanumeric sender ID

**FAQ:**

* **Are any steps required to ensure that SMS opt-out capabilities are working in Adobe Journey Optimizer?** No. The keyword responses STOP, UNSTOP, START, QUIT, CANCEL, END, and UNSUBSCRIBE are automatically recognized, and profile opt-out statuses are updated in real time in Adobe Journey Optimizer.
* **Do the native inbound keywords trigger a reply to the recipient?** These keywords typically trigger an automatic standard reply from your third party provider. You can confirm this directly with your provider or via their documentation site.
* **Can a customer who responded STOP still receive transactional SMS from the same sender ID?** No. The provider blocks all subsequent SMS from that specific sender ID (short code or long number), including transactional messages. To ensure uninterrupted delivery of transactional SMS, use a separate sender ID that has not been previously opted out.
* **Where are inbound responses stored?** Inbound responses are stored in the AJO Email Tracking Dataset system dataset.

**Troubleshooting:**

* **Missing or delayed opt-out records**: Expired or misconfigured provider credentials prevent inbound keywords from updating the user profile.

**Related pages:**

* For privacy and opt-out management in general: [Learn more about privacy & opt-out management](/help/using/privacy/opt-out.md)
* For sending an SMS via custom channel with a provider other than Sinch or Twilio: [custom channel](/help/using/building-journeys/using-custom-actions.md)
* For the system datasets, including the one that stores inbound responses: [Get Started with datasets](/help/using/data/get-started-datasets.md)

**Personas:**

* **marketer:** Can include the default keywords explicitly along with custom keywords in the Opt-Out Keywords field of the SMS configuration to keep them functional. Can use a separate sender ID that has not been previously opted out to ensure uninterrupted delivery of transactional SMS. The page states that only Sinch and Infobip support Native keywords when used with Journey Optimizer. Where: "Native inbound keywords".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** If you plan to use two-way SMS, ensure that you have first sent at least one one-way SMS to establish the phone number to profile mapping.
* **Success check:** Profile opt-out statuses are updated in real time in Adobe Journey Optimizer.

+++

<!-- ai-section-version: 1 | source-hash: cf68c7c4 -->
