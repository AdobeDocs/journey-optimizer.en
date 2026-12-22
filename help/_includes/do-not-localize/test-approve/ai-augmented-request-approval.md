---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** The page explains how to send a campaign or journey for approval with the Request Approval button, cancel the request while the campaign or journey is In review, and send a new approval request after the approvers request changes.

**Intents:**

* Send a campaign or journey for review by selecting the Request Approval button after creating the campaign or journey.
* For journeys, select Validate in the journey header and resolve any errors in the Alerts panel before requesting approval, and run Validate again after making changes before resubmitting the approval request.
* Provide a message for the approver(s) if necessary in the Request approval pane and select Send to submit the request.
* Cancel an approval request while the campaign or journey is In review by selecting the Cancel request button.
* Open a change request from the email or the alert to access the journey or campaign, make the requested changes, and send a new approval request.

**Glossary:**

* **Auto-approval workflow** *(product-specific)*: The workflow that is triggered when no approval policy applies to the selected object when the Request Approval button is selected.
* **Request approval pane** *(product-specific)*: The pane where you provide a message for the approver(s) if necessary and select Send to submit your request.

**Terminology:**

* Canonical name: approval policy — variants: Approval policy

**FAQ:**

* **When do campaigns show the Activate button?** If no approval policy is active for the Campaign object in a sandbox, campaigns show the Activate button, allowing you to activate them without needing approval. If one or more active approval policies exist for the Campaign object in a sandbox, all campaigns in that sandbox display the Request Approval button.
* **When do journeys show the Publish button?** If no approval policy is active for the Journey object, journeys display the Publish button, allowing you to publish directly. If one or more active approval policies exist for the Journey object in a sandbox, all journeys display the Request Approval button.
* **What does the Request Approval button check?** It checks if there is an active approval policy in your sandbox that applies to the campaign or journey. If an applicable approval policy is found, the campaign or journey is sent for review. If no approval policy is applicable, the campaign or journey is automatically approved and either activated or published.
* **What happens when I cancel an approval request?** The campaign or journey returns to the draft stage, and a notification is sent to the reviewers informing them that the request has been canceled. You can then make the necessary edits and resubmit the campaign or journey for approval.
* **What can approvers do once the approval request has been sent?** They can review it and either activate the journey/campaign to make it live or request changes if necessary.
* **How am I notified if the approvers request changes?** Through an email and a Journey Optimizer alert, which is accessible when selecting the bell icon on the top right of the screen, in the Requests tab.

**Related pages:**

* To validate a journey before requesting approval: [Learn about journey validation](/help/using/building-journeys/publish-journey.md#validate)
* To review and approve a request: [Learn how to review & approve a request](/help/using/test-approve/review-approve-request.md)

**Personas:**

* **marketer:** Can select the Request Approval button after creating a campaign or journey to send it for review. Can provide a message for the approver(s) if necessary in the Request approval pane and select Send to submit the request. Can cancel the approval request with the Cancel request button while the campaign or journey is in In review state. Can open a change request from the email or the alert, make the requested changes and send a new approval request. Where: "Send approval request".

**Onboarding:**

* **Level:** Beginner
* **First minimal step:** After creating your campaign or journey, select the Request Approval button.
* **Success check:** If an applicable approval policy is found, your campaign or journey will be sent for review.
* **Previous:** For journeys, select Validate in the journey header and resolve any errors before requesting approval: [Learn about journey validation](/help/using/building-journeys/publish-journey.md)
* **Next:** Once the approval request has been sent, approvers can review it and either activate the journey or campaign or request changes: [Learn how to review & approve a request](/help/using/test-approve/review-approve-request.md)

+++

<!-- ai-section-version: 1 | source-hash: 7fbf7a80 -->
