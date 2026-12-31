# Pull Requests

Welcome! If you're interested in contributing to CaneDNS, you've come to the right place. CaneDNS is an open-source
project, and we welcome contributions from anyone eager to help out.

To contribute, you can create a [pull request] in our GitHub repository. Your pull request will then be reviewed by our
maintainers, and once approved, it will be merged into the main repository. Contributions can include bug fixes,
documentation updates, or new features.

!!! important "Code quality requirements"

    While we encourage and appreciate contributions, maintaining high code quality is crucial to us. Before submitting a
    contribution, make sure you're familiar with both this guide, and our general [contributing guidelines], which
    describe our coding standards, development tools, and expected practices. Contributions that don't meet these
    standards may require further changes or be rejected outright.

## Getting assigned to an issue

The very first thing you should do is decide what you actually want to work on. In all likelihood, you already have
something in mind if you're reading this. We strongly recommend (though not require) that you first [open an
issue][issue guide]. Once made, simply leave a: "I'd like to work on this" comment on it.

If you just want to contribute to the project, but you don't yet know what to work on, you're always free to check the
open GitHub issues. Look for ones that don't yet have anyone already assigned to work on them, and for labels such as
`m: good first issue`, `m: help wanted`, or `m: up for grabs`. If you find anything interesting that you'd like to work
on it, leave a comment there, saying: "I'd like to work on this".

Eventually, a maintainer will get back to you and, if appropriate, assign you to the issue. Once that happens, you can
consider this as a soft approval from us, giving you the green light to start working on it. Assigning issues also helps
us coordinate contributions and avoid having multiple people independently working on the same thing, potentially
wasting everyone's time.

Of course, you are welcome to start working on the issue even before getting assigned to it. However, please be aware
that sometimes, we may choose not to pursue a certain feature, because it doesn't fit what we want for the project. In
such cases, your work might not end up being used. Getting the issue assigned tells you ahead of time that we're
actually interested in what was proposed, and agree with it. It can also let us discuss some details about the
implementation approach, which could also end up saving you a fair bit of time, rather than it only being requested as a
change to the PR you already made.

!!! note "Minor tasks don't need an issue"

    While we generally do encourage contributors to open an issue and get assigned to it first, this isn't always
    necessary. If you're just fixing a typo, improving the wording, or making some minor optimizations to the code, you
    can safely skip this step.

    The point of encouraging issues is to prevent needlessly wasting people's time, and letting us do triage and
    bookkeeping. However, with some minor tasks (e.g. fixing typos), it might actually take you longer to create a full
    issue about the problem than it would to just submit a quick fix.

    There's therefore no point in cluttering the issue tracker with a bunch of minor issues that can often be fixed in
    just a few minutes.

If you've been assigned to an issue but no longer have the time or interest to work on it, please let us know. There's
nothing wrong with changing your mind, but letting us know allows us to make the issue available to other contributors
again.

To prevent issues from being blocked by long-term inactivity, we may also remove your assignment if there has been no
visible progress or communication for an extended period of time, particularly if we're interested in getting the issue
resolved or if another contributor would like to work on it.

## Pull Request Body

A well-written PR description is one of the most helpful things you can provide as a contributor. It gives reviewers the
context they need to understand what you're doing and why. It also serves as a long-form explanation for future readers,
including users checking the changelog and digging deeper into a specific change.

We don’t require any strict format here. You’re free to write your PR description however you like, but good
descriptions usually do the following:

- **Link to related issues.** Use GitHub's [closing keywords][gh pr issue linking] if your PR fully resolves a specific
  issue (e.g. `Fixes #21`). Alternatively, if it just relates to another issue, simply mention it (e.g. `See also: #29,
  #65`).
- **Make the description self-contained.** Someone reading the PR should be able to understand the purpose and
  overall impact of the change without having to read the diff or the entire discussion in the linked issue.
  If something has already been discussed extensively in an issue, briefly summarize the relevant points and
  reference the issue for further context.
- **Note anything that affects usage, behavior, or compatibility.** This includes breaking changes, deprecations, or
  changes that might not be obvious to downstream users. These should be well described within the PR body to make it
  clear exactly what changes were made when it comes to these areas. (Even if you'll repeat yourself a little in the PR
  body and the [changelog fragment][changelog-guide], this should be noted down.)
- **Be concise but complete.** You don’t need to write paragraphs and paragraphs. Just aim for enough clarity that a
  reasonably informed reader understands what this PR is about and what it changes just from the PR description.
- **Explain _why_ the change was made**, not just what changed. This helps the reviewer and future readers understand
  the motivation.
- **Mention non-obvious implementation choices.** Sometimes, we end up implementing a feature in a slightly odd way, to
  work around a specific issue. This issue might become obvious when trying to implement it in the more obvious way
  first, but it might not be so obvious to a reviewer. Mention these choices and your reasoning when this happens.
  (Though in many cases, an inline comment in the code is better than one in the PR, so that future readers can see it
  immediately.)
- **Avoid unnecessary clutter:** We generally aren't interested in how many tests were changed, an exact difference
  before and after in the test coverage percentages, or other "readout" style descriptions of what the change did. These
  sort of details are often common with AI generated changes, and usually just clutter the description with details that
  aren't really that important, and are better observed in the code diff or test runs themselves. Instead, these details
  just take up our time on reading info that isn't actually helpful at all. Keep it concise and only mention what's
  actually relevant.
- **Avoid unnecessary clutter.** We generally aren't interested in statistics such as the number of tests modified or
  changes in test coverage percentages. These kinds of "readout" style descriptions, often found in AI-generated PR
  bodies, provide little value when the information is already available in the diff or CI results. Focus on information
  that actually helps reviewers understand the change.

Some helpful tips:

- It's usually better to write a few short paragraphs than a giant bullet list.
- Use markdown formatting if it helps readability (e.g., block quotes for warnings or compatibility notes, headings for
  splitting things up, bullet points, etc.).
- If relevant, add links to documentation or specs.
- Try to avoid using code blocks unless really needed. (We will already look at the actual diff.)

???+ example "Example PR descriptions"

    === "Bug fix"

        **Title:** Fix cancellation of concurrent DNS queries

        **Body:**

        ```markdown
        Fixes #123

        Cancelling an individual query could cause other queries using
        the same resolver to be cancelled as well.

        This happened because we were calling the underlying
        `pycares.Channel.cancel()` method whenever a query coroutine was
        cancelled. However, pycares cancels all pending queries on the
        channel, not just the one we're interested in.

        Instead, cancel only the corresponding future and discard the
        result when the underlying query eventually completes.
        ```

    === "New feature"

        **Title:** Introduce a structured DNS exception hierarchy

        **Body:**

        ```markdown
        Resolves #456

        This introduces dedicated exception classes for common DNS
        resolution failures, such as nonexistent domains, query timeouts,
        and unavailable nameservers.

        All resolution-related exceptions now inherit from a common `DNSError`
        base class, allowing consumers to either handle individual failure
        conditions or catch all DNS-related errors.

        **Breaking change:** Query failures now raise CaneDNS-specific
        exceptions instead of exposing pycares error codes directly.

        ## Reasoning

        Exposing pycares error codes requires consumers to be familiar with
        implementation details of our backend. It also makes handling
        specific failure conditions unnecessarily verbose.

        Providing our own exception hierarchy gives users a more idiomatic
        Python API and reduces the coupling between their applications and
        our choice of DNS backend.

        The original error code is still available as an attribute on the
        exception for debugging purposes or for consumers that need more
        fine-grained error handling.
        ```

    === "Architectural change"

        **Title:** Replace implicit resolver management with explicit resolver instances

        **Body:**

        ```markdown
        This PR resolves #45 and restructures how we manage the lifecycle
        of the underlying pycares channels.

        Previously, the module-level query functions implicitly created and
        maintained a shared resolver. This made simple queries convenient,
        but caused complications when applications needed multiple resolver
        configurations or used more than one asyncio event loop.

        With this change, resolver instances explicitly own their underlying
        pycares channels and can be used as asynchronous context managers,
        making their lifecycle predictable.

        **Breaking change:** The module-level query functions have been
        removed. Users will need to create a `Resolver` instance instead.

        There will not be a deprecation period for these functions. As
        CaneDNS is still in its pre-1.0 development phase, maintaining both
        approaches would unnecessarily complicate the implementation and
        preserve some of the problems this PR is intended to address.

        I've updated the documentation and examples to demonstrate the new
        approach. See #45 for a more detailed discussion of the shortcomings
        of the previous implementation.

        ---

        There are a few implementation decisions that I'd appreciate
        feedback on during review:

        - Each resolver owns a separate pycares channel. This allows different
          resolver instances to have independent nameserver configurations
          and prevents closing one resolver from interfering with another.
          The downside is the additional resource usage when applications
          create many resolver instances.

        - Channels are initialized lazily when the first query is made,
          rather than when the resolver is constructed. This allows resolver
          instances to be configured outside of a running event loop,
          although it also means that some initialization errors won't be
          reported until the first query.

        - Once a resolver has been closed, it cannot be reopened. I considered
          allowing the resolver to recreate its underlying channel, but
          doing so would make its lifecycle less predictable and could hide
          bugs where callers accidentally reuse a closed resolver.

        I'm open to revisiting any of these decisions, these were just what I
        assumed would be the best approach.
        ```

    === "Typo fix"

        **Title:** Fix typo in contributing documentation

        **Body:**

        ```markdown
        <!-- left empty, the code diff is enough for a simple change like this -->
        ```


## Work in Progress PRs

Whenever you open a pull request that isn't yet ready to be reviewed and merged, you can mark it as a **draft**.
This provides both a visual and functional indicator that the PR isn't ready for merging.

Draft PRs are especially useful for getting early feedback, discussing ongoing changes, or exploring potential
solutions without necessarily intending to merge them anytime soon, or at all.

For larger changes, we especially encourage opening a draft PR early and working on it over time, rather than submitting
weeks of work all at once. This allows us to see that progress is being made on an issue we've assigned to you, rather
than leaving it reserved without any visible activity. It also gives us an opportunity to provide feedback before your
implementation is finished.

While draft PRs generally receive less attention from reviewers than PRs marked as ready for review, they aren't
ignored and may receive additional attention when early feedback or discussion is particularly valuable.

Methods of marking PR as a draft:

| **When creating it**                      | **After creation**                          |
| ----------------------------------------- | ------------------------------------------- |
| ![image](../assets/draft-pr-creation.png) | ![image](../assets/draft-pr-conversion.png) |

Once your implementation is complete and is, in your own opinion, ready to be merged, mark it as **Ready for review**

<figure markdown="span">
    ![image](../assets/draft-pr-unmark.png){ width="600" }
</figure>

## Contributing guidelines

In order to make a successful contribution, it is **required** that you get familiar with our [contributing guidelines].

## Automated checks

The project includes various CI workflows that will run automatically for your pull request after every push and check
your changes with various tools. These tools are here to ensure that your code meets our basic quality and correctness
requirements, and to speed up our work during a code review, so that we don't need to point out every little thing, and
can instead let the CI do most of that heavy lifting.

If this is your first contribution to the project, your CI workflows may require approval from a maintainer before they
can run. This is a security measure, so don't be surprised if the checks aren't running immediately after you opened the
PR. Simply wait for a maintainer to approve them:

<figure markdown="span">
    ![image](../assets/workflow-needs-approval.png){ width="600" }
</figure>

Once the CI workflows were approved (or, if you're an established contributor), you will soon notice an icon next to
your commits, which will be one of:

- :octicons-dot-fill-16:{ style="color: #d29922" }: Some CI checks are still pending or running.
- :octicons-check-16:{ style="color: #3fb950" }: All configured CI checks have passed.
- :octicons-x-16:{ style="color: #f85149" }: One or more CI checks have failed.

If you see that a CI workflow fails on your PR, it is an indication that one of the tools that we're using to check your
code has failed. To find more info, click on the icon to see which workflows have failed, and for more info, click on
the **Details** button next to it:

<figure markdown="span">
    ![image](../assets/failed-ci-commit.png){ width="600" }
</figure>

Alternatively, you should also be able to see a workflow status for the PR as a whole near the bottom of the pull
request page. In this case, to see the details, you can simply click on the name of the failed workflow to get to the
details page:

<figure markdown="span">
    ![image](../assets/failed-ci-pr.png){ width="600" }
</figure>

In the details, you will see the individual steps that the workflow consists of, and exactly where it failed:

<figure markdown="span">
    ![image](../assets/ci-workflow-run-details.png){ width="600" }
</figure>

You can then click on the failing step, to see the log from this step, that will have the exact error message from the
relevant tool:

<figure markdown="span">
    ![image](../assets/ci-workflow-run-ruff-formatter-error.png){ width="600" }
</figure>

And now you know what's wrong, and how to fix it!

That all said, you generally shouldn't rely purely on these CI workflows to let you know if you made a mistake, instead,
you should run these tools on your own machine during the development. Many of these tools can fix the violations for
you automatically and it will generally be a better experience for you than a constant back-and-forth with the CI,
leading to a bunch of "Fix the CI" commits, which just clutter the git history.

Make sure to read our [contributing guidelines] thoroughly, as they describe how to use these tools and even how to have
them run automatically before each commit, so you won't forget.

Passing the CI workflows is a requirement in order to get your pull request merged. If a maintainer sees a PR that's
marked as ready for review, but isn't passing the CI, we'll often refrain from even reviewing it, as we consider it
incomplete.

!!! note "CI failures outside your control"

    If your PR cannot pass CI for reasons outside your control, let us know in the PR description or a comment.

    Although we try to keep our workflows stable and reliable, issues with our CI configuration or GitHub's
    infrastructure can occasionally cause checks to fail.

    In such cases, we can merge your PR even with failing checks, or provide a fix that you can incorporate into your
    branch.

    Letting us know about this is generally enough, and we can merge your PR even with failing checks in these special
    cases, or update the underlying issue in the CI workflow, which you can then merge back into your own branch, making
    the CI pass again.

## Code Review

All pull requests will need to be reviewed by at least one team member (maintainer) before merging. The reviewer will
provide feedback and suggestions for improvement.

Once a maintainer approves your pull request, it can be merged into the `main` branch.

??? question "How do I request a review?"

    You can explicitly request a review from someone by [assigning them as a reviewer][assigning pr reviewer] to your
    pull request.

    However, you can also just wait until we get to your PR. You aren't expected to assign reviewers unless you want
    someone specific to do the review. Just make sure that your PR is marked as ready for review and not draft.

### Receiving Feedback

It's perfectly normal for a pull request to require changes after a review. Feedback isn't necessarily an indication
that you've done something wrong, but rather an opportunity to improve the implementation together.

If a reviewer requests changes, either address them or explain why you believe a different approach would be more
appropriate. You're welcome to disagree with suggestions and discuss alternatives, as long as the discussion remains
constructive.

Maintainers aren't infallible, and sometimes a suggested change can actually make the implementation worse. As the
author, you've likely spent more time working on the implementation than the reviewer, and you may be aware of
considerations that they've overlooked. Don't feel obligated to blindly follow every suggestion simply because it came
from a maintainer.

The goal of a code review is to arrive at the best solution together. That said, if a maintainer makes a final decision
after considering the discussion, we do ask that you respect it, even if you would personally prefer a different
approach.

#### Resolving review conversations

When addressing review feedback, we generally prefer that you leave the requested review conversations unresolved, so
that the reviewer can verify the changes for themselves and resolve them afterwards.


<figure markdown="span">
    ![image](../assets/pr-resolve-conversation.png){ width="600" }
</figure>

You can indicate that you've addressed a request by leaving a short reply or a reaction (e.g. a thumbs-up) on the review
comment. If it's already clear from your latest changes that you've addressed the feedback, neither is strictly
necessary.

For trivial changes, such as fixing a typo or applying a GitHub code suggestion exactly as written, you're welcome to
resolve the conversation yourself. For more involved changes, however, please leave that to the reviewer. If in doubt,
it's better to leave a conversation opened.

Before a pull request can be merged, we require that all review conversations are resolved. We use this policy to make
sure that we don't forget about something that was already pointed out, especially in bigger PRs where GitHub tends to
collapse older messages together, and it's easy to skip a suggestion that GitHub hid. This is also why we like to close
these suggestions ourselves, so that we can verify that our request was met in the way that we approve of.

### Giving Feedback

You don't need to be a maintainer to provide feedback on other pull requests. Reviewing other contributions is a great
way to learn more about the project, become involved in its development and future, and help reduce the workload of the
maintainers. We're all volunteers who dedicate some of our free time to open-source development, so any help with
maintaining the project is greatly appreciated.

Reviewing other PRs is also a productive way to spend some time while waiting for your own PR to be reviewed. By
identifying issues and suggesting improvements early, you can help speed up the overall review process and save
maintainers from having to provide much of the same feedback themselves.

Of course, reviewing other PRs is entirely optional. If you're interested in giving it a try, we encourage you to do so,
but it's not something we expect of you as a contributor.

When reviewing a pull request, aim to be constructive and specific. Highlight areas that need improvement and suggest
potential solutions. If you have any questions or concerns about something in the code, don't hesitate to ask the author
for clarification. If something is difficult to understand during review, it may also be difficult for future
maintainers to understand.

During a code review, try to focus on the following aspects:

- Correctness and functionality
- Code quality and readability
- Test coverage
- Documentation updates
- Adherence to the project guidelines

??? example "Good Code Review Feedback"

    Here are some examples of good code review feedback:

    ```
    - Great work on the new function! I'd say the implementation looks good overall.
    - The tests cover most of the functionality, but they're missing a test case for edge case X. Could you please add a test for that?
    - The logic in the new function is somewhat complex. Can we break it up into smaller functions for better clarity?
    - The new feature is well-implemented, but it would be great to add more inline comments to explain the logic, as
      it isn't easy to understand.
    - There's a typo in the docstring.
    - The configuration settings are hard-coded. Can you move them to a configuration file to make it easier to manage?
    - The code changes look good, but you forgot to update the usage documentation.
    ```

Always be respectful and considerate when giving feedback. Remember that the goal is to improve the code and help the
author grow as a developer.

!!! success "Be Positive"

    Don't forget to acknowledge the positive aspects of the contribution as well!

[pull request]: https://docs.github.com/en/pull-requests
[issue guide]: ./issue-guide.md
[changelog-guide]: ./guides/changelog.md
[contributing guidelines]: ./guides/index.md
[assigning pr reviewer]: https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/requesting-a-pull-request-review
[gh pr issue linking]: https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/linking-a-pull-request-to-an-issue#linking-a-pull-request-to-an-issue-using-a-keyword
