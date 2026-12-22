---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** Journey Optimizer allows you to set up an approval process so that campaigns and journeys are reviewed and signed off by the appropriate stakeholders before they go live, with all approvals centrally managed and tracked in the user interface.

**Intents:**

* Set up an approval process that ensures campaigns and journeys are reviewed and signed off by the appropriate stakeholders before they go live.
* Assign the Approve & publish Campaigns and Approve & publish Journeys permissions to a role in the Permissions product.
* Understand the global approval process: approval policies setup, campaign or journey submission for approval, and review and approval.
* Monitor all the approval and change requests submitted for a given journey or campaign with the Show Audit Trail icon, located in the upper-right section of the journey canvas or the campaign review screen.

**Glossary:**

* **Approval policy** *(product-specific)*: Created by an admin user, it defines the conditions under which the policy should apply to journeys or campaigns.
* **Approver** *(product-specific)*: A user defined in the approval policy that applies to the journey or campaign. The approvers receive a notification and can review the journey or campaign content, audience, and settings.
* **In Review** *(product-specific)*: The state a campaign or journey enters when its creator submits it for approval.
* **Draft**: The state a campaign or journey returns to when an approver requests changes or when the approval request is canceled, so that it can be revised.

**Guardrails:**

* A campaign or journey in the In Review state is locked: no edits can be made unless the request is canceled. For a journey, this includes content configured in its Action activity.
* When several active approval policies could apply to the same journey or campaign, the policy that was activated most recently takes precedence. The approver user groups defined in that policy are the ones that are notified and that govern the request.
* Requestors cannot manually select which user group receives or routes the approval request. The user groups specified in the approval policy that applies are notified automatically.

**Prerequisites and permissions:**

* Before starting, make sure the approval-related permissions have been configured.
* To approve and publish journeys and campaigns, users need to be granted the Approve & publish Campaigns and Approve & publish Journeys permissions.
* The Approve & publish Campaigns permission requires the Campaigns resource to be added to the role, and the Approve & publish Journeys permission requires the Journeys resource. Both resources must be added separately.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: In Review — variants: In review

**FAQ:**

* **Do I need to create an approval policy for every campaign or journey?** No. Approval policies are conditional: you only need to create a policy if you want to enforce review for a specific set of campaigns or journeys, for example all scheduled campaigns created by a specific team. If no policy applies to a campaign or journey, the creator can publish directly without requesting approval.
* **What happens if the approver is unavailable?** The request stays In Review until an approver acts on it. You can cancel the request, which returns the item to Draft, and resubmit once the right approver is available. Admins can also update the approval policy to add additional approvers.
* **Can I edit a campaign or journey while it is In review?** No. To make changes, the user who submitted the approval request can cancel it, or an approver can request changes. Either action returns the item to Draft. Edit the campaign or journey, then submit it for approval again.
* **I do not see the Approve & publish permission in the drop-down: what should I check?** Ensure you are adding the correct resource first: the Campaigns resource for Approve & publish Campaigns and the Journeys resource for Approve & publish Journeys.
* **How does Journey Optimizer determine which approval policy applies if more than one policy could match?** The active approval policy that was activated most recently takes precedence.
* **If a requestor belongs to multiple user groups, can they choose which group the approval request is sent to?** No. The user groups specified in the approval policy that applies are notified automatically.

**Examples:**

* An approval policy that requires all scheduled campaigns created by a given user to be approved before activation.

**Related pages:**

* To assign approval-related permissions: [Manage users and roles](/help/using/administration/permissions.md)
* To set up approval policies that enforce review workflows for campaigns and journeys: [Create approval policies](/help/using/test-approve/approval-policies.md)
* To learn how policy precedence works when more than one approval policy could apply: [policy precedence](/help/using/test-approve/approval-policies.md#multiple-policies)
* To submit content for approval and track approval status: [Request approval](/help/using/test-approve/request-approval.md)
* To review, approve, or reject approval requests as an approver: [Review and approve requests](/help/using/test-approve/review-approve-request.md)
* To test content variations with sample input data, AI auto-generation, or simulated users: [Simulate content variations](/help/using/test-approve/simulate-sample-input.md)

**Personas:**

* **marketer:** Can build a journey or campaign and submit it for approval, after which it enters an In Review state. Can directly publish the campaign or journey without requiring approval if no approval policy applies. The page states that no edits can be made during the In Review state unless the request is canceled. Where: "Approval process overview".

**Onboarding:**

* **Level:** Beginner
* **First minimal step:** Build a journey or campaign and submit it for approval.
* **Success check:** The campaign or journey enters an In Review state, during which no edits can be made unless the request is canceled.
* **Previous:** An admin user creates an approval policy that defines the conditions under which it applies to journeys or campaigns: [Learn how to create approval policies](/help/using/test-approve/approval-policies.md)
* **Next:** The approvers defined in the approval policy that applies review the journey or campaign content, audience, and settings: [Learn how to review and approve a request](/help/using/test-approve/review-approve-request.md)

+++

<!-- ai-section-version: 1 | source-hash: 5a6936c7 -->
