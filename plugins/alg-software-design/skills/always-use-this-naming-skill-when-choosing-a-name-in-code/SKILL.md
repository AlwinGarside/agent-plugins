---
name: always-use-this-naming-skill-when-choosing-a-name-in-code
description: Use when selecting names for variables, methods and other entities; choose names which are precise, unambiguous, and intuitive.
metadata:
  credits: "John Ousterhout, A Philosophy of Software Design, 2nd ed. (2021)"
---

# Choosing Names

Take a bit of extra time to choose great names, which are precise, unambiguous, and intuitive.

Names are a form of abstraction — they provide a simplified way of thinking about a more complex underlying entity.

Good names are a form of documentation — they make code easier to understand and make it easier to find errors. Conversely, poor name choices increase the complexity of code and create ambiguities and misunderstandings that can result in bugs.

Choose names that help make code more obvious — when someone encounters the variable for the first time, their first guess about its behavior, made without much thought, should be correct.

Follow an investment mindset — take a little extra time up front to select good names, so it will be easier to work on the code in the future. Do not settle for mediocre names.

## Create an image

Create an image in the mind of the reader about the nature of the thing being named. A good name conveys a lot of information about what the underlying entity is, and, just as important, what it is not.

When considering a particular name, ask yourself: “If someone sees this name in isolation, without seeing its declaration, its documentation, or any code that uses the name, how closely will they be able to guess what the name refers to? Is there some other name that will paint a clearer picture?”

Of course, there is a limit to how much information you can put in a single name — names become unwieldy if they contain more than two or three words. Find just a few words that capture the most important aspects of the entity.

Focus attention on what is most important about the underlying entity while omitting details that are less important.

## Names should be precise

Avoid generic or vague names — readers should be able to tell what the name refers to without having to look at documentation.

- Avoid names that are ambiguous.
- Names should reflect the specific abstractions that the code implements.
- Names should provide information about what they hold or represent.
- Names should indicate what they refer to.
- Names of enumerated variables should make it clear what the value means.
- Names of boolean variables should always be predicates.
- If the name for a value indicates that it’s special but doesn’t say what the special meaning is, a more specific name may be better.
- Names should not create misleading impressions, e.g.:
  - don’t use a variable named `result` in a method or function with no return value;
  - in methods or functions that do actually have return values, then using the name `result` is reasonable only if the value will eventually become the return value.
- Choose names that are easy to distinguish.
- Choose names that clarify the relationship between types.

Like all rules, the rule about choosing precise names has a few exceptions. For example, it’s fine to use generic names like `i` and `j` as loop iteration variables, as long as the loops only span a few lines of code. If the use of a name spans less than ~25 rows, then it’s meaning will probably be obvious from the code so you don’t need a long name. If the use spans longer than that, or if the meaning is harder to figure out from the code, then a more descriptive name is in order.

Generally, the greater the distance between a name’s declaration and its uses, the longer the name should be.

It’s also possible for a name to be too specific, such as in this declaration for a method that deletes a range of text:

```c
void delete(Range selection) {...}
```

Here, the argument name `selection` is too specific, since it suggests that the text being deleted is the text currently selected in the user interface. However, this method can be invoked on any range of text, selected or not. Thus, the argument name should be more generic, such as `range`.

### Use names consistently

Certain variables are used over and over again. For each of these common usages, pick a name to use for that purpose, and use the same name everywhere. Consistent naming reduces cognitive load — once the reader has seen the name in one context, they can reuse their knowledge and instantly make assumptions when they see the name in a different context.

Consistency has three requirements:

1. always use the common name for the given purpose;
2. never use the common name for anything other than the given purpose;
3. make sure that the purpose is narrow enough that all variables with the name have the same behavior.

Sometimes you will need multiple variables that refer to the same general sort of thing. For example, a method that copies file data will need two block numbers, one for the source and one for the destination. When this happens, use the common name for each variable but add a distinguishing prefix.

Loops are another area where consistent naming can help. If you use names such as `i` and `j` for loop variables, always use `i` in outermost loops and `j` for nested loops. This allows readers to make instant (safe) assumptions about what’s happening in the code when they see a given name.

### Avoid extra words

Every word in a name should provide useful information; words that don’t help to clarify the variable’s meaning just add clutter.

- Do not add a generic noun such as `field` or `object` to a name (such as `fileObject`) if it doesn’t provide useful information.
- Do not include type information in names, such as Hungarian Notation. Modern IDEs display the type information automatically.
- Do not repeat the class name in an instance variable of a class if it is obvious from the context that the variable is part of the class.
