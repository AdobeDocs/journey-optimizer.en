---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page gives best practices to reduce SMS costs in Adobe Journey Optimizer by keeping messages short, avoiding special characters and UCS-2 encoding, and checking character counts before sending.

**Intents:**

* Keep an SMS message short enough to be billed as a single SMS part.
* Identify the characters that are counted as two characters in GSM encoding.
* Prevent an SMS message from being encoded using UCS-2.
* Verify the character count of an SMS message before sending it.
* Understand how Journey Optimizer reporting and provider reporting count SMS messages.
* Anticipate the effect of dynamic personalization on message length.

**Glossary:**

* **GSM 7-bit encoding:** The encoding that most SMS providers support, where a single SMS can contain up to 160 characters.
* **UCS-2 encoding:** The encoding the provider uses when the message includes non-GSM characters, such as Chinese or Arabic text, trademark symbols, or hard returns from rich-formatting tools.
* **Concatenation:** The automatic split of an SMS message that exceeds the single-SMS length into multiple SMS parts.
* **SMS part:** One unit of a message split by concatenation.
* **Simulate content:** *(product-specific)* The option of Journey Optimizer that offers simulation methods. During content simulation, Journey Optimizer displays a character count, including spaces.
* **Journey Optimizer reporting:** *(product-specific)* Counts the full SMS message as one send, regardless of SMS parts.
* **Provider reporting:** Reflects the actual number of SMS message parts used for delivery and should be referenced to confirm billing and any potential overages.

**Guardrails:**

* Journey Optimizer allows up to 1,500 characters in an SMS message body (hard limit). A warning appears when you exceed this limit, and messages beyond this threshold trigger an error.
* SMS messages are typically billed by providers based on a 160-character limit per message.
* With GSM 7-bit encoding, messages of less than 160 characters use 1 SMS part, messages of 161-306 characters use 2 SMS parts, and messages of 307-459 characters use 3 SMS parts.
* Characters such as `|`, `^`, `€`, `{`, `}`, `[`, `]`, `~` and `\` are counted as two characters in GSM encoding, so they can cause a message to exceed the 160-character limit more quickly.
* UCS-2 encoding supports only 70 characters per SMS. Using UCS-2 encoding may increase the character count and affect message billing with your service provider.
* The character count displayed during content simulation does not include characters generated through dynamic personalization or certain special characters.
* Dynamic personalization may increase the length of a message, for instance when a variable is substituted with a long first name.

**Terminology:**

* Canonical name: Mobile message — variants: SMS, SMS message
* Canonical name: GSM 7-bit encoding — variants: GSM encoding
* Canonical name: Concatenation — variants: split into multiple SMS parts
* Do not confuse: "x/1500 count" ≠ "per-message limit". The x/1500 count is a visual indicator of the technical payload limit, not the per-message limit, for example the 160-character GSM 7-bit limit.
* Do not confuse: "UTF-8 encoding" ≠ "GSM 7-bit encoding". Adobe supports UTF-8 encoding in the editor, which differs from GSM 7-bit encoding.

**FAQ:**

* **How many characters can an SMS message body contain in Journey Optimizer?** Up to 1,500 characters. A warning appears when you exceed this limit, and messages beyond this threshold trigger an error.
* **Why can one SMS message in Journey Optimizer cost more than one SMS?** Messages exceeding 160 characters in GSM 7-bit encoding are automatically split into multiple SMS parts (concatenation), and SMS messages are typically billed by providers based on a 160-character limit per message.
* **What causes UCS-2 encoding?** Non-GSM characters in the message, such as Chinese or Arabic text, trademark symbols, or hard returns from rich-formatting tools. Rich-text applications may also introduce hidden characters or line breaks that trigger UCS-2 encoding.
* **Does the character count in Simulate content include personalization?** No. The character count does not include characters generated through dynamic personalization or certain special characters.
* **Which report should be used to confirm SMS billing?** Provider reporting, which reflects the actual number of SMS message parts used for delivery. Journey Optimizer reporting counts the full message as one send, regardless of SMS parts.
* **How is the billing report received when Adobe is the SMS provider?** If Adobe is your SMS provider via Sinch, you receive the billing report separately on a monthly basis.

**Examples:**

* With UCS-2 encoding, a 200-character Unicode message is delivered in 3 SMS parts.

**Best practices:**

* To minimize costs, aim to keep SMS messages under 160 characters so they are billed as a single SMS part.
* Compose the final SMS message directly within Journey Optimizer or paste it from plain-text applications.
* Avoid using rich-text applications, as they may introduce hidden characters or line breaks that trigger UCS-2 encoding, potentially increasing both the number of SMS parts and associated costs.
* Use plain-text applications or either simulation method in Simulate content to verify character counts before sending.

**Personas:**

* **marketer:** Can use plain-text applications or either simulation method in Simulate content to verify character counts. Can view the character count, including spaces, that Journey Optimizer displays during content simulation. The page states that this count does not include characters generated through dynamic personalization or certain special characters. Where: "Check character count before sending".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Compose the final SMS message directly within Journey Optimizer or paste it from plain-text applications.

+++

<!-- ai-section-version: 1 | source-hash: df0e59a3 -->
