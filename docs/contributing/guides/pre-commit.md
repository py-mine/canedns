# Prek and the Pre-commit Git Hook

???+ abstract

    This guide explains how we use **prek** and the pre-commit git hook to automatically run the project's
    linters, formatters, type checkers, and other validation tools before committing. It also covers running
    hooks manually, skipping individual checks, handling automatic file modifications, and locating the
    project's prek configuration.

Now that you've seen the linters, formatters, type-checkers and other tools that we use in the project, you might be
wondering whether you're really expected to run all of those commands manually, after each change. And of course, you're
not, that would be really annoying, and very easy to forget.

So instead of that, we use a tool called [`prek`][prek] to automate this process. Prek registers a [git hook][git-hooks]
called **pre-commit** in your local repository. git will then invoke this hook automatically before creating a commit.

We configure prek to run our linters, formatters, type checkers, and other validation tools. Each of these checks
is configured as an individual hook within prek. If any of these hooks fail or modify your files, the commit
will be aborted, and prek will show you which hooks failed, along with their output - telling you why.

??? question "Why prek over alternatives"

    We chose **prek** primarily because it is a modern, faster alternative to the more widely known
    [`pre-commit`][pre-commit-tool] tool. It is written in Rust and supports existing pre-commit configuration
    files and hooks, making it a practical drop-in replacement for most projects. This means that if you're already
    familiar with `pre-commit`, you should feel right at home with `prek` too.

    There are also other alternatives (such as [`husky-rs`][husky-rs-tool]), though most of those focus on languages
    other than Python and you would often need to install those yourself, as opposed to it being a simple declared
    Python development dependency of our project.

## Installing prek

Prek (as in the CLI tool) is installed alongside our project's development dependencies when you run `uv sync`. However,
installing the tool itself does not automatically register it as a git hook.

To make git run prek every time before making a commit, you will need to tell git to do so in your local repository.
Thankfully, prek has a really convenient command to do that:

```bash
prek install
```

!!! note ""

    You will need to run this from an [activated][activate-venv] virtual environment while in the project's root
    directory.

This only needs to be done once per clone of the repository.

## Running manually

Even though in most cases, it will be more than enough to have prek run automatically as a git hook, sometimes,
you may want to run it manually without making a commit. Normally, prek will also only run select hooks based on the
staged files that were modified (e.g. `pyrefly` will only run when a commit modifies a python file, as there's no point
in running that hook otherwise, assuming the earlier commit could only have been made with it passing). Running manually
lets you run all of the hooks on the whole of the project.

!!! tip

    You can run this command without having prek installed as a git hook. This does technically also makes it possible
    to avoid installing prek at all and instead running all checks manually each time. But that said, we heavily
    recommend that you instead install pre-commit properly, as it's very easy to forget to run these checks - it's the
    whole reason why we use prek.

To run pre-commit manually you can use the following command:

```bash
prek run --all-files
```

## Skipping prek

!!! info "Automatic skipping"

    By default, prek determines which hooks to run based on the staged files and the file filters specified in its
    configuration. For example, a hook that only applies to Python files may be skipped if none of the staged files
    were Python files. This is useful as it can save us some time from running irrelevant checks (or at least irrelevant
    when assuming that in the commit before, these checks passed.)

    When running prek manually, you can instead tell it to consider all tracked files in the repository, regardless
    of which files have been staged.

Even though in most cases enforcing linting before each commit is what we want, there are some situations where we need
to commit some code which doesn't pass these checks. This can happen for example after a merge, or as a result of
making a single-purpose commit with the intention to handle the linters in a later commit. In these cases, you can use
the `--no-verify` flag when making a commit, telling git to skip the pre-commit hooks and commit directly. This then
looks something like:

```bash
git commit -m "My unchecked commit" --no-verify
```

You can also only skip a specific hook, by setting the `PREK_SKIP` environment variable (e.g. `PREK_SKIP=ruff-linter`)
or even multiple hooks (`PREK_SKIP=ruff-linter,ruff-formatter`). When making a commit, this would look like:

=== "POSIX (Bash / Zsh)"

    ```bash
    PREK_SKIP="check-toml,pyrefly,ruff-linter" git commit -m "My partially checked commit"
    ```

=== "Windows (PowerShell)"

    ```powershell
    $env:PREK_SKIP = "check-toml,pyrefly,ruff-linter"
    git commit -m "My partially checked commit"
    Remove-Item Env:PREK_SKIP
    ```

=== "Windows (CMD)"

    ```cmd
    set "PREK_SKIP=check-toml,pyrefly,ruff-linter"
    git commit -m "My partially checked commit"
    set "PREK_SKIP="
    ```

!!! note ""

    The names of the individual hooks are their IDs, you can find those in the [configuration file](#configuration) for
    pre-commit.

Whenever possible, prefer skipping only the specific hooks that prevent you from making a commit rather than
bypassing all checks using `--no-verify`.

!!! warning

    This kind of verification skipping should be used sparingly. We value a clean history which consistently follows
    our linting guidelines, and making commits with linting issues only leads to more commits, fixing those issues
    later. In general, that is an anti-pattern and should be avoided. But as with everything, exceptions happen, and in
    some cases skipping the checks may simply be the best option. We just ask you to make sure this is really the case
    before you choose to do so.

    It is also worth noting that even if you do decide to skip running these checks, our CI workflow will run these
    pre-commit checks anyway after you push, and it will end up failing if you've pushed code that doesn't meet our
    linter configuration. A PR with failing CI checks cannot be merged.

## Hooks that modify files

Some hooks can automatically modify your files. For example, the Ruff formatter may reformat your Python files
if they do not already conform to our formatting rules.

By default, when a hook modifies your files, prek will report the hook as failed, causing git to abort the
commit. The automatic modifications will be left unstaged in your working tree, allowing you to review them
before including them in your commit.

After reviewing the changes, you should stage the appropriate modifications using `git add` and attempt to
make the commit again.

When committing a [partial change][partial-git-add], prek temporarily sets aside your unstaged changes so that
the hooks can operate on the contents that would actually be committed. Once the hooks have finished running,
prek restores your unstaged changes.

If the automatic file modifications conflict with your unstaged changes, prek may revert those automatic modifications
in order to safely restore your original changes. In this case, you will need to resolve the reported issues manually
and update your staged changes accordingly.

## Configuration

You can find prek's configuration in the `.pre-commit-config.yaml` file, where we define which tools should be run and
how. Currently, prek runs ruff linter, ruff formatter, the type checker, but also a checker for some issues in TOML/YAML
files, trailing whitespace, and similar minor issues.

[prek]: https://prek.j178.dev/
[pre-commit-tool]: https://pre-commit.com
[husky-rs-tool]: https://github.com/pplmx/husky-rs
[git-hooks]: https://git-scm.com/book/en/v2/Customizing-Git-Git-Hooks
[activate-venv]: ./setup.md#activating-the-environment
[partial-git-add]: ./great-commits.md#partial-adds
