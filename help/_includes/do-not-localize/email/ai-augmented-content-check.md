---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** Content checks in the Email Designer detect HTML and CSS issues in your email before sending, list them in the Content check pane by severity, and offer contextual details and one-click fixes where available.

**Intents:**

* Open the Content check pane and review the issues detected in an email.
* Understand the Error, Warning, and Info severity levels.
* Resolve unsupported HTML elements, CSS issues, and HTML size issues.
* Refresh a check result that shows the Stale check label.
* Understand why the estimated HTML and CSS size can differ from the delivered size.

**Glossary:**

* **Content check pane** *(product-specific)*: Pane of the Email Designer, opened from the Issues icon in the right rail, that lists all detected issues. When no issues are detected, it displays No issues detected and the corresponding icon is green.
* **Error** *(product-specific)*: Red severity level. A critical issue that will cause delivery or rendering failures. Resolve before sending.
* **Warning** *(product-specific)*: Orange severity level. A potential issue that may affect rendering in specific email clients. Recommended to review and resolve.
* **Info** *(product-specific)*: Blue severity level. An informational notice about a condition that does not block sending but may affect the long-term maintainability of your content.
* **Show details / Hide details** *(product-specific)*: Buttons available for some detected issues. Show details displays more context; Hide details collapses it.
* **Show fix** *(product-specific)*: Button that lets you apply a one-click fix where available. If the fix cannot be applied automatically, a message is displayed and you must manually solve the issue.
* **Stale check** *(product-specific)*: Label that appears when you make edits without saving, for checks calculated from the serialized content, such as CSS size. It indicates the result may no longer be accurate. Save your email to refresh the calculation.
* **Serialized content**: The version of your email as it is loaded or saved, not the live editing state in the Email Designer. The saved content can differ slightly from what you see while editing.
* **Estimated size**: HTML and CSS size values shown in the Email Designer, computed at authoring time. It is a worst-case upper-bound estimate, not the exact email a recipient will receive.

**Guardrails:**

* Total CSS size: Gmail's 16 KB limit. Total CSS size above it raises an Error and will cause rendering issues in Gmail.
* Total CSS size close to Gmail's 16 KB limit raises a Warning: it could cause rendering issues if more CSS is added.
* Total CSS size for a fragment above 3 KB raises a Warning: combining it with other fragments could cause the total email CSS to exceed Gmail's 16 KB limit.
* Estimated HTML size: Gmail's 100 KB limit. Estimated HTML size above it raises an Error and will cause rendering issues in Gmail. The actual HTML size may differ at send time.
* Estimated HTML size close to Gmail's 100 KB limit raises a Warning: it could cause rendering issues if more HTML is added.
* Estimated HTML size for a fragment above 20 KB raises a Warning: combining it with other fragments could cause the total email HTML to exceed Gmail's 100 KB limit.
* Size warnings are proactive signals: they are not hard blocks, and they do not reflect the exact size recipients will see.

**Terminology:**

* Canonical name: Content check — variants: content checks.
* Microsoft Outlook — Acronym: MSO.
* Do not confuse: "Show details" (shows more context on an issue) ≠ "Show fix" (lets you apply a one-click fix where available).
* Do not confuse: "Total CSS size" (the whole email, 16 KB limit) ≠ "Total CSS size for this fragment" (one fragment, 3 KB threshold).

**FAQ:**

* **Where are content checks displayed?** Content checks are always available in the Email Designer. The Issues icon in the right rail opens the Content check pane, where all detected issues are listed.
* **When are checks recalculated?** Most checks, such as unsupported HTML elements, empty divs, and HTML size, are recalculated each time you edit your email. Other checks, such as CSS size, need a save to refresh.
* **Do size warnings block sending?** No. Size warnings are proactive signals to help you optimize your email before sending; they are not hard blocks.
* **What does the size estimate include?** HTML structure, inlined CSS, all text content and personalization tokens at their placeholder length, all referenced fragments expanded inline, all branches of conditional blocks (if-else), and only the image reference (src URL), not the binary image data.
* **Why can the estimate differ from the delivered size?** At send time, only the branch matching the recipient's profile is rendered, resolved personalization values are usually shorter than their tokens, and the Optimize HTML size option, if enabled, strips whitespace, comments, and redundant characters.
* **What happens to emails that exceed the Gmail HTML size limit?** Emails exceeding the Gmail limit will be clipped for recipients. Gmail clips messages at approximately 102 KB of HTML.

**Troubleshooting:**

* Your content contains a `<script>` tag, which is not supported in any email system. Remove it to avoid delivery and rendering issues. (Error): locate and remove all `<script>` tags from your HTML content.
* Your content contains a `<base>` tag, which can cause link and resource resolution issues in the Email Designer. To fix, you need to remove it. (Error): remove the `<base>` tag from your HTML.
* Your content contains an HTML meta tag with refresh, which is not supported in the Email Designer. Remove it to prevent unexpected behavior. (Warning): remove the meta refresh tag from your HTML.
* Your content contains empty divs, which can cause layout issues in Microsoft Outlook (MSO). To fix this, remove the empty divs and use the spacing of sibling elements instead. (Warning): delete the empty `<div>` elements and adjust padding or margin on surrounding elements to maintain spacing.
* Content contains unused CSS rules. This could cause rendering issues in Gmail. (Warning): use Apply fix to automatically remove CSS rules that reference elements no longer present in the email.

**Examples:**

* Conditional content in the size estimate: a template showing 120 KB in the editor might produce a 60 KB email for most recipients, because only the branch matching the recipient's profile is rendered at send time.

**Best practices:**

* Total CSS size above Gmail's 16 KB limit: use Apply fix to remove unused CSS rules automatically, or manually simplify your styles. Close to the limit: use Apply fix to remove unused CSS rules, or reduce styles before adding more content.
* Total CSS size for a fragment above 3 KB: simplify the CSS in this fragment to keep the combined email CSS under 16 KB.
* Estimated HTML size above Gmail's 100 KB limit: reduce email content (remove unnecessary elements, simplify structure, or split content across multiple sends). Close to the limit: simplify content before adding more.
* Estimated HTML size for a fragment above 20 KB: reduce the HTML in this fragment to keep the combined email size under Gmail's 100 KB limit.

**Personas:**

* **marketer:** Can open the Content check pane from the Issues icon in the right rail and review issues by Error, Warning, and Info severity. Can use Show details for more context, Show fix to apply a one-click fix where available, and save the email to refresh a Stale check result. The page states that size warnings are proactive signals, not hard blocks. Where: "Access content checks".

**Onboarding:**

* **Level:** Beginner, Intermediate
* **First minimal step:** Select the Issues icon in the right rail to open the Content check pane.
* **Success check:** When no issues are detected, the pane displays No issues detected and the corresponding icon is green.
* **Next:** If the Optimize HTML size option is enabled, whitespace, comments, and redundant characters are stripped at send time, reducing the final payload: [Create an email](/help/using/email/create-email.md)

+++

<!-- ai-section-version: 1 | source-hash: 8b1fab2b -->
