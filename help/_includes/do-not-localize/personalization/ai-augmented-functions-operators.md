---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page is a reference for the operators: Boolean functions (`and`, `or`), comparison functions (`=`, `!=`, `>`, `>=`, `<`, `<=`) and the Template Migration Functions `ampCompare`, `ampSubstr` and `compareTo`.

**Intents:**

* Combine two conditions with a logical conjunction (`and`) or a logical disjunction (`or`).
* Check whether a value or expression is equal (`=`) or not equal (`!=`) to another value or expression.
* Compare two values with `>`, `>=`, `<` or `<=`, for example on a profile birth year.
* Compare two values with a comparison operator given as an integer, using `ampCompare`.
* Return a portion of a string between a start index and an end index, using `ampSubstr`.
* Compare two strings lexicographically, using `compareTo`.

**Glossary:**

* **Boolean functions:** functions used to perform boolean logic on different elements. The page documents `and` and `or`.
* **`and`:** creates a logical conjunction. Syntax: `{%= query1 and query2 %}`.
* **`or`:** creates a logical disjunction. Syntax: `{%= query1 or query2 %}`.
* **Comparison functions:** functions used to compare between different expressions and values, returning true or false accordingly.
* **`=` (equals):** checks whether one value or expression is equal to another value or expression. Syntax: `{%= expression = value %}`.
* **`!=` (not equal):** checks whether one value or expression is not equal to another value or expression. Syntax: `{%= expression != value %}`.
* **`>` (greater than):** checks if the first value is greater than the second value. Syntax: `{%= expression1 > expression2 %}`.
* **`>=` (greater than or equal to):** checks if the first value is greater than or equal to the second value. Syntax: `{%= expression1 >= expression2 %}`.
* **`<` (less than):** checks if the first value is less than the second value. Syntax: `{%= expression1 < expression2 %}`.
* **`<=` (less than or equal to):** checks if the first value is less than or equal to the second value. Syntax: `{%= expression1 <= expression2 %}`.
* **Template Migration Functions** *(product-specific)*: functions available in the personalization editor to assist with migrating existing templates to Journey Optimizer.
* **`ampCompare`** *(product-specific)*: compares two values using the specified comparison operator. Syntax: `{%= ampCompare(value1, value2, operator) %}`, where `operator` is an integer representing the comparison operator to use.
* **`ampSubstr`** *(product-specific)*: returns a portion of a string between the specified start and end indices. Syntax: `{%= ampSubstr(string, startIndex, endIndex) %}`, where `startIndex` and `endIndex` are integers.
* **`compareTo`** *(product-specific)*: compares two strings lexicographically. Syntax: `{%= compareTo(string1, string2) %}`. It returns a negative integer if the first string comes before the second, zero if they are equal, or a positive integer if the first string comes after the second.

**Terminology:**

* Canonical name: Operators.
* Synonyms: "equals" = `=`; "not equal" = `!=`; "greater than" = `>`; "greater than or equal to" = `>=`; "less than" = `<`; "less than or equal to" = `<=`; "Compare via operator" = `ampCompare`; "Substring range" = `ampSubstr`; "Compare To" = `compareTo`.
* Do not confuse: `>` (born strictly after 1970 in the page example) ≠ `>=` (born in or after 1970); `<` (born before 2000) ≠ `<=` (born in 2000 or before).
* Do not confuse: comparison functions (return true or false) ≠ `compareTo` (returns a negative integer, zero or a positive integer).

**FAQ:**

* **How do I combine two conditions so that both must be true?** Use the `and` function, which creates a logical conjunction: `{%= query1 and query2 %}`.
* **How do I check that a profile attribute is not a given value?** Use the `!=` (not equal) function, for example `{%= profile.homeAddress.country != "France" %}`.
* **What do comparison functions return?** They return true or false accordingly.
* **What are Template Migration Functions for?** They are available in the personalization editor to assist with migrating existing templates to Journey Optimizer.
* **What does `compareTo` return?** A negative integer if the first string comes before the second, zero if they are equal, or a positive integer if the first string comes after the second.
* **How is the comparison operator given to `ampCompare`?** As an integer representing the comparison operator to use.

**Examples:**

* `and`: `{%= profile.homeAddress.country = "France" and profile.person.birthYear = 1985 %}` returns all people with home country as France and birth year of 1985.
* `or`: `{%= profile.homeAddress.country = "France" or profile.person.birthYear = 1985 %}` returns all people with home country as France or birth year of 1985.
* `=`: `{%= profile.homeAddress.country = "France" %}` checks if the home address country is France.
* `>`: `{%= profile.person.birthYear > 1970 %}` defines people born strictly after 1970.
* `>=`: `{%= profile.person.birthYear >= 1970 %}` defines people born in or after 1970.
* `<`: `{%= profile.person.birthYear < 2000 %}` defines people born before 2000.
* `<=`: `{%= profile.person.birthYear <= 2000 %}` defines people born in 2000 or before.
* `ampCompare`: `{%= ampCompare(profile.person.age, 18, 4) %}`.
* `ampSubstr`: `{%= ampSubstr("Hello World", 0, 5) %}` returns the first five characters of the string "Hello World", that is `Hello`.
* `compareTo`: `{%= compareTo("apple", "banana") %}`.

**Personas:**

* **developer:** Can write personalization expressions with the Boolean functions `and` and `or`, and the comparison functions `=`, `!=`, `>`, `>=`, `<` and `<=`. Can use the Template Migration Functions `ampCompare`, `ampSubstr` and `compareTo` in the personalization editor to compare values and extract substrings. Where: "Operators".

**Onboarding:**

* **Level:** Experienced
* **First minimal step:** Combine two conditions with the `and` function, using the syntax `{%= query1 and query2 %}`.

+++

<!-- ai-section-version: 1 | source-hash: e4432c3e -->
