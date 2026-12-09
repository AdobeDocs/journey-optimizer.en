---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page lists the arrays and list functions that make interaction with arrays, lists, and strings easier, and shows how to loop over an array with the Handlebars `{{#each}}` block helper.

**Intents:**

* Count the null values, or all the elements, of a list.
* Remove duplicate values from an array or list, or count its different values.
* Return the first item of an array, or sort an array and get its first `N` items.
* Check whether an item is or is not a member of an array or list, or whether two arrays have common members.
* Check whether one array is a subset or a superset of another array.
* Loop over an array in personalized content and render content for each item.

**Glossary:**

* **`countOnlyNull`**: counts the number of null values in a list.
* **`countWithNull`**: counts all the elements of a list, including null values.
* **`distinct`**: gets values from an array or list with duplicate values removed.
* **`distinctCountWithNull`**: counts the number of different values in a list, including the null values.
* **`head`**: returns the first item in an array or list.
* **`topN`**: sorts an array in descending order based on the given numerical expression and returns the first `N` items.
* **`bottomN`**: sorts an array in ascending order based on the given numerical expression and returns the first `N` items.
* **`in`**: determines if an item is a member of an array or list.
* **`includes`**: determines if an array or list contains a given item.
* **`intersects`**: determines if two arrays or lists have at least one common member.
* **`notIn`**: determines if an item is not a member of an array or list.
* **`subsetOf`**: determines if a specific array (array A) is a subset of another array (array B), that is, all elements in array A are elements of array B.
* **`supersetOf`**: determines if a specific array (array A) is a superset of another array (array B), that is, array A contains all elements in array B.
* **`{{#each}}`**: the Handlebars block helper that loops over an array and renders content for each item.
* **`@index`**: gives access to the current loop position (0-based) in `{{#each}}`.

**Guardrails:**

* For conditional rendering inside `{{#each}}`, `{% if %}` / `{% endif %}` are not supported: use `{%#if%}` / `{%/if%}` instead.
* `this.<field>` does not work inside PQL condition expressions: reference the field directly using the attribute name (for example `order.status`).

**Applicability:**

* `{{#each}}` applies: the personalization editor only (email body, mobile message, push content).
* `{{#each}}` does not apply: the journey condition activity.

**Terminology:**

* Canonical name: Arrays and list functions.
* Do not confuse: `topN` (descending order) ≠ `bottomN` (ascending order).
* Do not confuse: `countOnlyNull` (null values only) ≠ `countWithNull` (all elements, including null values).
* Do not confuse: `subsetOf` (all elements in array A are elements of array B) ≠ `supersetOf` (array A contains all elements in array B).

**FAQ:**

* **Is `notIn` the exact negation of `in`?** No. The `notIn` function also ensures that neither value is equal to null, so the results are not an exact negation of the `in` function.
* **What does `topN` or `bottomN` return when the array size is less than `N`?** It returns the entire sorted array.
* **What are the arguments of `topN` and `bottomN`?** The array or list that is to be sorted, the property in which to sort the array or list, and the number of items to be returned.
* **How do I filter or match items from an array inside a journey condition?** Use collection management functions instead of `{{#each}}`.

**Examples:**

* `distinctCountWithNull`: `{%= distinctCountWithNull([10,2,10,null]) %}` returns 3.
* `distinct`: `{%= distinct(person.orders.storeId).count() > 1 %}` specifies people who have placed orders in more than one store.
* `head` with `topN`: `{%= head(topN(orders,price, 5)) %}` returns the first of the top five orders with the highest price.
* `in`: `{%= in (person.birthMonth, [3, 6, 9]) %}` defines people with birthdays in March, June, or September.
* `intersects`: `{%= intersects(person.favoriteColors,["red", "blue", "green"]) %}` defines people whose favorite colors include at least one of red, blue, or green.
* `{{#each}}` list: `{{#each profile.purchases.items}}` with `- {{this.name}}: {{this.price}}&euro;` lists all items in the array, one line per item (for example `- Running shoes: 89&euro;`).
* `{{#each}}` with `@index`: `{{#each profile.preferences.languages}}` with `{{@index}}: {{this}}` outputs `0: English`, `1: French`, `2: Spanish`.

**Best practices:**

* Using the `{%#if%}` block inside `{{#each}}` is the recommended pattern to simulate a "break on condition": only the items matching the condition produce output.

**Related pages:**

* To filter or match items from an array inside a journey condition: [collection management functions](/help/using/building-journeys/expression/collection-management-functions.md)

**Personas:**

* **developer:** Can count, deduplicate, sort and check membership in arrays and lists with functions such as `countOnlyNull`, `distinct`, `topN`, `bottomN`, `in`, `notIn`, `intersects` and `subsetOf`. The page states that the `notIn` function also ensures that neither value is equal to null. Where: "Arrays and list functions".

**Onboarding:**

* **Level:** Experienced
* **First minimal step:** Use `{{@index}}` inside `{{#each profile.preferences.languages}}` to access the current loop position.
* **Success check:** The output shows each item with its 0-based position, for example `0: English`.
* **Next:** To filter or match items from an array inside a journey condition: [collection management functions](/help/using/building-journeys/expression/collection-management-functions.md)

+++

<!-- ai-section-version: 1 | source-hash: a3ad21eb -->
