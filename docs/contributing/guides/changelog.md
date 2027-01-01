# Changelog fragments

???+ abstract

    This page describes our use of `towncrier` for the project's changelog. It explains the different changelog
    categories, the process of creating changelog fragment files and generating a changelog preview. Additionally, the
    page contains a guide on writing good changelog fragments.

Our project contains a [changelog] tracking notable changes between releases, primarily as a reference for users of the
library, but also for contributors and maintainers.

To maintain this changelog, we're using [`towncrier`][towncrier], which allows us to create **fragment files**. Each of
these files contains a single changelog entry. Once a new release is created, all of these fragments will be used to
create a changelog for that new release.

We generally require every pull request to include a new changelog fragment.

??? question "Why Towncrier?"

    Keeping a changelog is one of the easiest ways to communicate changes between releases to our users, providing a
    single place to announce breaking changes, deprecations, new features, and bug fixes.

    There are several ways to maintain a changelog, but each of the common alternatives has its drawbacks:

    - **Auto-generated changelog using PR titles:** GitHub makes generating release notes from PR titles very easy, and
      even supports categorizing them using labels. However, contributors don't usually write PR titles with end users
      in mind, and their limited length makes them unsuitable for changes that require additional explanation, such as
      breaking changes and migration instructions.
    - **Auto-generated changelog using Git commits:** This approach has many of the same issues. Specifications such as
      semantic or [Conventional Commits][conventional-commits] help categorize changes, but individual commits are often
      too granular for a useful changelog. Dozens of well-structured commits might often be much better summarized into
      one or two meaningful changelog entries. Users who want more detailed information can always look at the git
      history directly.
    - **A single shared `CHANGELOG.md`:** Writing changelog entries manually solves most of the problems with automated
      changelogs. However, having multiple contributors modify the same part of a shared changelog frequently leads to
      unnecessary merge conflicts that occur with pretty much every change.

    Towncrier combines the benefits of a manually written changelog with automated generation. Contributors can write
    meaningful, categorized changelog entries independently with end-user perspective in mind, without having to modify
    a shared file and constantly resolve unnecessary merge conflicts.

!!! note "Changes that don't require a changelog entry"

    Not every change is significant enough to warrant a changelog entry. For example, minor typo fixes
    or insignificant internal adjustments should generally be omitted.

    If you believe your PR doesn't require a changelog fragment, let us know so that a maintainer can
    add the `ci: skip-fragment-check` label, which disables the corresponding CI check.

    Don't create a changelog just because the CI checks tell you to. If you believe your change would end up cluttering
    the changelog more than it would benefit it, just say so.


## Structure of a fragment file

The fragment files are stored in the `changes/` directory in our project. These files follow the following naming
format: `{pull_request_number}.{type}.md`.

Possible fragment types are:

- **`feature`**: New functionality or improvements to existing functionality that are relevant to users.
- **`bugfix`**: Fixes a bug affecting the library's behavior.
- **`docs`**: Changes to user-facing documentation or public docstrings.
- **`breaking`**: Changes that break public API compatibility with existing user code, including the removal of
  deprecated functionality.
- **`deprecation`**: Introduction of a deprecation for some existing functionality, scheduled for eventual removal.
- **`internal`**: Significant changes that primarily concern contributors and maintainers rather than users, such as
  development tooling, CI workflows, or internal refactoring.

## Create fragments with commands

While you can absolutely create these files manually, it's often more convenient to use the `towncrier` CLI, which can
create the file for you in the proper place automatically:

```bash
towncrier create {pull_request_number}.{type}.md
```

!!! note ""

    You will need to run this from an [activated][activate-venv] virtual environment.

After running the command, a new file will appear in the `changes/` directory. You can now open it and describe your
change inside of it.

If the change is simple enough, you can even use the `-c` / `--content` flag to specify the contents directly, like:

```bash
towncrier create 12.feature.md -c "Add dinosaurs!"
```

!!! tip "Automatically open the editor"

    Use the `--edit` flag to write your changelog fragment directly in your preferred text editor:

    ```bash
    towncrier create 12.feature.md --edit
    ```

    Towncrier respects the `$VISUAL` and `$EDITOR` environment variables, so you can use a terminal editor such as
    Neovim (the best editor) or Nano, or a graphical editor such as Visual Studio Code.

    If you're using VS Code, make sure to configure the editor command as `code --wait`, so that Towncrier waits for you
    to finish editing before continuing.

### Knowing the PR number

Since we associate changelog entries with their corresponding pull requests, you'll normally need to open your PR before
creating a changelog fragment. GitHub only assigns a PR number once the PR has been created.

While you could try guessing the next PR number, another pull request or issue might be created in the meantime and take
that number.

If you're concerned about commit history, good news, we allow force pushing (especially soon after creation, but in
feature branches, even generally). This means you can simply open the PR, take note of the PR number, add your changelog
fragment and then amend your original commit and force-push. E.g.:

```bash
git checkout -b my-feature-branch
git add src/file_i_changed.py
git commit -m "My cool change"
git push -u origin my-feature-branch
gh pr create --title "My cool change" --body "This change will blow your mind"
gh pr view --json number -q .number  # get the PR number
towncrier create [number].feature.md -c "Add an incredible change"
git add changes/[number].feature.md
git commit --amend --no-edit
git push --force-with-lease
```

That said, it's also perfectly fine to just include it in a separate new commit:

```bash
git checkout -b my-feature-branch
git add src/file_i_changed.py
git commit -m "My cool change"
git push -u origin my-feature-branch
gh pr create --title "My cool change" --body "This change will blow your mind"
gh pr view --json number -q .number  # get the PR number
towncrier create [number].feature.md -c "Add an incredible change"
git add changes/[number].feature.md
git commit -m "Add changelog fragment for #[number]"
git push
```

!!! note ""

    The following examples use the [GitHub CLI][github-cli]. You'll need to have it installed and authenticated
    with your GitHub account. Alternatively, you can create the PR and obtain its number through GitHub's web interface.

!!! tip "Automate getting the PR number with poe task"

    In the example above, we obtained the PR number with an additional command. You could also have just looked at the
    GitHub interface and searched for your new PR, or extracted it from the link that `gh pr create` shows you. That
    said, all of these can be a bit too annoying, and for that reason, we actually have a `poe` task for convenience
    here, with which, you can simply do:

    ```bash
    poe changelog-this feature -- -c "My incredible change"
    ```

    This will automatically pick up the PR number (with the same GitHub CLI command used in the example) and run the
    `towncrier` command with it.

??? note "Free-standing (orphan) fragments"

    Towncrier also supports fragments that aren't associated with a pull request. These are primarily intended for
    maintainers documenting overarching changes or changes introduced without a PR (through a direct push to `main`).

    To create an orphan fragment, prefix its name with a `+` followed by a unique identifier, for example
    `changes/+anything.feature.md`.

    Towncrier can also generate the fragment for you:

    ```bash
    towncrier create +.feature.md -c "My orphaned change"
    ```

    This will produce a change fragment with a random identifier after the `+`, that will be added to the changelog
    without any issue number reference. You can also specify the identifier yourself if you wish, perhaps to provide
    something more descriptive so that it's easier to identify:

    ```bash
    towncrier create +contributing.docs.md -c "Add contributing guides"
    ```

## Multiple fragments in a single PR

If necessary, multiple fragment files can be created per pull request. This is mainly useful if a PR covers multiple
areas and to do so, you will simply need to add multiple fragment files with different change types. For example for
PR&nbsp;\#13 that both introduces a feature and a deprecation, you can add 2 fragment files: `13.feature.md` and
`13.deprecation.md`.

Additionally, if a single PR is addressing multiple unrelated topics in the same category, and needs to make multiple
distinct changelog entries, an optional counter value can be added at the end of the file name (needs to be an integer).
So for example PR&nbsp;\#25 which makes 3 distinct internal changes can add these fragment files: `25.internal.md`,
`25.internal.1.md` and `25.internal.2.md`. The numbers in this counter position will not be shown in the final changelog
and are merely here for separation of the individual fragments.

Running:

```bash
towncrier create 25.internal.md --edit
towncrier create 25.internal.md --edit
towncrier create 25.internal.md --edit
```

Will automatically produce:

```text
changes/
├── 25.internal.md
├── 25.internal.1.md
└── 25.internal.2.md
```

However if the changes are related to some bigger overarching goal, you can also just use a single fragment file with
the following format:

```markdown title="changes/25.internal.md"
Update towncrier categories

  - Rename `documentation` category to shorter: `docs`
  - Add `internal` category for changes unrelated to public API, but potentially relevant to contributors
  - Add GitHub workflow enforcing presence of a new changelog fragment file for each PR
      - For insignificant PRs which don't require any changelog entry, a maintainer can add `ci: skip-fragment-check` label.
```

!!! warning

    If you find yourself creating multiple changelog fragments describing unrelated changes, consider whether your PR
    should instead be split into several smaller ones.

    While multiple fragments are sometimes appropriate, a single PR should generally have one overarching purpose. PRs
    addressing too many unrelated topics may need to be split before the changes can be reviewed and merged.

??? note "Linking a single changelog entry to multiple PRs"

    Sometimes, several related PRs can be described by a single changelog entry. For example, a PR might introduce a new
    feature, followed shortly afterwards by another PR extending it slightly.

    If both changes can be described by the same changelog entry, there's no need to have two separate entries for each.
    Instead, create a fragment for the new PR using the same category and exactly the same content as the existing
    fragment. Towncrier will automatically combine them into a single changelog entry and reference both pull requests
    in the change log.

## Preview changelog

To preview / build the pending changelog from all existing fragments since the last release, run:

```bash
towncrier build --draft --version next
```

??? note "Meaning of the version value"

    The `--version` attribute usually takes the release version, for which these changes apply (e.g. `1.0.2`). However,
    since we just want to preview the changes, it doesn't really matter for us, so we can just pass `next` or whatever
    else you wish.

    This version will be used in the first line of the changelog (the header).

??? note "Meaning of `--draft` flag"

    The `--draft` flag will make sure that towncrier will only **show** you the built contents of the next changelog
    entry, but won't actually add that generated content to our `CHANGELOG.md` file, nor consume (remove) the pending
    changelog fragments that make it up.

    As a contributor, you shouldn't ever need to run `towncrier build` without the `--draft` flag. Building the actual
    changelog and consuming the pending fragments is part of the project's release process and is handled by the
    maintainers or the CI.

To make this a bit easier, there is a poe command running the command above, so you can just use `poe changelog-preview`
to see the changelog, if you don't like remembering new commands.

## Writing good changelog fragments

Fragment files follow [Markdown] syntax. These entries should end up being readable both in the standalone
`CHANGELOG.md` file in our project, and when included in the [documentation][changelog].

The contents of a fragment file should describe the change that you've made in a quick and general way. Unlike commit
messages and PR descriptions, changelog entries are primarily written for the end users of our library, not for
contributors or maintainers. Focus on the externally observable effects of your change, rather than the implementation
itself.

A user reading the changelog should be able to understand whether a change is relevant to them: there is a new feature
that they might want to use, a new piece of documentation that helps them better understand how something works, a
breaking change that requires users to adjust their code when upgrading, etc.

!!! tip

    If your change needs some more in-depth explanations, perhaps with code examples and reasoning for why such a
    change was made, use the PR description for this purpose. Each changelog entry will contain a link to the
    corresponding pull request, so if someone is interested in any additional details about a change, they can always
    look there. Try to keep the changelog entries themselves minimal and straightforward.

### Examples of good changelog fragment files

:material-check:{ style="color: #4DB6AC" } **Clear and descriptive**

```markdown title="changes/171.feature.md"
Add a `Resolver.query_many` method for resolving multiple DNS queries concurrently.
```

```markdown title="changes/179.docs.md"
Add docstrings to all public functions and classes that didn't already have one.

  Minor improvements for consistency were also made to some existing docstrings.
```

```markdown title="changes/179.internal.md"
Enable Ruff's pydocstyle rules to require docstrings on all public functions.
```

:material-check:{ style="color: #4DB6AC" } **Slightly on the longer side, but it's justified** (Sometimes, it's
important to explain the issue that this fixes, so that users know that it was there)

```markdown title="changes/330.bugfix.md"
Fix an issue in `canedns._utils.deprecation` where the fallback version was always used, incorrectly treating CaneDNS as
always at version 0.0.0. As a result, using deprecated functionality past its scheduled removal version still only
produced a deprecation warning instead of raising a runtime error.
```

:material-check:{ style="color: #4DB6AC" } **With an extra note about the breaking change** (Adding some extra
description isn't always bad, especially for explaining how a breaking change affects existing code, and how to migrate)

```markdown title="changes/130.breaking.md"
Rename the `id` field of `DNSHeader` to `transaction_id` to make its purpose more explicit.

  Code constructing a `DNSHeader` using the `id` keyword argument must now use `transaction_id`
  instead. Existing accesses to the `id` attribute must also be updated.
```

:material-check:{ style="color: #4DB6AC" } **Provides deprecation and migration information** (When deprecating
functionality, explain what users should use instead and when the functionality will be removed.)

```markdown title="changes/94.deprecation.md"
Deprecate `Resolver.resolve` in favor of `Resolver.query`.

  The deprecated method will be removed in version 1.0.0.
```

:material-check:{ style="color: #4DB6AC" } **With a list of subchanges that were made** (Be careful with this one
though, make sure you don't overdo it, only list what you think users will actually want to know about the change)

```markdown title="changes/129.feature.md"
Introduce support for Extension Mechanisms for DNS (EDNS(0)).

  - Support specifying the maximum accepted UDP payload size.
  - Allow setting the DNSSEC OK (DO) flag.
  - Support encoding and decoding EDNS options.
  - Preserve unrecognized EDNS options when parsing DNS messages.
```

### Examples of bad changelog fragment files

:material-close:{ style="color: #EF5350" } **Unclear** (But what does this update do?)

```markdown title="changes/123.feature.md"
Update `Resolver.query`.
```

:material-close:{ style="color: #EF5350" } **Bad category** (This is a feature, not a bugfix)

```markdown title="changes/161.bugfix.md"
Add support for DNS over TLS, allowing DNS queries to be sent over encrypted connections.
```

:material-close:{ style="color: #EF5350" } **Starts with a dash** (Sometimes, it can feel natural to start your changelog
entry with a `-`, as it is a list item in the final changelog, however, this dash will already be added automatically,
so this would just cause formatting problems)

```markdown title="changes/171.feature.md"
- Add a `Resolver.query_many` method for resolving multiple DNS queries concurrently.
```

:material-close:{ style="color: #EF5350" } **Avoid obscure references** (Don't force the user to click on an issue/PR or
source code/docs link just to be able to figure out what the change is about. Say what was changed instead.)

```markdown title="changes/211.bugfix.md"
Fix issue #208
```

:material-close:{ style="color: #EF5350" } **Unindented additional paragraphs** (When adding further paragraphs
or nested lists to a changelog entry, indent them with 2 spaces and separate them from the introductory
paragraph with a blank line. Otherwise, they may be rendered outside of the corresponding list item in
our documentation.)

```markdown title="changes/330.breaking.md"
Rename the `id` field of `DNSHeader` to `transaction_id` to make its purpose more explicit.

Code constructing a `DNSHeader` using the `id` keyword argument must now use `transaction_id`
instead. Existing accesses to the `id` attribute must also be updated.
```

??? question "Why is this necessary?"

    Towncrier automatically adds 2 spaces of indentation to subsequent lines when generating each changelog entry. This
    is sufficient for line-wrapped text within the same paragraph.

    However, for any additional paragraphs, this doesn't quite work. This is because Zensical (our documentation engine)
    is using Python-Markdown configured to use an indent size of 4 for additional paragraphs and nested lists.

    That then leads to these additional paragraphs rendering as standalone paragraphs that don't belong to the bullet
    point. For this reason, you should indent any additional paragraphs with 2 additional spaces before the text.

    This might be slightly surprising, especially if you're more used to the more intuitive CommonMark syntax for
    Markdown, which GitHub is using.

    See the example below that demonstrates this:

    === "Markdown"

        ```markdown title="docs/docs_page.md"
        - Some random text
          that is line wrapped

          Followed by another paragraph
          that's simply aligned on the
          same level as the earlier text.

        **VS**

        - Some random text
          that is line wrapped

            Followed by another paragraph
            that's simply aligned on the
            same level as the earlier text.
        ```

    === "Rendered"

        - Some random text
          that is line wrapped

          Followed by another paragraph
          that's simply aligned on the
          same level as the earlier text.

        **VS**

        - Some random text
          that is line wrapped

            Followed by another paragraph
            that's simply aligned on the
            same level as the earlier text.

    Note that further multi-level nested items should still use 4 space indentations, e.g.:

    === "Markdown"

        ```markdown title="changes/123.internal.md"
        My first paragraph in a changelog,
        that's line-wrapped and contains a
        list of entries in the next paragraph

          - list item 1, indented by 2 spaces
          - list item 2, indented by 2 spaces
              - nested list item 1, indented by 6 (2+4) spaces!
              - nested list item 2, indented by 6 (2+4) spaces
                  - double nested list item, indented by 10 (2+4+4) spaces
                    with line wrapped content.

                      including further paragraphs, indented
                      by additional 2 spaces, for a total of
                      12 (2+4+4+2) spaces.

          My third paragraph, indented using 2 spaces.
        ```

    === "Rendered"

        - My first paragraph in a changelog,
          that's line-wrapped and contains a
          list of entries in the next paragraph

            - list item 1, indented by 2 spaces
            - list item 2, indented by 2 spaces
                - nested list item 1, indented by 6 (2+4) spaces!
                - nested list item 2, indented by 6 (2+4) spaces
                    - double nested list item, indented by 10 (2+4+4) spaces
                      with line wrapped content.

                        including further paragraphs, indented
                        by additional 2 spaces, for a total of
                        12 (2+4+4+2) spaces.

            My third paragraph, indented using 2 spaces.

:material-close:{ style="color: #EF5350" } **Way too long** (This should've been the PR description)

```markdown title="changes/161.feature.md"
Introduce support for DNS over TCP.

  Unlike UDP, TCP provides a stream-oriented transport rather than preserving individual message boundaries.
  DNS messages sent over TCP therefore need to be prefixed with a two-byte integer specifying the length
  of the following DNS message.

  The implementation introduces separate transport classes for TCP and UDP communication. The TCP transport
  is responsible for adding the length prefix to outgoing messages and reading the appropriate number of
  bytes from the connection before passing the message to the existing DNS parser.

  Both synchronous and asynchronous implementations are provided. The asynchronous implementation uses
  asyncio streams, while the synchronous implementation uses blocking socket operations.

  Additionally, the resolver now inspects the truncation flag in UDP responses and automatically retries
  the query over TCP when the response has been truncated.

  The existing DNS message encoding and decoding functionality is shared between both transport
  implementations, avoiding unnecessary duplication of protocol handling logic.
```

!!! tip "Verify if your changelog works"

    Our documentation contains a preview of the pending changelog built using towncrier. You can always try building the
    documentation locally (or using the automatic CI docs build on your PR), and visiting the changelog page in that
    documentation (under the **Meta** section), to make sure your changelog entry is getting rendered correctly.

    You can also use the `poe changelog-preview` task mentioned before to see the final generated markdown directly and
    validate that.

## Footnotes

- See <https://keepachangelog.com> for more info about why and how to properly maintain a changelog
- For more info about `towncrier`, check out its [documentation][towncrier-tutorial]

[towncrier]: https://towncrier.readthedocs.io/en/stable/
[towncrier-tutorial]: https://towncrier.readthedocs.io/en/stable/tutorial.html
[changelog]: ../../meta/changelog.md
[activate-venv]: ./setup.md#activating-the-environment
[conventional-commits]: https://www.conventionalcommits.org/en/v1.0.0/
[markdown]: https://www.markdownguide.org/
[github-cli]: https://cli.github.com/
