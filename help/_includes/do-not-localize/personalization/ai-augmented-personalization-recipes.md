---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page gives ready-to-use personalization recipes for dates, arrays, strings, conditional logic, and PQL edge cases, written in personalization editor syntax that can be copied directly into email, mobile, or push content in Adobe Journey Optimizer.

**Intents:**

* Display the current date or time in a readable format, compute a countdown in days to a profile date attribute, or compute a date X days before a profile date attribute.
* List the items of a profile array with `{{#each}}`, show the top N items of an array by price with `topN`, or render content only for array items that match a condition.
* Clean a string with `replaceAll` and reuse the result, include a literal double quote in JSON output, or render a month or day name in uppercase.
* Build multi-branch conditional content with `{%#if%}`, `{%else if%}`, and `{%else%}`, and display a fallback when a profile attribute may be null or missing.
* Reference a hyphenated XDM schema field name, a journey context event whose ID is a numeric string, or a string field that must be compared as a number or a boolean.

**Glossary:**

* `topN`: A PQL function that sorts an array by a numeric field in descending order and returns the top N items. `topN(profile.orders, price, 3)` returns the top 3 orders by `price`, not the first 3 items in the original array order.
* `dayOfWeek`: A function that returns 1 (Monday) through 7 (Sunday). It is for adapting content based on the day.
* `replaceAll`: A function that returns a new value and does not modify the original value.
* Loop alias: A name defined in `{{#each}}` with `as |order|`. A named loop alias makes the attribute available to both the Handlebars and PQL contexts, so the PQL evaluator can resolve the attribute reference in a `{%#if%}` condition inside the loop.
* Pattern characters `y` and `Y`: In date format patterns, lowercase `y` is the calendar year and uppercase `Y` is the week-based year.

**Guardrails:**

* `this.status` works in Handlebars expressions but is not resolved by the PQL evaluator inside `{%#if%}`.
* Backticks are only supported inside PQL expressions (`{%= ... %}`). They are not accepted in plain Handlebars interpolation (`{{...}}`).
* PQL is strongly typed: when a profile field is stored as a string and you need to compare it numerically, convert it first with `stringToNumber()`.
* When comparing the result of `dayOfWeek`, use the single `=` operator (PQL syntax), not `==`.

**Applicability:**

* `{{#each}}`: available in the personalization editor (email, mobile, push) only. Not supported in the journey condition activity.
* The IF/ELSEIF/ELSE pattern (`{%#if%}`, `{%else if%}`, `{%else%}`): works in email content and fragments.

**Terminology:**

* Canonical name: Experience Data Model — Acronym: XDM — variants: XDM schema
* Do not confuse: `dayOfWeek()` (adapts content based on the day) ≠ the Time condition, Day of the week option of the journey Condition activity (routes profiles differently in a journey based on the day of the week).

**FAQ:**

* **Does `topN` return the first N items of an array?** No. `topN` sorts the array by the numeric field in descending order and returns the top N items.
* **Why define a loop alias such as `as |order|` in `{{#each}}`?** So the PQL evaluator can resolve the attribute reference in a `{%#if%}` condition inside the loop. `this.status` is not resolved by the PQL evaluator inside `{%#if%}`.
* **Can I use `{{#each}}` in a journey condition activity?** No. For array filtering in conditions, use collection management functions.
* **How do I route profiles differently in a journey based on the day of the week?** Use the built-in Time condition, Day of the week option in the journey Condition activity, not `dayOfWeek()`.
* **How do I reference an XDM schema field name that contains hyphens?** Wrap it in backticks inside a PQL expression, so the hyphen is not interpreted as a subtraction operator. To render the value directly, evaluate it through a PQL expression or store it in a variable with `{% let %}` first.
* **How do I compare a string field to a number?** Convert it first with `stringToNumber()`, for example `{%= stringToNumber(profile.loyalty.pointsBalance) > 500 %}`.

**Examples:**

* Current date: `{%= formatDate(getCurrentZonedDateTime(), "MMMM dd, yyyy") %}` renders, for example, `April 11, 2026`. Other format patterns: `"dd/MM/yyyy"` gives `11/04/2026`, `"MM/dd/yyyy"` gives `04/11/2026`, `"EEEE, MMMM dd"` gives `Saturday, April 11`, and `"yyyy-MM-dd"` gives `2026-04-11`.
* Countdown: `{% let daysLeft = dateDiff(getCurrentZonedDateTime(), stringToDate(profile.loyalty.expiryDate)) %}` computes the number of days remaining until a profile date attribute, then `{%#if daysLeft > 0%}` renders the countdown or an expired message.
* X days before a date: `{%= formatDate(addDays(stringToDate(profile.subscription.endDate), -7), "MMMM dd, yyyy") %}` uses `addDays` with a negative offset. To also set a fixed time of day, such as 9 AM, combine it with `setHours`.
* Time only: `extractHours` and `extractMinutes` show only the time portion, with a leading-zero guard for minutes (`{%#if m < 10%}0{%/if%}`), for example `Your appointment is at 14:05.`
* Weekend detection: `{%#if dayOfWeek(getCurrentZonedDateTime()) = 6 or dayOfWeek(getCurrentZonedDateTime()) = 7%}` renders weekend content.
* Top N items: `{% let topOrders = topN(profile.orders, price, 3) %}`, then a `{{#each topOrders}}` loop. Because `topN` is a PQL function, it is assigned to a variable first with `{% let %}`.
* Conditional per array item: `{{#each profile.orders as |order|}}` with `{%#if order.status = "pending"%}` inside the loop.
* Reused string: `{% let cleanName = replaceAll(profile.person.name.firstName, "[^a-zA-Z]", "") %}`, then `{{cleanName}}` and `{%= upperCase(cleanName) %}`, for example `Hi John,` and `WELCOME-JOHN`.
* Double quote in JSON output (for example for a custom payload): escape it with a backslash (`\"`), as in `{ "greeting": "Hello \"{{profile.person.name.firstName}}\"" }`.
* Uppercase date: `{%= upperCase(formatDate(getCurrentZonedDateTime(), "MMMM")) %}` renders, for example, `APRIL`.
* Null-safe display: `{%#if profile.person.name.firstName%}` with an `{%else%}` fallback such as `Hi there,`, or inline with `isEmpty`: `Hi {%#if isEmpty(profile.person.name.firstName)%}valued customer{%else%}{{profile.person.name.firstName}}{%/if%},`.
* Boolean stored as a string: `{%= toBool(profile.consents.email.val) = true %}`.

**Best practices:**

* Use lowercase `y` (calendar year) rather than `Y` (week-based year) in date format patterns to avoid unexpected results at year boundaries.
* Use `{% let %}` to store the result of `replaceAll` and reference it multiple times without repeating the function call.

**Related pages:**

* For a complete reference of available functions: [Helper functions](/help/using/personalization/functions/helpers.md)
* For a complete reference of available functions: [Date/time functions](/help/using/personalization/functions/dates.md)
* For a complete reference of available functions: [String functions](/help/using/personalization/functions/string.md)
* For a complete reference of available functions: [Array functions](/help/using/personalization/functions/arrays-list.md)
* Before copying examples, to avoid the most common syntax errors: [Personalization best practices](/help/using/personalization/personalization-syntax.md)
* For routing profiles in a journey based on the day of the week: [Condition activity](/help/using/building-journeys/condition-activity.md)
* For array filtering in journey conditions: [collection management functions](/help/using/building-journeys/expression/collection-management-functions.md)

**Personas:**

* **developer:** Can reference a hyphenated XDM schema field name by wrapping it in backticks inside a PQL expression. Can reference a journey context event whose ID is a numeric string by wrapping the ID in backticks. Can convert a string field with `stringToNumber()` before comparing it numerically. The page states that backticks are only supported inside PQL expressions (`{%= ... %}`). Where: "PQL edge case recipes".

**Onboarding:**

* **Level:** Experienced
* **First minimal step:** Review the Personalization best practices before copying examples, to avoid the most common syntax errors.
* **Previous:** Before copying examples, to avoid the most common syntax errors: [Personalization best practices](/help/using/personalization/personalization-syntax.md)

+++

<!-- ai-section-version: 1 | source-hash: 8e05a63f -->
