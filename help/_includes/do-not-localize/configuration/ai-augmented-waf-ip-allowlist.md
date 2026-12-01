---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** Administrators can declare the public egress IPs of their Web Application Firewall (WAF) per delegated subdomain in Journey Optimizer, so that only traffic originating from those IPs can reach the subdomain and all other inbound requests are rejected.

**Intents:**

* Understand the two steps that enabling WAF-only routing for a subdomain requires: DNS re-pointing and WAF egress IP declaration.
* View the subdomains that have at least one IP allowed from Administration > Channels > General Settings > Allowed list - IPs, and filter the inventory by channel type or search it by subdomain name.
* Add the public egress IPs of a WAF to the allowed list of a delegated subdomain with Add allowed IPs.
* Edit the allowed IPs of an existing subdomain by selecting the subdomain name in the inventory.
* Remove all allowed IPs of a subdomain with the Delete icon in the Actions column of the inventory, which fully lifts the WAF restriction for that subdomain.

**Glossary:**

* **Web Application Firewall (WAF):** A customer-managed firewall through which an organization can mandate that all requests to links hosted by Adobe Journey Optimizer flow before reaching the Adobe network.
* **WAF egress IPs** *(product-specific)*: The public IPs from which the WAF sends requests onward to Adobe. They are declared per delegated subdomain in Journey Optimizer.
* **DNS re-pointing:** The first of the two steps that enabling WAF-only routing for a subdomain requires.
* **Allowed list - IPs inventory** *(product-specific)*: The page that lists all subdomains that have at least one IP allowed, across all channel types (Email, Landing page, Mobile, Web). It shows the number of allowed IPs per subdomain and the author of the last modification.

**Guardrails:**

* Allowed IPs cannot be managed for subdomains used for public landing pages. The feature is currently not supported for these subdomains.
* IPv4, IPv6, and CIDR ranges are accepted. Malformed values are rejected inline before save.
* No duplicate IPs are allowed within the same subdomain. The same IP can be used across different subdomains.
* A non-blocking warning is shown when private or reserved IP ranges (RFC 1918, loopback, link-local) are entered. WAF egress IPs are normally public addresses.
* Only delegated and verified subdomains are selectable.
* Maximum 50 IP entries per subdomain (hard limit).
* Changes to the allowed list are cached and can take up to one hour to be enforced.
* The Subdomain field is read-only when editing allowed IPs: it cannot be changed after creation.
* Removing the last IP from a subdomain reopens it to all inbound traffic.
* Full removal requires typing the exact subdomain name to confirm. Explicit warnings are shown whenever an action would reopen a subdomain to all traffic.
* Removing all allowed IPs for a subdomain cannot be undone: IPs must be re-entered to restore the restriction. After the removal, inbound traffic is once again accepted from any source, including requests that bypass the WAF.
* Requests for subdomains without allowed IPs configured are not affected and continue to work as before.

**Prerequisites and permissions:**

* To access and manage the IP allowed list, you must have the View Allowed IPs and Manage Allowed IPs permissions.
* Enabling WAF-only routing for a subdomain requires the DNS records of the subdomain to be updated to route traffic to the organization's WAF instead of directly to Adobe's network edge.

**Terminology:**

* Canonical name: Web Application Firewall — Acronym: WAF — variants: firewall
* Canonical name: IP allowed list — variants: allowed list

**FAQ:**

* **What happens to a request that does not come from a declared WAF egress IP?** Journey Optimizer checks the source IP of the incoming request against the allowed list of the subdomain. If the IP does not match, the request bypassed the WAF and is rejected with a 403 Forbidden error.
* **How long do changes to the allowed list take to be enforced?** Changes to the allowed list are cached and can take up to one hour to be enforced.
* **Can the same IP be used for several subdomains?** Yes. The same IP can be used across different subdomains, but there can be no duplicate IPs within the same subdomain.
* **Which IP formats can be entered?** IPv4, IPv6, and CIDR ranges are supported, for example `203.0.113.42`, `2001:db8::1`, and `203.0.113.0/24`.
* **What happens when all allowed IPs of a subdomain are removed?** The WAF restriction is fully lifted for that subdomain, inbound traffic is once again accepted from any source, and the subdomain no longer appears in the inventory. You can reconfigure it at any time by adding IPs again for this subdomain.
* **Can allowed IPs be managed for subdomains used for public landing pages?** No. This feature is currently not supported for these subdomains.

**Troubleshooting:**

* **403 Forbidden error, the recipient sees a broken link:** The source IP of the request does not match the allowed list of the subdomain, which means the request bypassed the WAF. If incorrect WAF egress IPs are saved, Journey Optimizer rejects every incoming request for that subdomain, including legitimate ones from real recipients clicking links in communications, who receive a 403 error page. Misconfiguration breaks all links on the affected subdomain once the changes are enforced (up to one hour after saving).

**Best practices:**

* Always confirm the exact egress IPs with your security team before saving, and test on a non-production subdomain first if possible.

**Related pages:**

* For the subdomains used for public landing pages, which are not supported: [public landing pages](/help/using/landing-pages/lp-anonymous.md)
* For the View Allowed IPs and Manage Allowed IPs permissions: [Built-in Roles](/help/using/administration/ootb-permissions.md)
* To learn more on subdomains: [Subdomain delegation in Journey Optimizer](/help/using/configuration/about-subdomain-delegation.md)
* For the subdomains listed in the Subdomain drop-down list: [delegated subdomains](/help/using/configuration/delegate-subdomain.md)

**Personas:**

* **admin:** Can access and manage the IP allowed list with the View Allowed IPs and Manage Allowed IPs permissions. Can declare, per delegated subdomain, the public egress IPs of the Web Application Firewall in the Allowed list - IPs inventory. Can enter IPv4, IPv6, and CIDR ranges, with a maximum of 50 IP entries per subdomain. Can edit the allowed IPs of an existing subdomain by selecting the subdomain name in the inventory. Can remove all IPs of a subdomain with the Delete icon in the Actions column of the inventory. The page states that changes to the allowed list are cached and can take up to one hour to be enforced. Where: "Access and manage allowed IPs".

**Onboarding:**

* **Level:** Experienced
* **First minimal step:** Go to Administration > Channels > General Settings, and select Allowed list - IPs.
* **Success check:** After you select Save, the allowed list is applied and propagated to the edge, and the subdomain appears in the inventory.

+++

<!-- ai-section-version: 1 | source-hash: 62eb3ee6 -->
