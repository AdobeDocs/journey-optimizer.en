---
title: Math functions library
description: Math functions library
feature: Personalization
topic: Personalization
role: Developer
level: Experienced
exl-id: b9149ad6-2be7-4bdf-82eb-7ab52780cb4e
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: fda7be7c-b81e-42c0-95a9-616e5b893c03
    internal-label: Build expressions
  - id: e27fbada-1278-56f5-ac8f-e77b392cb15b
    internal-label: Personalization
role_v2:
  - id: ff6a42d2-313e-452e-93a6-792e4fad9ff8
    internal-label: Developer
level_v2:
  - id: d378ca77-2da1-4f39-ad92-1917fe974a38
    internal-label: Experienced
---
# Math Functions {#math}

Learn how to use Math functions in the personalization editor.

## Absolute {#absolute}

The `absolute` function is used to convert a number to its absolute value.

**Syntax**

```sql
{%= absolute(int) %}: int
```

## formatNumber {#format-number}

The `formatNumber` function is used to format any number into its language-sensitive representation.

It accepts a number and a string representing the locale, and returns a formatted string of the number in the desired locale.

**Syntax**

```sql
{%= formatNumber(number/double,string) %}: string
```

You can use formatting and valid locales as summarized in [Oracle documentation](https://docs.oracle.com/javase/8/docs/api/java/util/Locale.html) and [Supported locales](https://www.oracle.com/java/technologies/javase/jdk11-suported-locales.html){_blank}

**Example**

This query returns a formatted string in Arabic corresponding to 123456.789 as input number.

```sql
{%= formatNumber(123456.789, "ar_EG") %}
```

## Random {#random}

The `random` function is used to return a random value between 0 and 1.

**Syntax**

```sql
{%= random() %}: double
```

## Round down {#round-down}

The `roundDown` function is used to round down a number.

**Syntax**

```sql
{%= roundDown(double) %}: double
```

## Round Up {#round-up}

The `roundUp` function is used to round up a number.

**Syntax**

```sql
{%= roundUp(double) %}: double
```

## To hex string {#to-hex-string}

The `toHexString` function converts any number into its hexadecimal string.

**Syntax**

```sql
{%= toHexString(number) %}: string
```

**Example**

This query returns the hexadecimal value of 158 i.e., 9e.

```sql
{%= toHexString(158) %}
```

## To Int {#to-int}

The `toInt` function is used to convert any of these types (number, double, int, long, float, short, byte, boolean, string) into an integer.

**Syntax**

```sql
{%= toInt(<valueToConvert>) %}: integer
```

**Example**

This query returns the integer value of 42.6 i.e., 42.

```sql
{%= toInt(42.6) %}: integer
```

## To Percentage {#to-percentage}

The `toPercentage` function is used to convert a number to percentage.

**Syntax**

```sql
{%= toPercentage(double) %}: string
```

## To Precision {#to-precision}

The `toPrecision` function converts a number to a fixed number of decimal places and returns a zero-padded string.
This function is equivalent to JavaScript `toFixed()` behavior.

**Syntax**

```sql
{%= toPrecision(double,int) %}: string
```

## To string {#to-string}

The **toString** function converts any number into its string representation. 

**Syntax**

```sql
{%= toString(string) %}: string
```

**Example**

This query returns "12".

```sql
{%= toString(12) %} 
```

{{$include /help/_includes/do-not-localize/personalization/ai-augmented-functions-math.md}}
