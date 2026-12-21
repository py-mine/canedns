# Setting up the project

???+ abstract

    This guide covers the basics of setting up our project for development.

    It explains how to use `uv` to install the project's dependencies, activate the virtual environment, keep
    dependencies up to date, work with dependency groups, and add or remove dependencies.

## Prerequisites

A basic knowledge of [git and GitHub][git-and-github], alongside working within the terminal and running commands is a
requirement to work on this project.

This guide assumes you have already [forked][github-forking] our repository, [cloned it][git-cloning] to your computer
and created your own [git branch][git-branches] to work on.

If you already forked our repository a while ago and wish to work on something new, make sure to [synchronize your
fork][github-synchronize-fork] with the upstream repository first. Then, switch back to your local `main` branch and run
[`git pull`][git-pull] before creating your new branch.

## UV

This project uses [`uv`][uv]. Uv is a tool for managing python dependencies in a reproducible way, ensuring that
everyone is using the same versions. It creates virtual environments for each project, which ensures that your global
dependencies won't clash with the project.

??? question "More about virtual environments"

    A python virtual environment is essentially a separate mini installation of python used purely for the project
    you're working on (as opposed to using your system-wide python installation for everything).

    The reason we do this is to avoid dependency conflicts. Consider this: Our project needs library "foo" at version
    2.5.2, however, you also have another unrelated project, that also needs the "foo" library, but this project didn't
    yet update this dependency, and requires an older version of this library: 1.2.0. This is a problem, because our
    project won't work with a version that old, we're using some of the new features of that library, yet at the same
    time, your own project won't work with a version that new, because the library has since changed some things.

    With a virtual environment, both projects will have their own isolated python installation, that only contains the
    dependencies listed for that project, avoiding any conflicts completely.

    You can create virtual environments manually, with the built-in `venv` python module, but uv makes this much
    simpler. If you want to find out more about virtual environments, check the [official python
    documentation][venv-docs].

This means you will need to have uv installed on your system to run our project. To do so, just follow their
[official documentation][uv-installation].

## Dependency installation

Once you get UV installed, you will want to create a new environment for our project, in which you will have all of the
dependencies that we're using installed. Open a terminal in the project's directory and run the following command:

```bash
uv sync
```

After running, the virtual environment will be created and populated with all of the dependencies that you will need for
both running and developing the project.

## Activating the environment

The virtual environment that you just created will contain a bunch of executable programs, such as `ruff` (our linter).
One of those executable programs is also `python`, which is the python interpreter for this environment, capable of
using all of those dependencies installed in that environment.

By default, when you run the `python` command, your machine will use the system-wide python installation though, so the
libraries present in this environment will not be usable at all. In order to make your terminal use the programs from
this environment, instead of the global ones, you will need to "activate" the environment.

Some IDEs/editors are capable of doing this automatically when you open the project, if your editor supports that, you
should configure it to do so.

If your IDE doesn't have that option, or you just wish to work from the terminal, you can instead run:

=== "Linux / MacOS"

    ```bash
    # In bash/zsh:
    source .venv/bin/activate
    # or, equivalently:
    . .venv/bin/activate
    ```

=== "Windows"

    ```powershell
    # In PowerShell:
    .venv\Scripts\Activate.ps1
    # or, in CMD:
    .venv\Scripts\activate.bat
    ```

Now you can start the IDE from your terminal, which should make it work within the uv python environment.

!!! tip "Execute a single command inside the virtual environment"

    If you just want to run a single command from the venv, without necessarily having to activate the environment in
    your terminal's shell, uv provides a quick and simple way to do so. All you need to do is prefix any such command
    with `uv run` (e.g. `uv run ruff check`).

    This also has the benefit of automatically [keeping your dependencies up to
    date](#keeping-your-dependencies-up-to-date), as it will perform a dependency sync before running the command. While
    you can explicitly use it for all commands that require tools from the virtual environment instead of fully
    activating the environemnt, it can be annoying to prefix all of your commands with `uv run`, which is why we
    recommend activation instead.

## Keeping your dependencies up to date

We often update the dependencies of CaneDNS to keep them up to date. Whenever we make such an update, you will need to
update your virtual environment to prevent it from going out of date. An out of date environment could mean that you're
using older versions of some libraries and what will run on your machine might not match what will run on other
machines with the dependencies updated.

Thankfully, uv makes updating the dependencies very easy as all you have to do is re-run the installation command:

```bash
uv sync
```

It can sometimes be hard to know when you need to run the install command, in most cases, even if we did update
something and you're still on an older version, nothing significant will actually happen if you haven't updated yet,
however, the moment you start seeing some errors when you try to run the project, or inconsistencies when running some
tools locally and in the CI workflows, it's a good indication that your dependencies are probably out of date.

Ideally, you should run this command whenever you `git pull`, if there aren't any new changes, the command should
complete very quickly. You should be especially careful when switching git branches, as dependencies might have been
changed (most likely a new dependency was introduced, or an old one got removed), so consider running this command
whenever you switch to another branch, unless you know that branch didn't make any changes to the project dependencies.

??? tip "Keeping additional packages installed"

    By default, `uv sync` will remove packages from your virtual environment that are not required by the selected
    project dependencies.

    If you have manually installed additional packages for personal use (e.g. IPython), you can preserve them by
    running:

    ```bash
    uv sync --inexact
    ```

    This will still synchronize the required project (and development) dependencies.

## Dependency groups

Uv has a very nice way of splitting up the dependencies that projects need into multiple groups. For example, you can
have a group of dependencies for linting & autoformatting, another group for documentation support, unit testing, for
releasing the project, etc.

To see which dependencies belong to which group, you can check the `pyproject.toml` file for the `[dependency-groups]`
section.

By default, we configure `uv sync` to install all of the dependency groups generally needed for development and the
project's primary dependencies.

The reason why we use groups is because in some of our automated workflows, we don't always need all of the project
dependencies and we can save time by only installing the group(s) that we need. It also provides a clean way to quickly
see which dependencies are being used for what.

The actual runtime dependencies for the project are present directly in `[project]`, under the `dependencies` key. These
are the core dependencies of the library itself, rather than development tooling around it. Without these, the project
wouldn't be runnable. These will also become the dependencies of our library when we make a release on PyPI.

!!! tip ""

    If you wish to learn more about uv's dependency groups, check out their [docs][uv-dependency-groups].

## Adding new dependencies

During development, you may sometimes want to introduce a new dependency to the project, to do this, you will first need
to decide which dependency group it should belong to. To do this, identify whether this new dependency will be required
to run the project, or if it's just some tool / utility that's necessary only during the development.

If it's a runtime dependency, all you need to do is run:

```bash
uv add [name-of-your-dependency]
```

This will add the dependency to the `dependencies` array under the `[project]` section.

However, if you're introducing a development dependency, you will want to go over the dependency groups we have (from
`pyproject.toml`) and decide where it should belong. Once you've figured that out, you can run:

```bash
uv add --group [group-name] [name-of-your-dependency]
```

!!! note

    Sometimes, it might make sense to include the same dependency in multiple groups. (Though this is usually quite
    rare.) If this is the case, you can use the command above, and just repeat it for both groups, however, after
    installation, make sure to edit the `pyproject.toml` file manually afterwards and remove the version specification
    from one of those groups. We prefer to specify the version constraint only once per package, as it avoids having to
    maintain the same constraint in multiple places.

## Uninstalling dependencies

Similarly, we sometimes stop needing a certain dependency. Uninstalling is a very similar process to installation.
First, find which group you want to remove this dependency from and then run:

```bash
uv remove --group [group-name] [name-of-your-dependency]
# or, if it's a runtime dependency, simply:
uv remove [name-of-your-dependency]
```

[git-and-github]: https://docs.github.com/en/get-started/start-your-journey/about-github-and-git
[github-forking]: https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/working-with-forks/fork-a-repo
[github-synchronize-fork]: https://docs.github.com/en/pull-requests/how-tos/work-with-forks/syncing-a-fork
[git-cloning]: https://docs.github.com/en/repositories/creating-and-managing-repositories/cloning-a-repository
[git-branches]: https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/about-branches
[git-checkout]: https://git-scm.com/docs/git-checkout
[git-pull]: https://github.com/git-guides/git-pull
[uv]: https://docs.astral.sh/uv/
[uv-installation]: https://docs.astral.sh/uv/getting-started/installation/
[uv-dependency-groups]: https://docs.astral.sh/uv/concepts/projects/dependencies/#dependency-groups
[venv-docs]: https://docs.python.org/3/library/venv.html
