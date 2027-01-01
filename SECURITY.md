# Security Policy

<!-- --8<-- [start:policy] -->

We welcome and appreciate the time and effort that security researchers and members of our community dedicate to making
CaneDNS more secure.

> [!WARNING]
> **Do not disclose suspected security vulnerabilities publicly.**
>
> Please do not report vulnerabilities through public GitHub issues, pull requests, public Discord channels, or other
> publicly visible / shared communication channels. Instead, use one of the private reporting methods described below.

## Reporting a Security Vulnerability

### Preferred Reporting Method

Our preferred method of receiving vulnerability reports is through [GitHub Private Vulnerability
Reporting][github-private-vulnerability-reporting].

To submit a report:

1. Navigate to the **Security and quality** tab of the [CaneDNS GitHub repository][repository].
2. Click **Report a vulnerability**.
3. Fill in the report with as much relevant information as possible and submit it.

![GitHub's Security tab (screenshot)][security-tab-screenshot]

Your report will not be publicly visible. GitHub provides a private space where we can discuss the vulnerability,
collaborate on a fix, and prepare a security advisory.

### Alternative Reporting Methods

If you do not have a GitHub account, are unable to use GitHub's private vulnerability reporting feature, would like to
stay anonymous for the reporting purposes, or would simply prefer to communicate with us elsewhere, you are welcome to
contact any of the project's maintainers directly.

You can find the available contact methods, on our [contact page][contact], just make sure to use only those methods
that allow private communication that can only be seen by you and the maintainers. Never use public channels for
reporting purposes!

### Writing a Vulnerability Report

Whenever possible, we recommend including the following information in your report:

- **Description:** A clear explanation of the vulnerability, including what causes it and which part of CaneDNS it
  affects.
- **Affected versions:** The versions of CaneDNS that you have identified as vulnerable, ideally including the earliest
  affected version if known.
- **Reproduction:** A minimal reproducible example, proof of concept, or a detailed description of the steps necessary
  to reproduce the issue.
- **Environment:** Relevant information about your environment, such as the Python version, operating system, versions
  of relevant dependencies.
- **Security impact:** An explanation of how the vulnerability could be exploited, what an attacker would need to
  control, and what consequences an exploitation of the vulnerability could have.
- **Potential mitigations:** Any known workarounds, proposed fixes, or other information that could help us address the
  vulnerability. (You do not need to include these, especially if you are not a developer, but if you already know where
  the mistake is and how to fix it, let us know.)
- **Use of AI:** Whether AI-assisted tools were involved in discovering, investigating, or preparing the report.
- **Attribution:** Your GitHub username or another preferred form of attribution, if you wish to receive public
  credit for your report.

> [!TIP]
> **A vulnerability report does not need to be exhaustive.**
>
> The information listed above is intended to help you prepare a useful report, not to impose strict requirements
> on what we are willing to investigate.
>
> If you cannot determine the full extent of a vulnerability, identify all affected versions, or produce a minimal
> reproduction, we still encourage you to report what you have found. We can work through the remaining details
> together.

<details>
    <summary>Report Quality and AI-assisted Research</summary>

    We welcome AI-assisted security research, but ask that you independently review and, where possible, verify the
    findings before submitting a report. Please also disclose the use of AI-assisted tools in your report.

    <p>Investigating inaccurate or poorly researched reports takes time away from addressing genuine security issues.
    Repeated submission of low-quality or unverified reports, whether AI-generated or otherwise, may result in future
    reports being ignored or reporting privileges being revoked.</p>

</details>


## Scope and Threat Model

CaneDNS is a DNS client and stub resolver library. Our security policy covers vulnerabilities introduced by CaneDNS
itself, including its handling of untrusted DNS data, its implementation of security mechanisms, and its integration
with underlying libraries.

Issues arising solely from insecure application design, inappropriate configuration, or reliance on security guarantees
that CaneDNS does not provide are outside the scope of this policy.

### Upstream Dependencies

Much of the underlying DNS functionality in CaneDNS is provided by [c-ares][c-ares].

Vulnerabilities in upstream dependencies should be reported directly to the affected project in accordance with
its security policy (see the [c-ares Security Reporting Policy][c-ares-security]). We do not assume responsibility
for fixing or developing workarounds for upstream vulnerabilities.

Issues introduced by the way CaneDNS integrates with or uses its dependencies remain within our scope.

> [!NOTE]
> If you are unsure where a vulnerability originates, feel free to report it to us privately. We will do our best
> to help identify the affected component.

## Supported Versions

Security fixes generally follow our regular release and maintenance practices as other fixes in CaneDNS. We actively
maintain only the latest release series, and users should expect to upgrade to a newer version to receive security
fixes.

### Backports

We do not ordinarily backport fixes, including security fixes, to older release series.

Exceptions may be made at the maintainers' discretion, particularly for critical vulnerabilities discovered shortly
after a release introducing breaking changes. However, we do not guarantee any maintenance or grace period for older
release series.

### Security Fix Releases


We aim to deliver security fixes through patch releases whenever practical. However, security fixes may also be included
in minor or major releases alongside other changes.

If our `main` branch already has other unreleased features or breaking changes, our usual process is to simply merge the
security fixed on top, and make a new release from there. In some cases, if the existing changes aren't yet ready to be
released, we can choose to backport the fix instead, to avoid delaying it. We additionally try to avoid making an
upgrade that also introduces breaking changes to be the only way to receive a security fix. In this case, we are also
more likely to perform a backport, but this is not an absolute guarantee.

> [!TIP]
> We strongly recommend keeping CaneDNS up to date and monitoring our published [security
> advisories][security-advisories].

## Vulnerability Handling and Disclosure

### Acknowledgement and Assessment

We aim to acknowledge vulnerability reports within a few days, preferably within one week.

As CaneDNS is maintained by volunteers, we cannot promise specific response or resolution timeframes. If you have not
received a response, you are welcome to follow up, try to reach out to another maintainer, or use multiple alternative
channels to speed things up.

We will assess the validity, scope, severity, and impact of the reported vulnerability, and may ask you for additional
information where necessary.

### Fixing and Releasing

Confirmed vulnerabilities will generally be addressed privately. We may involve the reporter in reviewing or testing the
proposed fix and coordinate with upstream maintainers where necessary.

Once ready, the fix is typically merged through a regular pull request, followed by a new release shortly after merging.
For particularly sensitive vulnerabilities, we may adjust this process to minimize premature exposure.

### Public Disclosure

Following the release of a fix, we will publish a [GitHub Security Advisory][security-advisories] detailing the
vulnerability, its impact, affected and patched versions, and any available mitigations. We may also request a CVE
identifier or handle further public announcements, though a Security Advisory is the primary way we announce problems.

We ask reporters to keep vulnerability details confidential until the fix and advisory have been published. If you have
a disclosure deadline or intend to publish independent research, please let us know in advance.

## Reporter Attribution

We credit reporters through GitHub Security Advisories. If reporting outside of GitHub, please include your GitHub
username or another preferred form of attribution, such as a name, pseudonym, or social media handle.

If you wish to remain anonymous, please say so in your report right away to avoid us accidentally publishing any contact
information about you that you do not wish to be published.

## Bug Bounties

CaneDNS is a volunteer-maintained project and does not offer financial rewards for vulnerability reports. Nevertheless,
we greatly appreciate responsible disclosures and contributions to the security of the project.

[repository]: https://github.com/py-mine/canedns
[report-vulnerability]: https://github.com/py-mine/canedns/security/advisories/new
[security-advisories]: https://github.com/py-mine/canedns/security/advisories
[github-private-vulnerability-reporting]: https://docs.github.com/en/code-security/how-tos/report-and-fix-vulnerabilities/report-privately
[contact]: https://py-mine.github.io/canedns/latest/meta/contact/
[c-ares]: https://github.com/c-ares/c-ares
[c-ares-security]: https://github.com/c-ares/c-ares/security/policy

<!-- --8<-- [end:policy] -->

[security-tab-screenshot]: docs/assets/canedns_security_tab_github.png
