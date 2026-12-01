---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** The page teaches deliverability best practices for Adobe Journey Optimizer, including how to reduce the complaint rate, leverage suppression lists, use monitoring tools, adapt message content, establish your reputation as a sender, implement DMARC, know about feedback loops and use SMTP relay.

**Intents:**

* Reduce complaint rates by rapidly honoring opt-out requests and therefore showing that you are a reliable sender.
* Monitor your deliverability with the reporting features of Journey Optimizer: the campaign and journey reports let you check how your deliveries are performing through real-time indicators that include the number of messages that are successfully executed, sent and delivered, and the number of messages that have been opened and of messages/links that have been clicked.
* Perform IP warmup workflows directly from the user interface when sending email on a brand new IP address.
* Set up a DMARC record for all the subdomains that you delegate to Adobe, to help mitigate the risk of legitimate emails being marked as spam or rejected, and prevent deliverability issues.
* Use SMTP relay when you want to route final email deliveries through your own MTAs and IPs, or to perform final validations on the emails before sending them to your recipients.

**Glossary:**

* **Deliverability:** A measure of the success of your deliveries reaching your recipients' inboxes. Deliverability problems are generally linked to protection against spam implemented by ISPs and mail server administrators.
* **Email deliverability:** The set of characteristics that determine a message's ability to reach its destination, via a personal e-mail address, within a short time, and with the expected quality in terms of content and format. These characteristics fall into four main categories: data quality, message and content, sending infrastructure, and reputation.
* **Deliverability rate:** The number of messages that hit the recipients' inboxes compared to the number of messages that were delivered. It depends on numerous factors, particularly limited spam complaints, low hard bounce rates, quality of the targeted addresses, message content and sender reputation.
* **Suppression list** *(product-specific)*: A list managed by Journey Optimizer that gathers spam complaints, hard bounces, and soft bounces that occur consistently. Recipients whose addresses are on the suppression list are excluded by default from all future deliveries, because sending to those contacts could hurt your sending reputation.
* **Feedback loop:** A service offered by some ISPs that allows the email sender to be automatically notified when the user who receives an email chooses to mark it as spam.
* **Domain-based Message Authentication, Reporting, and Conformance:** An email authentication method that allows domain owners to protect their domain from unauthorized use by malicious actors.
* **SMTP relay** *(product-specific)*: Journey Optimizer uses Adobe-owned MTAs and IPs to deliver your emails to the ISPs. With SMTP relay, your emails are relayed to SMTP servers hosted by your organization instead of being sent directly from Journey Optimizer to ISPs.

**Guardrails:**

* For customers licensing Healthcare Shield, Adobe uses TLS 1.2 to secure the data exchange between users' systems (recipients) and Journey Optimizer (sender). If the receiving mail server does not support TLS 1.2, customers will experience deliverability issues including email bouncing back to the originating sender.
* Not all ISPs provide a traditional FBL. Mailbox providers that do not return per-recipient spam complaints include Gmail / Google Workspace, Apple iCloud (icloud.com, me.com, mac.com) and Corporate Microsoft 365 / Exchange Online. Together, these providers represent the majority of consumer and business inboxes.
* Gmail does not offer individual level feedback and cannot be used to track spam complaints to individual recipients. For Gmail / Google Workspace, reporting is aggregate only, via Google Postmaster Tools (Feedback-ID; not per-recipient).
* For Corporate Microsoft 365 / Exchange Online, the Junk Mail Reporting Program covers the consumer Outlook.com network only, and tenant junk reports from corporate M365 environments do not return to the sender.
* A recipient using Gmail / Google Workspace, Apple iCloud or Corporate Microsoft 365 / Exchange Online who marks a message as spam will not automatically appear in the suppression list: the absence of an entry in the suppression list is expected for recipients using those providers.
* The SMTP relay capacity is available on demand: contact your Adobe representative.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Internet service provider — Acronym: ISP
* Canonical name: Feedback loop — Acronym: FBL
* Canonical name: Domain-based Message Authentication, Reporting, and Conformance — Acronym: DMARC
* Canonical name: Transport Layer Security — Acronym: TLS
* Canonical name: Mail Transfer Agent — Acronym: MTA
* Canonical name: Junk Mail Reporting Program — Acronym: JMRP
* Canonical name: Microsoft 365 — variants: M365
* Synonyms: "complaint" = "spam complaint"

**FAQ:**

* **What happens after an end user generates a complaint that the ISP sends back to Adobe?** The email address is automatically added to the suppression list and excluded from future deliveries. Sending emails to users who marked them as spam negatively impacts the sender reputation and may cause deliverability issues.
* **In which traditional FBLs are Adobe customers automatically enrolled?** All Adobe customers are automatically enrolled in the traditional FBLs of 1&1, AOL, BlueTie, Comcast, Fastmail, Gandi, Italia Online, La Poste, Liberty Global (Chello, UPC, Unity Media), Locaweb, Mail.RU, Microsoft, OpenSRS, Rackspace, SEZNM, SFR, SilverSky, Swisscom, Synacor, Telecom Italia, Telenet, Telenor, Telstra, Terra, UOL, Virgin Media, Yahoo and Ziggo. Adobe performs regular audits to ensure the latest available FBLs are added.
* **Will a recipient using Gmail / Google Workspace, Apple iCloud or Corporate Microsoft 365 / Exchange Online who marks a message as spam automatically appear in the suppression list?** No. None of these providers return per-recipient complaints, which means that the absence of an entry in the suppression list is expected for recipients using them.
* **When do you need to establish your reputation as a sender?** When you recently moved to another email service provider, IP address, or email domain or subdomain. Otherwise, your deliveries might be blocked or moved to the spam folder of the recipients' mailbox.
* **How is the SMTP relay capacity made available?** It is available on demand: contact your Adobe representative.

**Best practices:**

* As a general rule, do not try to get in the way of recipients who want to opt-out by requiring them to fill out fields such as their email address or name.
* The unsubscription landing page should have one validation button only.
* Pay extra care when requesting additional confirmation for an unsubscription: a user may have two email addresses redirected to the same box (for example, firstname.lastname@club.com and firstname.lastname@internet-club.com). If the profile is able to remember the first address only and wishes to unsubscribe via a message sent to the other one, the form will refuse the unsubscription because the encrypted identifier and the email address entered will not match.
* Sender name and address (a principle to follow when designing your message content, to improve your deliverability rate and make sure that your emails reach your recipients): the address has to explicitly identify the sender, the domain has to be owned by and registered to the sender, and the domain registry must not be privatized.
* Unsubscribe link and landing page (a principle to follow when designing your message content, to improve your deliverability rate and make sure that your emails reach your recipients): the unsubscribe link is essential; it must be visible and valid, and the form must be functional.

**Related pages:**

* To reduce complaint rates by honoring opt-out requests: [Learn more about opt-out management](/help/using/privacy/opt-out.md)
* For the suppression list that Journey Optimizer manages: [Learn more about the suppression list](/help/using/reports/suppression-list.md)
* To monitor your deliverability with the campaign and journey reports: [live report](/help/using/reports/live-report.md)
* To monitor your deliverability with the campaign and journey reports: [all time report](/help/using/reports/report-gs-cja.md)
* For designing email content: [Learn more about designing email content](/help/using/email/get-started-email-design.md)
* For IP warmup when sending email on a brand new IP address: [Learn more about IP warmup plans](/help/using/configuration/ip-warmup-gs.md)
* To set up a DMARC record for the subdomains that you delegate to Adobe: [Learn more about DMARC record](/help/using/configuration/dmarc-record.md)

**Personas:**

* **admin:** Can set up a DMARC record for all the subdomains delegated to Adobe. Can perform IP warmup workflows directly from the user interface when sending email on a brand new IP address. Can choose to have emails relayed to SMTP servers hosted by the organization instead of being sent directly from Journey Optimizer to ISPs. Can request the SMTP relay capacity on demand by contacting the Adobe representative. Can monitor deliverability through the real-time indicators of the campaign and journey reports. The page states that Gmail / Google Workspace, Apple iCloud and Corporate Microsoft 365 / Exchange Online do not return per-recipient complaints. Where: "Intents".

**Onboarding:**

* **Level:** Intermediate, Experienced
* **First minimal step:** Use the reporting features offered by Journey Optimizer to monitor your deliverability.
* **Success check:** The campaign and journey reports display real-time indicators such as the number of messages successfully executed, sent and delivered.
* **Next:** To set up a DMARC record for all the subdomains that you delegate to Adobe: [Learn more about DMARC record](/help/using/configuration/dmarc-record.md); To perform IP warmup workflows when sending email on a brand new IP address: [Learn more about IP warmup plans](/help/using/configuration/ip-warmup-gs.md)

+++

<!-- ai-section-version: 1 | source-hash: de59a5c6 -->
