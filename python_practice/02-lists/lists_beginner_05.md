# Python Lists: Beginner Exercise 05 of 35

## Objective

Practice checking whether a value **is in a list**, and choosing what to do based on the answer.

## Problem

You keep a list of fruits you have in stock. Write a **complete program** that asks for a fruit. If you already have it, say so. If you don't, add it to the list.

## Requirements

1. Create a list variable named `fruits` containing these strings, in this order: `"mango"`, `"banana"`, `"papaya"`.
2. Ask the user for a fruit using exactly this prompt: `Enter a fruit: ` (with a space after the colon).
3. If the fruit is already in the list, print `<fruit> is already in the list.` and do not add it.
4. Otherwise, add it to the end of the list and print `<fruit> was added.`
5. In both cases, finish by printing the list and then the number of items.

`<fruit>` means the text the user typed.

## Input and output

- **Input:** one line of text. The check is **case-sensitive**: `Mango` and `mango` count as different. You do not need to change the text or check for empty input.
- **Output:** three lines after the prompt, in the format below.

## Examples

**Example 1**

```text
Enter a fruit: banana
banana is already in the list.
Fruits: ['mango', 'banana', 'papaya']
Total: 3
```

**Example 2**

```text
Enter a fruit: guava
guava was added.
Fruits: ['mango', 'banana', 'papaya', 'guava']
Total: 4
```

**Example 3**

```text
Enter a fruit: Mango
Mango was added.
Fruits: ['mango', 'banana', 'papaya', 'Mango']
Total: 4
```

## Constraints

- You may use `input()`, `print()`, `len()`, `if` / `else`, and list methods.
- Do not use loops, functions or slicing.
- Do not check each position one by one with `fruits[0]`, `fruits[1]`, and so on.

## Optional hint

Python has a two-letter keyword that asks, "is this value inside that collection?"

## What to submit

Send your code and the output from two runs: one with a fruit that is already listed, and one with a new fruit.
