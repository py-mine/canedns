---
hide:
    - navigation
---

# Installation

## PyPI (stable) version

CaneDNS is available on [PyPI][canedns-pypi] and can be installed like any other Python library with:

=== ":simple-python: pip"

    ```bash
    pip install canedns
    ```

    <div class="result" markdown>

    [pip] is the main package installer for Python.

    </div>

=== ":simple-uv: uv"

    ```bash
    uv add canedns
    ```

    <div class="result" markdown>

    [uv] is an ultra fast dependency resolver and package installer, written in Rust.

    </div>

=== ":simple-poetry: Poetry"

    ```bash
    poetry add canedns
    ```

    <div class="result" markdown>

    [Poetry] is an all-in-one solution for Python project management.

    </div>

=== ":simple-pdm: PDM"

    ```bash
    pdm add canedns
    ```

    <div class="result" markdown>

    [PDM] is an all-in-one solution for Python project management.

    </div>

## Latest (git) version

Installing directly from Git allows you to get CaneDNS from the latest commit to `main` or from **any branch or
commit**. This is useful if you're testing experimental branches, need a very specific commit not yet published to Test
PyPI, or you just want to follow the latest CaneDNS version available.

!!! warning

    Even though we consistently try to keep the `main` branch in a working state, this type of instalation is
    always going to be experimental by nature, and and you can easily encounter bugs or breaking behavior.

To install the latest CaneDNS version directly from the `main` git branch, use:

=== ":simple-python: pip"

    ```bash
    pip install 'canedns@git+https://github.com/py-mine/canedns@main'
    ```

    <div class="result" markdown>

    [pip] is the main package installer for Python.

    </div>

=== ":simple-ruff: uv"

    ```bash
    uv add git+https://github.com/py-mine/canedns --branch main
    ```

    <div class="result" markdown>

    [uv] is an ultra fast dependency resolver and package installer, written in Rust.

    </div>

=== ":simple-poetry: Poetry"

    ```bash
    poetry add 'git+https://github.com/py-mine/canedns#main'
    ```

    <div class="result" markdown>

    [Poetry] is an all-in-one solution for Python project management.

    </div>

=== ":simple-pdm: PDM"

    ```bash
    pdm add "git+https://github.com/py-mine/canedns@main"
    ```

    <div class="result" markdown>

    [PDM] is an all-in-one solution for Python project management.

    </div>

## Test PyPI (development builds)

A new version of CaneDNS is published to [Test PyPI][canedns-testpypi] on **every commit to the `main` branch**, using a
version format like `0.6.0.postN.devX`. This is useful if you want the latest development changes, but still prefer
installing from a package index, instead of relying on VCS (git repo) links.

Although these builds are technically considered "pre-releases", they are _not_ alpha or beta versions like `0.5.0a1`
(which would appear on the main PyPI instance too). They're regular post-development builds that we made continuously
for easier testing and access.

!!! warning

    Development builds may contain bugs, unfinished features, or breaking changes.

    TestPyPI is a testing service, and published packages may be removed at any time. We do not recommend relying on it
    for production deployments.

To install the latest version from Test PyPI:

=== ":simple-python: pip"

    ```bash
    pip install --index-url https://test.pypi.org/simple/ --extra-index-url https://pypi.org/simple --pre canedns
    ```

    <div class="result" markdown>

    [pip] is the main package installer for Python.

    ---

    Tell pip to prefer Test PyPI for new versions while falling back to PyPI for dependencies.

    </div>

=== ":simple-uv: uv"

    ```bash
    uv add --index-url https://test.pypi.org/simple/ --extra-index-url https://pypi.org/simple canedns
    ```

    <div class="result" markdown>

    [uv] is an ultra fast dependency resolver and package installer, written in Rust.

    ---

    Uv supports custom indexes via matching pip flags.

    </div>

=== ":simple-poetry: Poetry"

    ```bash
    poetry source add --priority=supplemental testpypi https://test.pypi.org/simple
    poetry add --source testpypi canedns
    ```

    <div class="result" markdown>

    [Poetry] is an all-in-one solution for Python project management.

    ---

    Add the testpypi index as an additional source and install canedns using that source.

    </div>

=== ":simple-pdm: PDM"

    ```bash
    # N/A
    ```

    <div class="result" markdown>

    [PDM] is an all-in-one solution for Python project management.

    ---

    With PDM, you will want to follow their [documentation][pdm-index-docs] for this type of installation, as it
    involves editing `pyproject.toml` manually and a deeper understanding of what you're doing is beneficial.

    Alternatively, you can just use the git installation instead.

    </div>

[canedns-pypi]: https://pypi.org/project/canedns
[canedns-testpypi]: https://test.pypi.org/project/canedns/
[pip]: https://pip.pypa.io/en/stable/
[Poetry]: https://python-poetry.org/
[uv]: https://github.com/astral-sh/uv
[PDM]: https://pdm-project.org/en/latest/
[pdm-index-docs]: https://pdm-project.org/latest/usage/config/#specify-index-for-individual-packages
[attestations]: https://docs.pypi.org/attestations/
