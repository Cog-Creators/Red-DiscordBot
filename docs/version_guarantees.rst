.. _version-guarantees:

==========
Versioning
==========

Red is versioned as ``major.minor.micro``

While this is very similar to SemVer, we have our own set of guarantees.

| Bumps of the ``major`` version are for project wide rewrites and are not expected
  in the foreseeable future.
| A **major release** is a version in which the ``major`` and/or ``minor`` version fragment
  have changed - i.e. ``X.Y.0``.
  Such a release may include breaking changes per documentation below.

.. _end-user-guarantees:

===================
End-user Guarantees
===================

Red `provides support for wide variety of operating systems <install_guides/index>`.

Support for an entire operating system (including support for any single architecture on that system)
may only be dropped in a **major release**.

Red will continue to, at the very least, support current latest stable version of
each operating system + architecture that were supported by previous micro versions.

In addition to that, we strive (but do not guarantee) to provide support for all versions that
are currently supported by operating system's developers per the table below.
We generally drop support for no longer supported OS versions as soon as they reached
their end-of-life date.

.. note::

    We recommend to always use the latest OS version supported by Red.

.. tip::

    The meaning of architecture names:

    - **x86-64** (also known as amd64) refers to computers running a 64-bit version of the operating system
      on standard Intel and AMD 64-bit processors supporting x86-64-v2 instruction set
      (post-2008 Intel processors and post-2011 AMD processors).
    - **aarch64** (also known as arm64) refers to computers running an ARM 64-bit version of the operating system
      on 64-bit ARM processors (ARMv8-A and ARMv9-A) such as Apple M1 devices or Raspberry Pi computers
      (Raspberry Pi 3B and above, excluding Pi Zero (W/WH) model).
    - **armv7l** (also known as armhf) refers to computers running an ARMv7 version of the operating system
      on 32-bit or 64-bit ARM processors (ARMv7-A, ARMv8-A, ARMv9-A) such as Raspberry Pi computers
      (2B and above, excluding Pi Zero (W/WH) model).

================================   =======================   ============================================================
Operating system version           Supported architectures   Ideally supported until
================================   =======================   ============================================================
Windows 10                         x86-64                    2027-10-12 (`End of Consumer Extended Security Updates (ESU) program <https://www.microsoft.com/en-us/windows/extended-security-updates>`__)
Windows 11                         x86-64                    `End Date <https://learn.microsoft.com/en-us/lifecycle/products/windows-11-home-and-pro>`__
macOS 15 (Sequoia)                 x86-64, aarch64           ~2027-09
macOS 26 (Tahoe)                   x86-64, aarch64           ~2028-09
macOS 27 (Golden Gate)             x86-64, aarch64           ~2029-09
Alma Linux 8                       x86-64, aarch64           2029-05-31 (`security support <https://wiki.almalinux.org/release-notes/>`__)
Alma Linux 9                       x86-64, aarch64           2032-05-31 (`security support <https://wiki.almalinux.org/release-notes/>`__)
Amazon Linux 2023                  x86-64, aarch64           2029-06-30 (`End of Support <https://docs.aws.amazon.com/linux/al2023/release-notes/support-information.html#support-info-by-support-statement-eol>`__)
Arch Linux                         x86-64                    forever (support is only provided for an up-to-date system)
CentOS Stream 9                    x86-64, aarch64           2027-05-31 (`Expected EOL <https://centos.org/stream9/#timeline>`__)
Debian 12 Bookworm                 x86-64, aarch64, armv7l   2028-06-30 (`EOL LTS <https://wiki.debian.org/DebianReleases#Production_Releases>`__)
Fedora Linux 44                    x86-64, aarch64           2027-06-02 (`End of Life <https://fedorapeople.org/groups/schedule/f-44/f-44-key-tasks.html>`__)
Fedora Linux 45                    x86-64, aarch64           2027-12-08 (`End of Life <https://fedorapeople.org/groups/schedule/f-45/f-45-key-tasks.html>`__)
openSUSE Leap 16.0                 x86-64, aarch64           2027-10-31 (`End of Life <https://en.opensuse.org/openSUSE:Roadmap#Leap_16.0>`__)
openSUSE Leap 16.1                 x86-64, aarch64           2028-10-31 (`End of Life <https://en.opensuse.org/openSUSE:Roadmap#Leap_16.1>`__)
openSUSE Tumbleweed                x86-64, aarch64           forever (support is only provided for an up-to-date system)
Oracle Linux 8                     x86-64, aarch64           2029-07-31 (`End of Premier Support <https://www.oracle.com/us/support/library/elsp-lifetime-069338.pdf>`__)
Oracle Linux 9                     x86-64, aarch64           2032-06-30 (`End of Premier Support <https://www.oracle.com/us/support/library/elsp-lifetime-069338.pdf>`__)
Raspberry Pi OS (Legacy) 12        aarch64, armv7l           ~2027-10 (approximate date of release of Raspberry Pi OS 14)
RHEL 8.10                          x86-64, aarch64           2029-05-31 (`End of Maintenance Support <https://access.redhat.com/support/policy/updates/errata#Life_Cycle_Dates>`__)
RHEL 9 (latest)                    x86-64, aarch64           2032-05-31 (`End of Maintenance Support <https://access.redhat.com/support/policy/updates/errata#Life_Cycle_Dates>`__)
RHEL 9.6                           x86-64, aarch64           2027-05-31 (`End of RHEL Premium support <https://access.redhat.com/support/policy/updates/errata#ELC_Planning_Guides>`__)
RHEL 9.8                           x86-64, aarch64           2028-05-31 (`End of RHEL Premium support <https://access.redhat.com/support/policy/updates/errata#ELC_Planning_Guides>`__)
Rocky Linux 8                      x86-64, aarch64           2029-05-31 (`End of Life <https://docs.rockylinux.org/latest/releases/>`__)
Rocky Linux 9                      x86-64, aarch64           2032-05-31 (`End of Life <https://docs.rockylinux.org/latest/releases/>`__)
Ubuntu 22.04 LTS                   x86-64, aarch64           2027-06-30 (`End of Standard Support <https://ubuntu.com/project/docs/release-team/list-of-releases/>`__)
Ubuntu 24.04 LTS                   x86-64, aarch64           2029-06-30 (`End of Standard Support <https://ubuntu.com/project/docs/release-team/list-of-releases/>`__)
Ubuntu 26.04 LTS                   x86-64, aarch64           2031-05-31 (`End of Standard Support <https://ubuntu.com/project/docs/release-team/list-of-releases/>`__)
================================   =======================   ============================================================

.. _developer-guarantees:

====================
Developer Guarantees
====================

Any name (function, class, attribute) listed in the ``__all__`` attribute of
the ``redbot`` module (excluding its submodules), ``redbot.core`` package,
or any of its public submodules (modules that do not start with "_")
is considered a public API and should not break without notice.

Methods of public classes are considered public if they do not start with "_"
or are dunder methods (e.g. ``method()`` and ``__getattr__()`` are public but ``_method()`` isn't).

Any other name (function, class, attribute) in the ``redbot`` package is considered private,
even if it doesn't start with "_".
Lack of ``__all__`` in the module means that all of its names are considered private APIs.

Anything in the ``redbot.cogs`` and ``redbot.vendored`` modules or any of their submodules is specifically
excluded from being guaranteed.

Method names and names of attributes of classes, functions, extensions, and modules
provided by or provided to the bot should not begin with 
``red_`` or be of the form ``__red_*__`` except as documented.
This allows us to add certain optional features non-breakingly without a name conflict.

Any RPC method exposed by Red may break without notice.

If you would like something in here to be guaranteed,
open an issue making a case for it to be moved.

.. _developer-guarantees-exclusions:

Exclusions
----------

Any exclusion from these guarantees should be noted in the documentation of
the affected attribute, function, class, or method. The term "provisional"
may be used in documentation to note such exclusions.

.. _breaking-change-notices:

=======================
Breaking Change Notices
=======================

Breaking changes in Red will be noted in the changelog with a special section.

Breaking changes may only occur when the ``minor`` or ``major`` version is bumped
(a **major release**).

A change not covered by our guarantees may not be considered breaking for these purposes, 
while still being documented as a breaking change in internal documentation
for the purposes of other internal APIs.
