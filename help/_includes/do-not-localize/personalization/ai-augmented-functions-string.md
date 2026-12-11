---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page lists the String functions you can use in the personalization editor, with the syntax of each function and, for most of them, an example.

**Intents:**

* Check if a string contains, starts with, ends with, equals or matches another string or pattern, with or without case sensitivity.
* Change the case of a string with `camelCase`, `titleCase`, `lowerCase` or `upperCase`, or remove white spaces with `leftTrim`, `rightTrim` or `trim`.
* Retrieve the host, path, protocol or fragment of a URL, or append a query parameter to a URL with `appendQueryParams`.
* Replace, mask, hash, encode or decode a string.
* Convert a string into a date-time, integer, number or boolean value.
* Store the result of `replaceAll` in a variable with `{% let %}` to reuse it.

**Glossary:**

* **String functions** *(product-specific)*: the functions listed on this page, used in the personalization editor. Each function is written in an expression such as `{%= camelCase(string) %}`.
* **`CASE_SENSITIVE` argument** *(product-specific)*: an optional parameter of `contains`, `doesNotContain`, `doesNotEndWith`, `doesNotStartWith`, `endsWith` and `startsWith` that determines if the check is case sensitive. Possible values: true (default) / false. For `startsWith`, the page states that it is set to true by default.
* **`{% let %}` assignment**: stores the result of `replaceAll` in a variable, so it can be referenced (for example as `{{cleanName}}`) without calling the function again.
* **Special regex characters**: the characters [., +, *, ?, ^, $, (, ), [, ], {, }, |, \.]. When the expression taken as second argument of `replaceAll` is one of them, the page says to use double back-slash.

**Guardrails:**

* `equalsAnyIgnoreCase` takes one to ten comparison strings.
* `like` supports two special characters: `%` represents zero or more characters, and `_` represents exactly one character.
* With `replaceAll`, chaining `replaceAll` inside itself or trying to reassign to the same profile variable is not supported.
* In `replaceAll`, regex has special handling of "\" and "+", and all regex expressions follow PQL escaping strategy.

**Terminology:**

* Canonical name: String functions — variants: String Functions.
* Canonical name: Personal Information — Acronym: PI.
* **Do not confuse:**
  * `equals` (with case sensitivity) ≠ `equalsIgnoreCase` (without case sensitivity).
  * `notEqualTo` (determines if a string is not equal to the specified string) ≠ `notEqualWithIgnoreCase` (compares two strings ignoring case).
  * `replace` (replaces a given substring with another substring) ≠ `replaceAll` (replaces all substrings that match the "regex" expression with the literal "replacement" string).
  * `like` (matches a specified pattern with `%` and `_`) ≠ `matches` (matches a specific regular expression).
  * `indexOf` (position of the first occurrence) ≠ `lastIndexOf` (position of the last occurrence).
  * `leftTrim` (white spaces from the beginning) ≠ `rightTrim` (white spaces from the end) ≠ `trim` (white spaces from the beginning and at the end).
  * `toDateTime` (converts string to date) ≠ `toDateTimeOnly` (converts an argument value into a date time only value, and accepts string, date, long and int field types).

**FAQ:**

* **Are `contains`, `startsWith` and `endsWith` case sensitive?** Yes, by default. The optional `CASE_SENSITIVE` argument set to false makes the check not case sensitive.
* **What do `indexOf` and `lastIndexOf` return if there is no match?** They return -1.
* **What does `decode64` return if the input is not valid Base64?** The original input string, unchanged.
* **What do `toDateTime` and `toDateTimeOnly` return for invalid input?** The epoch date. `stringToNumber` returns the same string as output for invalid input.
* **Does `replaceAll` modify the original value?** No. `replaceAll` returns a new string. To reuse the cleaned string multiple times, assign the result to a variable using `{% let %}`.
* **In which order does `replaceAll` replace substrings?** From the beginning of the string to the end: replacing "aa" with "b" in the string "aaa" results in "ba" rather than "ab".

**Examples:**

* `concat`: `{%= concat("Hello", " ", "World") %}` returns "Hello World".
* `contains` without case sensitivity: `{%= contains(profile.person.name.firstName, "A", false) %}` returns 'true' if the profile first name contains the letter A, in upper or lower case.
* `equalsAnyIgnoreCase`: `{%= equalsAnyIgnoreCase("Icon", "icon", "ambassador", "luminary") %}` returns `true`.
* `formatCurrency`: `{%= formatCurrency(56L,"en_GB") %}` returns £56.00.
* `appendQueryParams`: `{%= appendQueryParams("https://example.com/page", "utm_source", "email") %}` returns `https://example.com/page?utm_source=email`.
* `join`: `{%= join(["red", "green", "blue"], ",") %}` returns `red,green,blue`.
* `mask`: `{%= mask("123456789",1,2) %}` returns `1XXXXXX89`.
* `regexGroup`: `{%= regexGroup(emailAddress,"@(\\w+)", 1) %}` extracts the domain name from an email address.
* `replaceAll` with `{% let %}`: `{% let cleanName = replaceAll(profile.person.name.firstName, "[^a-zA-Z]", "") %}`, then reference the result as `{{cleanName}}` and as `{%= upperCase(cleanName) %}`.

**Best practices:**

* To reuse the result of `replaceAll` multiple times, assign it to a variable with `{% let %}`: the page calls this "the correct pattern".

**Personas:**

* **developer:** Can write String function expressions in the personalization editor on profile fields such as `profile.person.name.firstName`. Can store the result of `replaceAll` in a variable with `{% let %}` and reference it as `{{cleanName}}`. The page states that chaining `replaceAll` inside itself or trying to reassign to the same profile variable is not supported. Where: "Replace All".

**Onboarding:**

* **Level:** Experienced
* **First minimal step:** Assign the result of `replaceAll` to a variable using `{% let %}` to reuse the cleaned string multiple times.
* **Success check:** The page states that `{%= replaceAll("Hello World","World","AJO") %}` returns `Hello AJO`.

+++

<!-- ai-section-version: 1 | source-hash: ec5ae5ed -->
