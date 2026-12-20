# Versioning Practices & Guarantees

CaneDNS follows the [Semantic Versioning][semver] model, using version numbers in the `MAJOR.MINOR.PATCH` format to
communicate the nature of changes introduced in each release.

Internally and for distribution, CaneDNS version numbers follow [PEP 440](https://peps.python.org/pep-0440). This
primarily affects the exact format of pre-releases, post-releases, and development releases, but does not change the
meaning of major, minor, or patch version increments.

!!! danger "Initial development phase"

    CaneDNS is currently in its initial development phase (pre v1.0.0). During this phase, the public API should not
    be considered as stable yet.

    This means that **breaking changes may occur in minor version releases**. Essentially, during this phase, minor
    releases should be treated as equivalent to major releases.

    The guarantees described for patch releases still apply during this phase.

## Versioning Model

In general, we distinguish three different types of releases:

- **Major releases** (`1.x.x` -> `2.0.0`): Introduce backward-incompatible changes to the public API.
- **Minor releases** (`1.0.x` -> `1.1.0`): Introduce new backward-compatible functionality, deprecations, or significant
  internal improvements.
- **Patch releases** (`1.0.0` -> `1.0.1`): Introduce backward-compatible bug fixes.

Minor releases may also include changes that would otherwise qualify for a patch release. Similarly, major releases may
include changes that would otherwise qualify for a minor or patch release.

## Public API

The compatibility guarantees described on this page apply exclusively to the **public API** of CaneDNS.

The public API consists of the **documented** interfaces of the library, including their documented behavior, function
signatures, classes, and attributes.

Internal implementation details are not part of the public API and may change without prior notice.

- Undocumented modules, classes, functions, and attributes are NOT considered a part of the public API.
- Any module, package, attribute, or symbol whose name starts with an underscore (`_`) is considered internal and is not
  a part of the public API.
- Anything that is documented, but explicitly explained as private API does not belong to the public API.
- Otherwise, any documented behavior can be considered stable and must follow these versioning guarantees.

!!! note

    The fact that an interface is accessible or importable does not necessarily mean that it is part of the public API.

## Release types and guarantees

!!! warning "Bug fixes are not backported"

    CaneDNS primarily supports the **latest released version** of the library. Bugs are fixed only in that version, and
    fixes are generally not backported to older releases (you should update instead).

    This includes most bug fixes and the vast majority of security-related fixes. Backporting fixes significantly
    increases maintenance overhead and often requires maintaining multiple diverging code paths, which is not
    sustainable for this project.

    In exceptional cases, a truly critical issue may be addressed via a hotfix release. Such cases are rare and handled
    on a best-effort basis. If you rely on older versions of CaneDNS, you may encounter bugs that will not be fixed
    unless you upgrade.

### Patch releases (x.y.PATCH)

A Patch release can contain:

- Bug fixes
- Documentation changes of any kind (e.g. new docs pages, or also changes to docstrings of some public API objects in
  the codebase)
- Internal improvements that do not change the public API contract
- Breaking changes in private API
- Dependency updates (including major dependency updates), as long as the public contract of this library remains
  compatible
- Changes in the library's public API typing behavior (see [Typing stability guarantees](#typing-stability-guarantees))

Patch releases do **not** contain breaking changes to the public API. They also generally don't introduce any new
behavior, other than for purposes of resolving existing bugs, or internal updates.

Note that in some cases, if you are relying on behavior which we consider to be a bug, it is possible that we might end
up changing this behavior in a `PATCH` release, in an effort to fix the unintentional, wrong behavior, breaking your
dependency. Bug-fixes pretty much always happen without any deprecations.

!!! example

    If CaneDNS incorrectly decodes a compressed domain name in a DNS response, correcting that decoding is considered a
    bug fix, even if it changes the value returned for affected DNS records.

    Applications that relied on the previously incorrect value may need to be updated, even though we would not consider
    this to be a breaking change for our versioning model.

Another important note to mention is that CaneDNS will not make any efforts to delay its runtime dependency version
updates to align them with minor or major releases. Transitive breakages caused by dependency updates are considered
acceptable as long as CaneDNS's documented public API remains compatible.

### Minor releases (x.MINOR.z)

Generally, minor releases exist to introduce new features to the library in a non-breaking way. They may include:

- New public features (new classes, functions, parameters, constants) without affecting existing behavior
- New optional arguments in public functions/class constructors with sensible defaults that don't change existing usage
- **New deprecations** (introduced as warnings containing new replacements / deprecation reasons)
- Backwards-compatible behavior improvements
- Dropping support for a Python version (e.g. dropping Python 3.10 because it has reached its
  [end-of-life](https://devguide.python.org/versions/)).
- Any additional changes that patch releases can contain

Minor releases do **not** intentionally introduce breaking changes to the documented public API.

#### Deprecations in minor releases

New deprecations may be introduced in minor releases for behavior that is scheduled for removal in the next major
version. These deprecations are emitted as warnings and do not immediately break existing code. For more information
about our deprecation handling, see the [Deprecations and removals](#deprecations-and-removals) section.

### Major releases (MAJOR.y.z)

Major releases may include breaking changes to the documented public API. These will be called out in the changelog and
typically include one or more of:

- Removing a documented public class, function, or attribute
- Renaming a public API without a deprecated alias
- Changing the default value or meaning of a function parameter in a way that changes original usage
- Removing a deprecated alias or deprecated import path
- Any additional changes that minor and patch releases can contain

We generally try to avoid immediate breaking changes that didn't go through at least a brief deprecation period of at
least 1 release cycle (e.g. deprecation will first be introduced in `v12.4.0`, before the old behavior is removed in
`v13.0.0`).

If a major refactor of the library was performed, or just generally one that is expected to make a lot of our users face
deprecations, we try to introduce even these deprecations in a major release, instead of a minor one (with them staying
in the project until the next major release after this one). Though this is not a guarantee.

We can however still choose to not go through deprecations at all and introduce entirely new breaking changes in a new
major release. We will try to avoid this unless we have a good reason to do so.

### Typing stability guarantees

CaneDNS is a strongly typed library which actively supports and encourages the use of type checkers.

However, typing definitions occasionally need to change alongside internal refactors so that CaneDNS itself remains
internally type-correct, and Python's typing system unfortunately does not really provide a practical way to deprecate
types gracefully.

For this reason, **typing breakages may occur even in patch releases**.

We actively try to avoid significant typing breakages or postpone them to minor or even major releases when possible,
but if doing so would slow down our ability to deliver a necessary bug-fix or feature, we do not consider maintaining
the stability of the public typing interface significant enough to prevent us from shipping such a change.

!!! example

    To understand what we mean by breaking changes in the public typing interface, it can include things like:

    - Adding a `@final` decorator to one of our classes
    - Making a class generic
    - Introducing an additional type parameter to an already generic class
    - Removing a generic type parameter / making a class no longer generic
    - Adding a convenience type alias variable
    - Adding a new type into a union of types in an exposed convenience type-alias
    - Changes to method signatures that might affect compatibility with structural subtyping (`Protocol`), despite being
      backward-compatible at runtime

    Any of these changes can occur even in a patch release.

### Deprecations and removals

When we deprecate something, we aim to emit a `DeprecationWarning` with a message containing:

- What was deprecated
- What to use instead (if a replacement is available)
- A target removal version

When we deprecate something, we generally aim to remove it in the next **major release**, since after that deprecation
was introduced. (E.g. a deprecation introduced in `v12.2.0` will most likely have its removal scheduled in `v13.0.0`).
For some more significant changes, or changes made just before the next major release, we can sometimes keep a
deprecation around for longer though (e.g. a deprecation introduced in `v12.2.0` with removal scheduled for `v14.0.0`).

We will **always** explicitly include a scheduled removal version in deprecation warnings. Until that version, the
deprecated behavior is guaranteed to remain functional.

Removal may be postponed to a later release, but will not be brought forward to an earlier release.

#### Post-removal deprecation handling

Once a deprecated feature has passed its stated removal version, its use will result in a breaking change. This is
guaranteed to happen in the stated removal version.

!!! warning "Relying on deprecation behavior after its removal is unsupported"

    Where feasible, CaneDNS will explicitly raise the corresponding `DeprecationWarning` as a hard exception, rather
    than allowing the removal to manifest as a less clear runtime failures (such as `AttributeError`). This is a
    deliberate best-effort attempt to provide clearer diagnostics and improve the upgrade experience.

    This behavior is **not part of the versioning guarantees**. Any post-removal deprecation handling is considered
    **temporary by design** and may be intentionally removed after some time, including in patch releases.

    Users must not rely on the presence, wording, or longevity of post-removal deprecation handling. After removal,
    failures may surface as generic runtime errors without any direct reference to the original deprecation.

    Generally, when feasible, an update like `v12.2.0` -> `v13.0.0` might include understandable post-deprecation
    errors, however, `v13.0.1` might no longer contain these.

In general, you should always pay attention to deprecation warnings and resolve them ahead of time, ideally after any
minor updates, but at the very least before upgrading to a new major version, to avoid unclear hard breakages.

## Communicating Breaking Changes

Breaking changes will be explicitly identified in the changelog for the corresponding release.

Where applicable, changelog entries will include:

- A description of the affected functionality.
- The reason for introducing the breaking change.
- Instructions for migrating existing code to the new API.

Users are encouraged to review the changelog before upgrading to a new major release.

[semver]: https://semver.org/
