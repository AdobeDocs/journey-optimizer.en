---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to access Helper functions from the personalization editor's function menu and lists the functions, helpers and operators by category, each with a one-line description and a link to its detailed page.

**Intents:**

* Access Helper functions from the personalization editor's function menu.
* Find a function, helper or operator by category: Functions, Helpers or Operators.
* Add a function to personalization code with the `+` icon.
* View a function description or add a function to favorites with the `...` icon.
* Open the detailed page of a function, helper or operator from its link.

**Glossary:**

* **Helper functions** *(product-specific)*: Functions that transform and manipulate data within personalized content, to perform calculations, format data, apply conditions and execute various operations. They leverage the Journey Optimizer templating language.
* **Personalization editor's function menu** *(product-specific)*: The place where Helper functions are available, organized into three categories.
* **Functions** (category): Data manipulation and transformation operations. Sub-categories: Aggregation and array functions, Date time functions, Map Functions, Math Functions, Object Functions, String Functions.
* **Helpers** (category): Conditional logic and utility functions, such as Default fallback value, Each, If, Let, Unless and With.
* **Operators** (category): Comparison and logical operators. Sub-categories: Arithmetic functions, Boolean functions, Comparison functions, Template Migration Functions.
* **Template Migration Functions** *(product-specific)*: Functions available to assist with migrating existing templates to Journey Optimizer: Compare via operator, Substring range, Compare To.

**Guardrails:**

* The functions and capabilities available in the personalization editor differ from the ones available in the Journey advanced expression editor.
* The `now()` function is only available in journey expressions.
* The Abort helper is marked Limited Availability.

**Terminology:**

* Canonical name: Helper functions. Variants: helper function.
* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer.
* Do not confuse: "Functions" (the category of data manipulation and transformation operations) ≠ "Helper functions" (all three categories: Functions, Helpers and Operators).
* Do not confuse: "To Date Time" in Date time functions (dates.md) ≠ "To Date Time" in String Functions (string.md). The page lists both, and each links to a different page.
* Do not confuse: "Equals" in String Functions (string.md) ≠ "Equals" in Comparison functions (operators.md), which checks if values are equal.
* Do not confuse: "Helpers" (the category) ≠ "Helper functions" (all three categories).

**FAQ:**

* **Where are Helper functions available?** From the personalization editor's function menu.
* **How do I add a function to my personalization code?** Select a category, select the `>` icon to expand sub-categories, then select the `+` icon next to a function.
* **How do I view a function description or add a function to my favorites?** Select the `...` icon.
* **Can I use the `now()` function in the personalization editor?** The page states that the `now()` function is only available in journey expressions.
* **Are the functions the same as in the Journey advanced expression editor?** No. The functions and capabilities available in the personalization editor differ from the ones available in the Journey advanced expression editor.
* **Which category holds conditional logic?** Helpers: conditional logic and utility functions.

**Related pages:**

* For personalization syntax guidelines: [Personalization syntax guidelines](/help/using/personalization/personalization-syntax.md)
* For the functions and capabilities of journey expressions: [Journey advanced expression editor](/help/using/building-journeys/expression/expressionadvanced.md)
* For aggregation functions such as Average, Count, Maximum, Minimum and Sum: [Average](/help/using/personalization/functions/aggregation.md)
* For array and list functions such as Distinct, In, Includes and Intersects: [Distinct](/help/using/personalization/functions/arrays-list.md)
* For date time functions: [Add Days](/help/using/personalization/functions/dates.md)
* For map functions: [Get](/help/using/personalization/functions/maps.md)
* For math functions: [Format number](/help/using/personalization/functions/math.md)
* For object functions: [Is null](/help/using/personalization/functions/objects.md)
* For string functions: [Concat](/help/using/personalization/functions/string.md)
* For helpers such as If, Each, Let and With: [Helpers](/help/using/personalization/functions/helpers.md)
* For arithmetic operators: [Addition](/help/using/personalization/functions/arithmetic-functions.md)
* For boolean, comparison and template migration functions: [And](/help/using/personalization/functions/operators.md)

**Personas:**

* **developer:** Can access Helper functions from the personalization editor's function menu, organized into Functions, Helpers and Operators. Can add a function to personalization code with the `+` icon, and view its description with the `...` icon. The page states that the `now()` function is only available in journey expressions. Where: "Access helper functions".

**Onboarding:**

* **Level:** Experienced
* **First minimal step:** Select a category in the personalization editor's function menu to view its sub-categories and available functions.
* **Next:** To read the detailed description of each helper, such as If, Each, Let and With: [Helpers](/help/using/personalization/functions/helpers.md)

+++

<!-- ai-section-version: 1 | source-hash: e0a80ae2 -->
