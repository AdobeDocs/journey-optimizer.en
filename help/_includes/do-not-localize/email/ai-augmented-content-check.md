---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** Content checks in the Email Designer of Journey Optimizer detect HTML and CSS issues in your email and list them in the Content check pane, so you can resolve them before sending.

**Intents:**

* Open the Content check pane by selecting the Issues icon in the right rail of the Email Designer, to see all detected issues.
* Interpret the three severity levels of the content checks: Error, Warning and Info.
* See more context on a detected issue with Show details, or apply a one-click fix with Show fix where one is available.
* Know which content checks are recalculated after each edit and when to save the email to refresh a check that shows the Stale check label.
* Resolve the content check messages listed for unsupported HTML elements, CSS issues and HTML size.
* Understand what the HTML and CSS size estimates of the Email Designer include and why they can differ from the delivered size.

**Glossary:**

* **Content check** *(product-specific)*: Automated technical validation in the Email Designer that detects HTML and CSS issues in your email before sending.
* **Content check pane** *(product-specific)*: The pane of the Email Designer, opened from the Issues icon in the right rail, where all detected issues are listed. When no issues are detected, it displays No issues detected and the corresponding icon is green.
* **Error** *(product-specific)*: Red severity level. A critical issue that will cause delivery or rendering failures. Resolve it before sending.
* **Warning** *(product-specific)*: Orange severity level. A potential issue that may affect rendering in specific email clients. It is recommended to review and resolve it.
* **Info** *(product-specific)*: Blue severity level. An informational notice about a condition that does not block sending but may affect the long-term maintainability of your content.
* **Serialized content** *(product-specific)*: The version of your email as it is loaded or saved, not the live editing state in the Email Designer. Checks such as CSS size are calculated from it, so the saved content can differ slightly from what you see while editing.
* **Stale check** *(product-specific)*: A label that appears on a check calculated from the serialized content when you make edits without saving, to indicate that the result may no longer be accurate.
* **Size estimate** *(product-specific)*: The HTML and CSS size values shown in the Email Designer. They are estimates computed at authoring time, a worst-case upper-bound estimate of the full rendered payload as it exists in the editor at that moment, not the exact email a recipient will receive.

**Guardrails:**

* Size warnings (for example, HTML exceeding 100 KB) are proactive signals to help you optimize your email before sending. They are not hard blocks, and they do not reflect the exact size recipients will see. They exist to help avoid emails being clipped by Gmail, which clips messages at approximately 102 KB of HTML, and slow rendering on mobile devices or on low-bandwidth connections.
* The HTML and CSS size estimate includes the HTML structure (all markup, tags, layout wrappers and inline styles), the inlined CSS, the text content, all referenced fragments expanded inline, all branches of conditional blocks (if-else), and the image reference (src URL) of each image.
* In the size estimate, personalization tokens are counted at their placeholder length (not their resolved value), and the binary image data is not counted.
* The Email Designer inlines styles before calculating size, which inflates the raw figure compared to an external stylesheet.

**Terminology:**

* Canonical name: Content check — variants: content checks
* Canonical name: Microsoft Outlook — Acronym: MSO
* Canonical name: Info — variants: informational notice
* Canonical name: Conditional blocks (if-else) — variants: conditional content

**FAQ:**

* **Are content checks always available in the Email Designer?** Yes. Select the Issues icon in the right rail to open the Content check pane.
* **What does the Stale check label mean?** It indicates that a check calculated from the serialized content, such as CSS size, may no longer be accurate because you made edits without saving. Save your email to refresh the calculation.
* **What happens if a fix cannot be applied automatically?** A message is displayed and you must manually solve the issue.
* **Do size warnings block sending?** No. Size warnings are proactive signals, not hard blocks, and they do not reflect the exact size recipients will see.
* **Why can the size shown in the Email Designer differ from the delivered size?** At send time, only the branch of conditional content matching the recipient's profile is rendered, resolved personalization values are usually shorter than the raw token length, and the Optimize HTML size option, if enabled, strips whitespace, comments and redundant characters.
* **Are images counted in the HTML size?** Only the image reference (src URL) is counted, not the binary image data itself.

**Troubleshooting:**

* "Your content contains a `<script>` tag, which is not supported in any email system. Remove it to avoid delivery and rendering issues." (Error): locate and remove all `<script>` tags from your HTML content.
* "Your content contains a `<base>` tag, which can cause link and resource resolution issues in the Email Designer. To fix, you need to remove it." (Error): remove the `<base>` tag from your HTML.
* "Your content contains an HTML meta tag with refresh, which is not supported in the Email Designer. Remove it to prevent unexpected behavior." (Warning): remove the meta refresh tag from your HTML.
* "Your content contains empty divs, which can cause layout issues in Microsoft Outlook (MSO). To fix this, remove the empty divs and use the spacing of sibling elements instead." (Warning): delete the empty `<div>` elements and adjust padding or margin on surrounding elements to maintain spacing.
* "Total CSS size exceeds Gmail's 16 KB limit and will cause rendering issues in Gmail." (Error): use Apply fix to remove unused CSS rules automatically, or manually simplify your styles.
* "Total CSS size is close to Gmail's 16 KB limit and could cause rendering issues if more CSS is added." (Warning): use Apply fix to remove unused CSS rules, or reduce styles before adding more content.
* "Total CSS size for this fragment exceeds 3 KB. Combining this with other fragments could cause the total email CSS to exceed Gmail's 16 KB limit and cause rendering issues." (Warning): simplify the CSS in this fragment to keep the combined email CSS under 16 KB.
* "Content contains unused CSS rules. This could cause rendering issues in Gmail." (Warning): use Apply fix to automatically remove CSS rules that reference elements no longer present in the email.
* "Estimated HTML size exceeds Gmail's 100 KB limit and will cause rendering issues in Gmail. The actual HTML size may differ at send time." (Error): reduce email content by removing unnecessary elements, simplifying the structure, or splitting content across multiple sends.
* "Estimated HTML size is close to Gmail's 100 KB limit and could cause rendering issues if more HTML is added. The actual HTML size may differ at send time." (Warning): simplify content before adding more. Emails exceeding the Gmail limit will be clipped for recipients.
* "Estimated HTML size for this fragment exceeds 20 KB. Combining this with other fragments could cause the total email HTML to exceed Gmail's 100 KB limit and cause rendering issues. The actual HTML size may differ at send time." (Warning): reduce the HTML in this fragment to keep the combined email size under Gmail's 100 KB limit.

**Examples:**

* Conditional content in a size estimate: a template showing 120 KB in the editor might produce a 60 KB email for most recipients, because only the branch matching the recipient's profile is rendered at send time.

**Related pages:**

* For the Optimize HTML size option, which strips whitespace, comments and redundant characters at send time: [Create an email, section Optimize email HTML size](/help/using/email/create-email.md)

**Personas:**

* **marketer:** Can open the Content check pane by selecting the Issues icon in the right rail of the Email Designer. Can view more context on some detected issues with Show details, and collapse it with Hide details. Can apply a one-click fix with Show fix where available. Can save the email to refresh a check result. The page states that if the fix cannot be applied automatically, a message is displayed and the issue must be solved manually. Where: "Access content checks".

**Onboarding:**

* **Level:** Beginner, Intermediate
* **First minimal step:** Select the Issues icon in the right rail of the Email Designer to open the Content check pane.
* **Success check:** When no issues are detected, the pane displays No issues detected and the corresponding icon is green.

+++

<!-- ai-section-version: 1 | source-hash: b8f957a2 -->
