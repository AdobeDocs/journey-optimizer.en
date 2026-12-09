---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page lists the date time functions used to perform date and time operations on values within Journey Optimizer, with the syntax of each function and examples.

**Intents:**

* Adjust a date by a number of days, hours, minutes, months, seconds or years, using positive values to increment and negative values to decrement: `addDays`, `addHours`, `addMinutes`, `addMonths`, `addSeconds`, `addYears`.
* Extract or set a date component: `dayOfMonth`, `dayOfWeek`, `dayOfYear`, `weekOfYear`, `extractHours`, `extractMinutes`, `extractMonth` (written `extractMonths` in the page syntax), `extractSeconds`, `setDays`, `setHours`.
* Calculate an age or the difference between two dates: `age`, `ageInDays`, `ageInMonths`, `dateDiff`, `diffInSeconds`, `diffInMinutes`, `diffInHours`, `diffInMonths`, `diffInYears`.
* Compare dates or check a range: `compareDates` (returns 0, -1 or 1), `dateBetween` (inclusive on both bounds).
* Format a date time value with `formatDate`, with or without a locale.
* Get, convert or truncate a date-time: `getCurrentZonedDateTime`, `currentTimeInMillis`, `convertZonedDateTime`, `toUTC`, `toDateTime`, `truncateToStartOfDay`, `truncateToStartOfWeek`, `truncateToStartOfQuarter`, `truncateToStartOfYear`.

**Glossary:**

* Date-time field type: the input type `formatDate` requires; a field stored as a string type in the XDM schema must first be converted to date-time with a conversion function like `stringToDate()` or `toDateTime()`.
* Pattern characters: the letters of a `formatDate` pattern; some letters look similar but represent different concepts.
* Epoch milliseconds: the unit of the current time returned by `currentTimeInMillis`.
* ISO-8601 day numbering: the `dayOfWeek` return values, an integer from 1 (Monday) to 7 (Sunday).

**Guardrails:**

* The `now()` function is not available in the personalization editor; use `getCurrentZonedDateTime()` or `currentTimeInMillis()` instead for current date/time values.
* The `formatDate` format should be a valid Java DateTimeFormat pattern; if a date pattern is invalid, the date falls back to ISO standard format.
* `toDateTime` returns the epoch date as output for invalid input.
* In PQL, the comparison operator is `=` (single equals, not `==`).

**Terminology:**

* Canonical name: Date time functions.
* Acronym: XDM (Experience Data Model).
* Do not confuse: the personalization `dateDiff` (difference in number of days) ≠ the `dateDiff` of the journey expression editor, which also accepts `dateOnly` and `dateTimeOnly` parameters and returns milliseconds instead of days for `dateTime` and `dateTimeOnly` inputs.
* Do not confuse: `dayOfWeek()` (content personalization) ≠ the Time condition → Day of the week option of the journey Condition activity (routing profiles in a journey).
* Do not confuse (pattern characters): `y` (calendar year) ≠ `Y` (week-based year, ISO 8601, may differ at year boundaries); `M` (month-of-year) ≠ `m` (minute-of-hour); `d` (day-of-month) ≠ `D` (day-of-year).

**FAQ:**

* What can I use instead of `now()` in the personalization editor? `getCurrentZonedDateTime()` or `currentTimeInMillis()`.
* Can I pass a string field to `formatDate`? No. It requires a date-time field type; first convert the string with a conversion function like `stringToDate()` or `toDateTime()`.
* What happens if my `formatDate` pattern is invalid? The date falls back to ISO standard format.
* What does `compareDates` return? 0 if date1 is equal to date2, -1 if date1 comes before date2 and 1 if date1 comes after date2.
* Should I use `dayOfWeek()` to skip weekends in a journey? `dayOfWeek()` is designed for content personalization. To route profiles differently in a journey based on the day of the week (for example to skip weekends for a Wait activity), use the built-in Time condition → Day of the week option in the journey Condition activity.
* Are `ageInDays` and `ageInMonths` positive or negative? Negative for future dates and positive for past dates.

**Troubleshooting:**

* `mismatched input '(' expecting <EOF>`: a PQL syntax error that occurs when using `formatDate()` with a context event timestamp inline (`{%= formatDate(...) %}`). The most common causes are a numeric event ID that is not wrapped in backticks, or a timestamp field passed directly to `formatDate()` without first wrapping it in `toDateTime()` (context event timestamps are not automatically recognized as date-time values by `formatDate()`). To fix both issues, use the `{% let %}` assignment pattern.

**Examples:**

* Countdown in an email subject line or content (`dateDiff`): assign `{% let daysLeft = dateDiff(getCurrentZonedDateTime(), stringToDate(profile.loyalty.expiryDate)) %}`, then use `{%#if daysLeft > 0%}` to show the countdown (with `{%#if daysLeft > 1%}s{%/if%}` adding the plural) or, otherwise, "Your points have expired." (output example: `Your points expire in 7 days — use them before they're gone!`)
* Days remaining until an event (`dateDiff`): `{%= dateDiff(getCurrentZonedDateTime(), stringToDate(profile.events.subscriptionEndDate)) %}`.
* Detect weekends in personalized content (`dayOfWeek`): `{%#if dayOfWeek(getCurrentZonedDateTime()) = 6 or dayOfWeek(getCurrentZonedDateTime()) = 7%}` shows a weekend message, `{%else%}` a weekday message.
* Display the current time as HH:MM only (`extractHours`, `extractMinutes`): `{{h}}:{%#if m < 10%}0{%/if%}{{m}}`, where the leading-zero guard displays minutes below 10 as two digits (output example: `Your appointment is confirmed for 14:05.`).
* X days before a dynamic end date (`addDays`, `setHours`): `{%= addDays(stringToDate(profile.subscription.endDate), -7) %}`, or `{%= setHours(addDays(stringToDate(profile.subscription.endDate), -7), 9) %}` to also normalize the time to 9 AM.
* Timestamp from a journey event context attribute (`formatDate`): `` {% let appointmentDate = formatDate(toDateTime(context.journey.events.`1697323153`.timestamp), "dd/MM/yyyy HH:mm") %} `` rendered with `{{appointmentDate}}` (output example: `18/03/2026 14:30`).
* Lowercase short day name: `{%= lowerCase(formatDate(getCurrentZonedDateTime(), "EEE")) %}` returns `sun`, `mon`, `tue`, etc.
* Locale (`formatDate` with locale): `{%= formatDate(profile.timeSeriesEvents._mobile.hotelBookingDetails.bookingDate, "MM/dd/YY", "fr_FR") %}` returns the date in MM/dd/YY format and locale FRANCE.

**Related pages:**

* For the `dateDiff` function of the journey expression editor: [journey expression editor](/help/using/building-journeys/functions/date-functions.md)

**Personas:**

* **developer:** Can adjust, extract, set, compare, format, convert and truncate date-time values with functions such as `addDays`, `dateDiff`, `compareDates`, `formatDate`, `toUTC` and `truncateToStartOfDay`. The page states that the `now()` function is not available in the personalization editor; use `getCurrentZonedDateTime()` or `currentTimeInMillis()` instead. Where: "Intents".

**Onboarding:**

* **Level:** Experienced
* **First minimal step:** Write a date time function with its syntax, for example `{%= addDays(date, number) %}`.
* **Success check:** The function returns the output shown in the page example, for example `2024-11-11T17:19:51Z` for the `addDays` example input.
* **Next:** To use the dateDiff function of the journey expression editor, which also accepts dateOnly and dateTimeOnly parameters: [journey expression editor](/help/using/building-journeys/functions/date-functions.md)

+++

<!-- ai-section-version: 1 | source-hash: 4081a425 -->
