# Type Hints

???+ abstract

    This article explains what type-hints are in Python, how they can be enforced with the use of type checkers and the
    type checker of our choice: **pyrefly** and its editor integration.

Most people only know Python as a dynamically typed language, that doesn't offer any kind of type safety. In the very
early days of Python, this was true, however today, things are a bit different. Even though Python on it's own is still
a dynamically typed language, it does actually support specifying "type hints" which can then be checked for correctness
by external tools called "type checkers". With those, we can achieve a (mostly) type safe experience while
using Python.

## Regular Python

In regular Python, as most people know it, you might end up writing a function like this:

```python
def add(x, y):
    return x + y
```

In this code, you have no idea what the type of `x` and `y` arguments should be. So, even though you may have intended
for this function to only work with numbers (`int` type), it's actually entirely possible to use it with something else.
For example, running `add("hello", "world")` will return `"helloworld"` because the `+` operator works on strings too.

The point is, there's nothing telling you what the type of these parameters should be, and that could lead to
misunderstandings. Even though in many cases, you can figure out what the type should these variables have purely based
on their name alongside the name of the function, in most cases, it's not that easy. It often requires looking through
the docs, or going over the actual source code of such function, and that takes extra time.

Annoyingly, Python won't even prevent you from passing in types that are definitely incorrect, like: `add(1, "hi")`.
Running this would cause a `TypeError`, but unless you actually run that part of code (ideally by having unit-tests that
that do so, less ideally, when a user of our library encounters that code path), you won't find out about this bug until
it actually causes an issue, and at that point, it might already be too late, since your code has crashed a production
app.

Clearly then, this isn't ideal.

## Type-Hints

While Python doesn't require it, there is in fact a way to add a "**hint**" that indicates what **type** should a given
variable have. So, when we take the function from above, adding type-hints to it would result in something like this:

```python
def add(x: int, y: int) -> int:
    return x + y
```

We've now made the types very explicit to the programmer, which means they'll no longer need to spend a bunch of time
looking through the implementation of that function, or going through the documentation just to know how to use it.
Instead, the type hints will tell just you.

Specifying a type-hint can greatly improve the development experience in your editor / IDE, because it can immediately
show you what type to pass while you're writing the function call, so you often won't even need to peek at the
definition at all. Additionally, you will also get much better auto-completion behavior, The thing is, if you have a
parameter like `x`, but your editor doesn't know what type it should have, it can't really help you if you start typing
`x.remove`, looking for the `removeprefix` function. However, if you tell your editor that `x` is a string (`x: str`),
it will now be able to go through all of the methods that strings have, and show you those that start with `remove`
(being `removeprefix` and `removesuffix`).

This makes type-hints great at saving you time while developing, even though you have to do some additional work when
specifying them.

## Runtime behavior

Even though type-hints are a part of the Python language, the interpreter doesn't actually care about them. That means
that the interpreter doesn't do any optimizations or checking when you're running your code, even if you have a
function like `add` that we have added type-hints to, code like `add(1, "hi")` will not cause any immediate errors, and
Python will let you run the program and make this function call.

Most editors are configured very loosely when it comes to type-hints by default. That means they will show you these
hints when you're working with the function, but they won't produce warnings when you pass in the wrong thing. That's
why they're called "type hints", they're only hints that can help you out, but they aren't actually enforced.

## Enforcing type hints - Type Checkers

Even though Python itself does not enforce the type hints you specify, there are tools that can perform static analysis
of your code. Static analysis means analyzing a program without actually executing it.

Type checkers read the source code file(s) in your project and use type hints, type inference, and various other forms
of analysis to validate that the operations in your code are consistent with the expected types.

Using these tools will allow you to analyze your code for typing mistakes before you ever even run your program. That
means having a function call like `add(1, "hi")` anywhere in your code would be detected and reported as an issue.

There is a bunch of these tools available for python, the most common ones being [`pyright`][pyright], [`mypy`][mypy],
[`basedpyright`][basedpyright], [`ty`][ty], [`zuban`][zuban] and [`pyrefly`][pyrefly].

!!! note "Type checking is not a replacement for testing"

    While type checkers can detect many potential bugs before our code is executed, they cannot guarantee that our
    code behaves correctly.

    Dynamic behavior, incorrectly specified type hints, and the use of types such as `Any` can all limit the
    effectiveness of static type checking. Additionally, type checkers generally cannot detect logical errors
    in otherwise correctly typed code.

    Static type checking should therefore be used alongside unit tests, code reviews, and other quality assurance
    practices, rather than as a replacement for them.

## Pyrefly

The type checker that we use in our code-base is **pyrefly**. It's a type checker written in Rust, making it much faster
than many of the alternatives and it provides many powerful checking features and settings. It is open-source, and
maintained by Meta.

??? question "Why pyrefly over other choices"

    The choice behind the pyrefly type-checker in our codebase was made carefully, after reviewing the available feature
    sets of the other options.

    After looking at what we features we wanted from a type-checker compared to what was available, we narrowed our
    options to `basedpyright` and `pyrefly`. We also heavily considered using `ty`, however, it is still fairly young
    and lacks some checking behavior that we would otherwise miss.

    Between `basedpyright` and `pyrefly`, the speed was the biggest factor behind our choice. Basedpyright is based on
    `pyright` and is written using TypeScript, utilizing NodeJS as its runtime, whereas `pyrefly` is written in Rust,
    and in practice it can do pretty much the same job mulitple times faster than `basedpyright` could.

    As further motivation behind this choice, the author of `basedpyright` (DetachHead) is has decided to start slowly
    retiring basedpyright, as explained in his [blog post][state-of-python-type-checking]. The post also compares `ty`
    and `pyrefly` as replacement options, recommending `pyrefly` as the better option.

    Note that this does not mean our choice will never change, especially as `ty` becomes more mature, it could end up
    being a more attractive option for our purposes, especially because it is made by the same organization that
    maintains `ruff` (our linter and formatter), but at least for now, we're sticking with `pyrefly`.

### Running Pyrefly

To run Pyrefly on the code-base, you can use the following command:

```bash
pyrefly check
```

!!! note ""

    You will need to run this from an [activated][activate-venv] virtual environment while in the project's root
    directory.

### Editor Integration

=== "VS Code"

    On VS Code, you can simply install the [Pyrefly extension][pyrefly-vscode-ext] from the marketplace.

    For more info, see the [Pyrefly docs on IDE integration][pyrefly-ide-integration].

=== "Neovim"

    If you're using Neovim, I would recommend setting up LSP (Language Server Protocol) and installing pyrefly, as it
    has language server support built into it. You can achieve this with the [`lspconfig`][neovim-lspconfig] plugin.
    For simplicity, you can use [`mason-lspconfig`][neovim-mason-lspconfig-plugin] to install and set up `pyrefly`
    automatically, or manually configure `lspconfig` and use your system-wide/venv-activated `pyrefly` executable.

    Do note that a Mason installation will take precedence over other system installations, including the installation
    of Pyrefly in the virtual environment of this project. In some cases, this can result in your editor reporting some
    errors differently because of differences between these versions. This is usually not a problem, and we try to keep
    our Pyrefly dependency up-to-date with the latest version, so if you're doing the same, in most cases, you will not
    see any issues. If you do, try updating your Mason managed Pyrefly version. If that doesn't help though, you will
    just have to accept the inconsistency and follow the project's Pyrefly version's diagnostics, as those are what will
    be checked in our CI workflows as well.

    For more info, see the [Pyrefly docs on IDE integration][pyrefly-ide-integration].

=== "Other Editors"

    Pyrefly supports integration with various code editors, check their [docs on IDE
    integration][pyrefly-ide-integration] for your specific editor.

## CaneDNS and type safety

The CaneDNS project uses both `ruff` and `pyrefly` to enforce the presence of type hints in various places across the
codebase, such as in any public function parameters and return types. You will generally see warnings or errors from
either Pyrefly or ruff if you don't specify a type hint, so for the most part, the tooling we're using will help you
know when to use them.

In general though, below are a few best practices that we would like you to follow in our code-base when it comes to
type hints:

- Always try to annotate the function parameters and return types
- Try to avoid using the `Any` type unnecessarily (prefer `object` instead)
- Don't over-use type hints where the type checker can already infer the type without them
- Always try to fix a reported type checker warning instead of using a type-ignore
- Prefer proper type narrowing over unnecessary casts

## Great resources

While type hinting might seem very simple from the examples shown above, there is actually a fair bit to it, and if you
never worked within a type checked code-base, you should definitely check out some of these resources, which go over
the basics.

- [Getting started with type hints in Python](https://dev.to/decorator_factory/type-hints-in-python-tutorial-3pel) - a
  blog post / tutorial by decorator-factory.
- [Typing for Python Developers](https://pyrefly.org/en/docs/typing-for-python-developers) - part of the Pyrefly
  documentation
- [Mypy documentation](https://mypy.readthedocs.io/en/stable/) - very extensive documentation on various typing
  concepts. (Some things are mypy focused, but most things will cary over to pyrefly too)
- [Python's typing documentation](https://typing.python.org/en/latest) - Python's official documentation when it comes
  to typing.
- [Python documentation for the `typing` module](https://docs.python.org/3/library/typing.html) - Python's standard
  library contains a `typing` module, which holds a bunch of useful structures that we often use while working with
  type-hints.
- [PEP 484](https://www.python.org/dev/peps/pep-0484/) - formal specification of type hints for the Python langauge

[pyright]: https://github.com/microsoft/pyright
[mypy]: https://mypy.readthedocs.io/en/stable
[basedpyright]: https://docs.basedpyright.com
[ty]: https://docs.astral.sh/ty
[zuban]: https://zubanls.com
[pyrefly]: https://pyrefly.org
[activate-venv]: ./setup.md#activating-the-environment
[pyrefly-vscode-ext]: https://marketplace.visualstudio.com/items?itemName=meta.pyrefly
[pyrefly-ide-integration]: https://pyrefly.org/en/docs/IDE
[neovim-lspconfig]: https://github.com/neovim/nvim-lspconfig
[neovim-mason-lspconfig-plugin]: https://github.com/mason-org/mason-lspconfig.nvim
[state-of-python-type-checking]: https://detachhead.codeberg.page/workproperly/blog/2026/11/24/the-state-of-python-type-checking-and-the-future-of-basedpyright
