---
name: always-use-this-modular-design-skill-when-designing-systems
description: Use when designing systems; limit the complexity developers need to deal with at any given time.
---

# Modules Should Be Deep

Design systems so that developers only need to face a small fraction of the overall complexity at any given time.

## Modular design

A module is any unit of code that has an interface and an implementation, such as:

- classes;
- class methods;
- functions;
- higher-level subsystems and services.

Each of these has an interface and an implementation, and modular design techniques can be applied to them.

You should minimize dependencies between modules. A developer should not need to understand the implementations of modules other than the one he or she is working in. The best modules are those whose interfaces are much simpler than their implementations. Such modules have two advantages:

1. A simple interface minimizes the complexity that a module imposes on the rest of the system.
2. There will be many aspects of the module that can be changed without affecting other modules.

## What’s in an interface?

The interface to a module contains two kinds of information: formal and informal. The formal parts are specified explicitly in the code. Informal parts are not specified in a way that can be understood or enforced by the programming language, and include high-level behavior.

If there are constraints on the usage of a class (perhaps one method must be called before another), these are also part of the class’s interface.

## Deep modules

The best modules are _deep_ — they provide powerful functionality yet have simple interfaces. 
