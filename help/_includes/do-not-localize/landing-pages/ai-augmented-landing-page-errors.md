---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page gives the cause and the fix for the errors that Adobe Journey Optimizer returns when you create, validate, publish, delete, or link to a landing page, grouped by feature.

**Intents:**

* Find the fix for a CJMMAS error returned when you create, validate, publish, delete, or link to a landing page.
* Fix a permission or access error on landing pages by asking your administrator to add a message permission or an access label of the landing page to your role.
* Resolve an error that occurs when you publish, edit, or delete a landing page and the status of the landing page does not allow it.
* Fix an error that occurs when a page does not have a URL, a name, or content, or when its URL is already used.
* Fix an error on the form of the primary page, the subscription list it uses, or the expiration of the primary page.
* Fix an error that occurs when a message or a landing page links to a landing page that is not published, does not exist, or has expired.

**Glossary:**

* CJMMAS *(product-specific)*: the prefix of landing page error codes, followed by an error number and an HTTP status (for example CJMMAS-3011-400).
* Expiration action *(product-specific)*: the action to run when the primary page expires: Redirect URL, Custom page, or Browser error. In the Custom page action, you select an existing subpage. For the Browser error action, you type the error text.

**Guardrails:**

* The HTML template size of the primary page and of a subpage is limited to 1 MB (hard limit).
* Only one form is allowed in the primary page.
* Only one confirmation or error action is allowed in the primary page.
* Duplicate subscription lists in the primary page are not allowed.
* Updating a published landing page is not permitted.
* A published landing page cannot be deleted.

**Prerequisites and permissions:**

* Landing pages use the message permissions.
* Read access to landing pages requires the View messages or Manage messages permission.
* Write and delete access to landing pages require the Manage messages permission.
* Publishing landing pages requires the Publish messages permission.
* To access a landing page that has access labels applied, your role needs one of those access labels.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: none

**FAQ:**

* **What prefix do landing page errors use?** CJMMAS, followed by an error number and an HTTP status. For the other error code prefixes, see the error codes reference.
* **How do I change a published landing page?** Unpublish the landing page, make the change, then publish it again. The same applies to adding a subpage.
* **How do I delete a published landing page?** Unpublish the landing page first, then delete it. Links to it from messages are broken once it is unpublished.
* **What do I do when a selected subscription list is not live?** Select a live subscription list, or check the start and end dates of the one you selected.
* **What details do I share if the error persists after I follow the steps?** Note the error code, the message, the request ID, and the campaign, journey, or activity concerned, and keep the logs or screenshots. Contact your administrator for a permission or access error, or contact Adobe Support with these details.

**Troubleshooting:**

* "Bad request. The landing page is in the process of being published. Please wait until publishing is complete and try again." (CJMMAS-3012-400): wait until the publication completes, then try again.
* "Unable to publish landing page. The landing page is already published or is in publishing state." (CJMMAS-3104-400): check the status of the landing page, and wait until the publication completes if it is being published.
* "Validation Error in the Landing Page." (CJMMAS-3107-400): open the alerts at the top right of the screen, resolve each error, then try again.
* "The URL of page ''{pageName}'' is already in use for another published landing page. Specify a unique URL and try again." (CJMMAS-3102-400): give the page a unique URL that no other published landing page uses.
* "The primary page does not contain a form component, but a subscription list is selected. To reset the page, add a form component and remove it." (CJMMAS-3223-422): add a form component to the primary page, then remove it, to clear the subscription list.
* "A subscription list is associated to the email text box in the primary page ''{pageName}'' but is not associated with a checkbox or a button. Please update the primary page and try again." (CJMMAS-3226-422): in the Form component, select the subscription list on a checkbox, or in the button Opt in action.
* "Duplicate subscription lists ''{subscriptionLists}'' present in the primary page ''{pageName}'' are not allowed. Please update the primary page to remove duplicates and try again." (CJMMAS-3227-422): use each subscription list only once in the form, either on a checkbox or in the additional update of the button, not in both.
* "Subpage ''{pageName}'' for expiry action contains contextual attributes of the primary page. Select a different subpage or remove the primary page contextual attributes from it." (CJMMAS-3303-422): select another subpage, or remove the contextual attributes of the primary page from it.
* "The message ''{sourceName}'' links to an expired landing page. Link to an unexpired landing page and try again." (CJMMAS-1308-400): link to a landing page that has not expired, or change the expiration date of the linked landing page.

**Related pages:**

* For the other error code prefixes: error codes reference (building-journeys/error-codes-reference.md)
* For all the support options: Getting support (building-journeys/error-codes-reference.md)
* To contact Adobe Support when an error persists: contact Adobe Support (start/user-interface.md)
* For permission errors on landing pages: Built-in permissions (administration/ootb-permissions.md)
* For the access label error CJMMAS-1078-403: Object level access control (administration/object-based-access.md)
* For publication and status errors and links to expired landing pages: Manage your landing pages (landing-pages/manage-lp.md)
* For page URL, name, publication and expiration errors: Create and publish landing pages (landing-pages/create-lp.md)
* To add the HTML content of a page in the page designer: Design the landing page content (landing-pages/design-lp.md)
* For invalid tag errors: Search, filter, organize (start/search-filter-categorize.md)
* For form errors: Landing pages guardrails (start/guardrails.md)
* For the HTML template size limit: Guardrails and limitations, Content authoring guardrails (start/guardrails.md)
* For subscription list errors: Create a subscription list (landing-pages/subscription-list.md)
* For form component errors: Create the landing page content (landing-pages/lp-content.md)
* For links to a landing page that does not exist: Add links & track messages (email/message-tracking.md)
* To get started with landing pages: Get started with landing pages (landing-pages/get-started-lp.md)

**Personas:**

* **marketer:** Can find the cause and the fix for the CJMMAS errors returned when creating, validating, publishing, deleting, or linking to a landing page. Can unpublish a published landing page, make the change, then publish it again, as updating a published landing page is not permitted. Can delete a published landing page only after unpublishing it first. Can keep one Form component on the primary page and remove the others. Can reduce the size of the HTML template to 1 MB or less. Can select the expiration action of the primary page among Redirect URL, Custom page, and Browser error. Can link to a landing page that has not expired, or change the expiration date of the linked landing page. Where: "Landing page errors".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Find the CJMMAS error code in the tables of this page, then follow the steps in its How to fix column.
* **Next:** If the error persists after you follow the steps: contact Adobe Support (start/user-interface.md)

+++

<!-- ai-section-version: 1 | source-hash: 15eebf62 -->
