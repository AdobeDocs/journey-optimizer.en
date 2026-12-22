---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page lists the Math functions that you use in the personalization editor, with the syntax and return type of each function and examples for some of them.

**Intents:**

* Find the Math function that matches the operation to apply to a number in the personalization editor.
* Read the syntax and return type of a Math function.
* Format a number for a given locale.
* Round a number down or up.
* Convert a value into an integer, a hexadecimal string, a percentage, a fixed number of decimal places or a string representation.

**Glossary:**

* **Math functions** *(product-specific)*: the functions that you use in the personalization editor, as listed on this page.
* **absolute**: converts a number to its absolute value. Syntax `{%= absolute(int) %}: int`.
* **formatNumber**: formats any number into its language-sensitive representation. It accepts a number and a string representing the locale, and returns a formatted string of the number in the desired locale. Syntax `{%= formatNumber(number/double,string) %}: string`.
* **random**: returns a random value between 0 and 1. Syntax `{%= random() %}: double`.
* **roundDown**: rounds down a number. Syntax `{%= roundDown(double) %}: double`.
* **roundUp**: rounds up a number. Syntax `{%= roundUp(double) %}: double`.
* **toHexString**: converts any number into its hexadecimal string. Syntax `{%= toHexString(number) %}: string`.
* **toInt**: converts any of these types (number, double, int, long, float, short, byte, boolean, string) into an integer. Syntax `{%= toInt(<valueToConvert>) %}: integer`.
* **toPercentage**: converts a number to percentage. Syntax `{%= toPercentage(double) %}: string`.
* **toPrecision**: converts a number to a fixed number of decimal places and returns a zero-padded string. The page states that it is equivalent to JavaScript `toFixed()` behavior. Syntax `{%= toPrecision(double,int) %}: string`.
* **toString**: converts any number into its string representation. Syntax `{%= toString(string) %}: string`.

**Terminology:**

* Canonical name: Math functions.
* Section headings and function names: "Absolute" = `absolute`, "Round down" = `roundDown`, "Round Up" = `roundUp`, "To hex string" = `toHexString`, "To Int" = `toInt`, "To Percentage" = `toPercentage`, "To Precision" = `toPrecision`, "To string" = `toString`. Use the function name in an expression.
* Do not confuse: `roundDown` ≠ `roundUp`.
* Do not confuse: `toInt` (returns an integer) ≠ `toPrecision` (returns a zero-padded string with a fixed number of decimal places).
* Do not confuse: `formatNumber` (language-sensitive representation in the desired locale) ≠ `toString` (string representation of the number).

**FAQ:**

* **Which Math function returns a random value?** The `random` function returns a random value between 0 and 1, as a double.
* **How do I format a number for a specific locale?** Use `formatNumber` with the number and a string representing the locale. You can use formatting and valid locales as summarized in the Oracle documentation and Supported locales pages that the page links to.
* **Which types can toInt convert?** Number, double, int, long, float, short, byte, boolean and string.
* **What does toPrecision return?** A zero-padded string with the number converted to a fixed number of decimal places, equivalent to JavaScript `toFixed()` behavior.
* **Which Math functions return a string?** `formatNumber`, `toHexString`, `toPercentage`, `toPrecision` and `toString`.

**Examples:**

* `formatNumber`: `{%= formatNumber(123456.789, "ar_EG") %}` returns a formatted string in Arabic corresponding to 123456.789 as input number.
* `toHexString`: `{%= toHexString(158) %}` returns the hexadecimal value of 158, 9e.
* `toInt`: `{%= toInt(42.6) %}` returns the integer value of 42.6, 42.
* `toString`: `{%= toString(12) %}` returns "12".

**Personas:**

* **developer:** Can use the Math functions in the personalization editor, such as `absolute`, `formatNumber`, `random`, `roundDown`, `roundUp`, `toInt`, `toPrecision` and `toString`, with the syntax and return type of each. Where: "Glossary".

**Onboarding:**

* **Level:** Experienced
* **First minimal step:** Use `{%= toHexString(158) %}` in the personalization editor to convert the number 158 into its hexadecimal string.
* **Success check:** The query returns the hexadecimal value of 158, 9e.

+++

<!-- ai-section-version: 1 | source-hash: a319082c -->
