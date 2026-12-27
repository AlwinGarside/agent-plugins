---
name: always-use-this-comment-skill-when-writing-code-comments
description: Use these guiding principles when adding or changing code comments.
---

Statements in a programming language can’t capture all of the important information that was in the mind of the developer when the code was written. Comments record this information so that developers who come along later can easily understand and modify the code. The guiding principle for comments is that **comments should describe things that aren’t obvious from the code**.

There are many things that aren’t obvious from the code. Sometimes it’s low-level details that aren’t obvious. Sometimes it’s not clear why code is needed, or why it was implemented in a particular way. Sometimes there are rules the developer followed.

Without comments, future developers will have to rederive or guess at the developer’s original knowledge; this will take additional time, and there is a risk of bugs if the new developer misunderstands the original designer’s intentions.

Good comments should:

- provide developers with the information they need to make changes;
- make it easy for developers to ignore information that is irrelevant;
- reduce unknown unknowns by clarifying the structure of the system;
- clarify dependencies;
- fill in gaps to eliminate obscurity.

## Comments should describe things that aren’t obvious from the code

Comments should record all the important information that was in the mind of the developer when the code was written, so that developers who come along later can easily understand and modify the code.

- Describe things that aren’t obvious from the code. For example,
  - non-obvious low-level details;
  - why code is needed;
  - why it is implemented in a particular way;
  - rules the developer followed.

Developers should be able to understand the abstraction provided by a module without reading any code other than it’s externally visible declarations.

## Don’t repeat the code

Make the code easier to understand.

Use different words in the comment from those in the name of the entity being described.

## Lower-level comments add _precision_

Precision is most useful when commenting variable declarations, methods arguments and return values. They can fill in missing details.

When documenting a variable, think _nouns_, not _verbs_ — focus on what the variable represents, not how it is manipulated.

## Higher-level comments enhance _intuition_

Higher-level comments omit details and help the reader to understand the overall intent and structure of the code, and are commonly used for comments inside methods and for interface comments.

- What is the code trying to do?
- What is the simplest thing you can say that explains the code?
- What is the most important thing about this code?

Provide an abstract description of what the code does. Explain _why_ the code is executed. 

## Interface documentation

Define abstractions. If you want code that presents good abstractions, you must document those abstractions with comments.

The interface comment for a class provides a high-level description of the abstraction provided by the class.

- Describe the overall capabilities of the class, without any implementation details.
- Describe the limitations of the class.
