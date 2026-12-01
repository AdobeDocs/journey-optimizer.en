---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** Explains how the Journey Optimizer suppression list works: how email addresses and domains are added to it, the suppression categories and the reasons for a delivery failure, and how to include suppressed addresses in a specific email delivery.

**Intents:**

* Understand why a suppression list protects your sending reputation and delivery rates.
* Identify how email addresses and domains are added to the suppression list.
* Interpret the suppression category and the reason for a delivery failure.
* Understand why profiles with Suppressed status appear in the Journey reports but not in the Sent metrics of the Email reports.
* Include the addresses on your suppression list in a specific email delivery when you have a compliance requirement.
* Control your outgoing messages using suppression and allow lists with the Journey Optimizer Suppression REST API.

**Glossary:**

* Suppression list: addresses and domains that you want to exclude from your deliveries, because sending to these contacts could hurt your sending reputation and delivery rates. The Journey Optimizer suppression list is managed at your own environment level, for a given sandbox: it gathers the email addresses and domains that are suppressed across all mailings in a single client environment, specific to an organization ID associated with a sandbox ID. For each address, the basic reason for being suppressed and the suppression category are displayed in the suppression list.
* Adobe global suppression list *(product-specific)*: the list, common across all Adobe customers, in which Adobe manages its updated list of known bad addresses that have been proven to be detrimental to engagement and mailing reputation, and ensures emails are not delivered to them.
* Hard bounce: a type of error when a delivery fails. A hard bounce indicates an invalid email address (an email address that does not exist) and involves a bounce message from the receiving email server that explicitly states that the address is invalid.
* Soft bounce: a type of error when a delivery fails. A soft bounce is a temporary email bounce that occurred for a valid email address.
* Feedback loop (FBL): offered by some ISPs, a feedback loop allows the email sender to be automatically notified when the user who receives an email chooses to mark it as spam.
* Suppression category *(product-specific)*: the category with which Journey Optimizer associates a delivery failure, after it determines why a message failed to be delivered to an email address. The suppression categories are:
    * Hard: hard bounces and spam complaints. The email address is automatically and immediately sent to the suppression list, after a single occurrence.
    * Soft: soft bounces. A soft bounce does not immediately send an address to the suppression list but increments an error counter; several retries are then performed, and the email address is sent to the suppression list once the error counter reaches the retry threshold.
    * Manual: email addresses and domains that were manually added to the suppression list.
* Reasons for a delivery failure: the possible reasons, each with its suppression category:
    * Invalid Recipient (Hard): the recipient's address is invalid or does not exist.
    * Soft Bounce (Soft): the message soft bounced for a reason other than DNS Failure, Mailbox Full, Relaying Denied and Challenge-Response, such as when sending over the allowed rate recommended by an ISP.
    * DNS Failure (Soft): the message bounced due to a DNS failure.
    * Mailbox Full (Soft): the message bounced due to the mailbox of the recipient being full and unable to accept more messages.
    * Relaying Denied (Soft): the message was blocked by the receiver because relaying is not allowed.
    * Challenge-Response (Soft): the message is a challenge-response probe.
    * Spam Complaint (Hard): the message was blocked because it was marked as spam by the recipient.
* Include suppression list in email delivery *(product-specific)*: an option in the Delivery section of the settings of an email action in a campaign, or of an Action activity with the Email channel selected in a journey, that includes the addresses on your suppression list in that specific email delivery.

**Guardrails:**

* The addresses and domain names contained in the Adobe global suppression list are hidden: only the number of excluded recipients is indicated in the delivery reports.
* Unsubscribed users' addresses cannot be sent to the suppression list, as they are not receiving emails from Journey Optimizer. Their choice is handled at the Experience Platform level.
* Not all email providers share user-level spam complaint (feedback loop) data. Gmail does not, unlike Yahoo Mail or Microsoft Outlook, and Gmail recipients who mark a message as spam are therefore not automatically added to the suppression list.
* Profiles with Suppressed status are excluded during the message sending process: the Journey reports show these profiles as having moved through the journey (Read Audience and message activities), while the Email reports do not include them in the Sent metrics, as they are filtered out prior to email sending.
* If you continue sending to addresses that hard bounced, or that soft bounced too many times, it may affect your delivery rates, because it tells ISPs that you may not be following email address list maintenance best practices, and therefore may not be a trustworthy sender.
* Sending to recipients after they submit a spam complaint may have a huge impact on your sending reputation, because it informs ISPs that you may send unwanted emails and may not listen to your recipients. This could lead to your IP address or sending domain being blocked, which can be avoided with the addresses of these recipients being on the suppression list.
* By default, Journey Optimizer excludes from every email delivery the addresses that are on your suppression list and on the Adobe global suppression list.
* When the Include suppression list in email delivery option is on, the following rules apply only to the email action of the campaign, or to the Action activity with the Email channel selected in the journey, where the option is on: the email is delivered to all the addresses on your suppression list, whatever their suppression category (hard bounces, spam complaints, soft bounces, or manual entries); the Adobe global suppression list is still honored, and addresses on that list remain excluded; consent and opt-out choices are always honored, and unsubscribed recipients do not receive the email.
* When you include suppressed addresses in an email delivery, inbox placement for the send may drop, and the sending reputation of the subdomain and its IPs can be damaged.

**Prerequisites and permissions:**

* Including suppressed addresses in an email delivery: this capability is available in Limited Availability. Contact your Adobe representative to gain access.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Experience Platform
* Canonical name: Internet service provider — Acronym: ISP — variants: Internet service providers, ISPs
* Canonical name: Feedback loop — Acronym: FBL
* Do not confuse: "Include suppression list in email delivery" ≠ "Send to suppressed email addresses", an option of the email channel configuration, which applies to transactional messages and to addresses suppressed due to spam complaint only.

**FAQ:**

* **Why use a suppression list?** ISPs and commercial spam filters track the overall reputation of email senders based on the IP addresses and sending domains they use, and if you do not take their feedback (such as spam complaints and bounces) into account, they rate your reputation down. The suppression list helps you honor the ISPs' feedback. The recipients whose email addresses are suppressed are automatically excluded from message delivery, which speeds up deliveries, as the error rate has a significant effect on delivery speed.
* **When is an address added to the suppression list?** Hard bounces and spam complaints automatically send the address to the suppression list after a single occurrence. Soft bounces increment an error counter, and the address is added when the error counter reaches the threshold after several retries. You can also manually add an address or a domain.
* **Are Gmail recipients who mark a message as spam automatically added to the suppression list?** No. Gmail does not share user-level spam complaint (feedback loop) data. To monitor Gmail deliverability, use open and click rate trends and Google Postmaster Tools.
* **Why do the Journey reports show profiles with Suppressed status that the Email reports do not include in the Sent metrics?** Profiles with Suppressed status are excluded during the message sending process and are filtered out prior to email sending. To find out the reason for all exclusion cases, you can use the Adobe Experience Platform Query Service.
* **Is a confirmation required to turn the Include suppression list in email delivery option on or off?** When you turn it on, you review the impacts in the confirmation dialog and select I agree; if you select Cancel, the option remains turned off. You can turn off the option at any time, and no confirmation is required.

**Best practices:**

* Sending to suppressed addresses is not a recommended email practice: use the Include suppression list in email delivery option only when you have a compliance requirement, for example when a communication must be demonstrably attempted to an address that previously bounced.
* When you include suppressed addresses in an email delivery, Adobe recommends isolating this traffic on a dedicated subdomain or IP pool and monitoring deliverability closely.

**Related pages:**

* To learn about the retries performed after soft bounces: [Learn more about retries](/help/using/configuration/retries.md)
* To manually add an address or a domain to the suppression list: [manually add an address or a domain](/help/using/configuration/manage-suppression-list.md)
* To learn more about opting-out: [opting-out](/help/using/privacy/opt-out.md)
* For the Read Audience activity in journeys: [Read Audience](/help/using/building-journeys/read-audience.md)
* For message activities in journeys: [message activities](/help/using/building-journeys/journey-action.md)
* To learn more about the Live Report: [Live Report](/help/using/reports/live-report.md)
* To learn more about the Customer Journey Analytics report: [Customer Journey Analytics report](/help/using/reports/report-gs-cja.md)
* To learn more about feedback loops: [Get started with deliverability](/help/using/reports/deliverability.md)
* For the Send to suppressed email addresses option of the email channel configuration: [Configure email settings](/help/using/email/email-settings.md)

**Personas:**

* **admin:** Can include the addresses on the suppression list in a specific email delivery if there is a compliance requirement. Can contact the Adobe representative to gain access to this capability, which is available in Limited Availability. Can turn on the Include suppression list in email delivery option in the Delivery section of the settings of an email action in a campaign. Can turn on the same option for an Action activity with the Email channel selected in a journey. Can turn off the option at any time, with no confirmation required. Where: "Include suppressed addresses in an email delivery".

**Onboarding:**

* **Level:** Intermediate, Experienced
* **First minimal step:** From the settings of a campaign email action, or of a journey Action activity with the Email channel selected, go to the Delivery section.

+++

<!-- ai-section-version: 1 | source-hash: 5271ca4e -->
