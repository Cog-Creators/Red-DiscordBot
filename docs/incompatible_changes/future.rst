.. _deprecated-functionality:

===================================================
Future changes (currently deprecated functionality)
===================================================

.. include:: _includes/preamble.rst

.. contents::
    :depth: 4
    :local:

For Users
*********

Behavior changes
~~~~~~~~~~~~~~~~

Red will no longer support running on armv7l architecture
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Starting with version 3.6.0, we will no longer support running Red on Linux systems
using the **armv7l** (also known as armhf) architecture.
Most ARM-based machines support 64-bit execution state so, if you're running
an **armv7l** Linux system, you will just need to switch to an operating system
that uses the **aarch64** (also known as arm64) architecture instead.

Since many dependencies that support ARM only support **aarch64**, continuing to
support the **armv7l** architecture has been a challenge. In particular, some of
Audio's optional dependencies do not support this architecture already and some of
the new dependencies we plan on using do not support it either.

Red will no longer support running on Intel-based Macs (macOS x86_64)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Starting with version 3.6.0, we will no longer support running Red on Intel-based Macs
(macOS x86_64).

With the release of macOS 27 dropping support for Intel processors, we will no longer
be able to validate whether Red works on macOS x86_64. More so, some of our dependencies
have already dropped support for macOS x86_64 in their latest releases meaning we would
be unable to keep these dependencies up-to-date and secure.

Red will stop supporting Python 3.8.1-3.10.x
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Starting with version 3.6.0, we will no longer support running Red on Python 3.8.1-3.10.x.
Red 3.6 will continue to support Python 3.11 and will introduce support for Python 3.12-3.15.

Python 3.8.1-3.10.x releases have reached their end-of-life and we therefore plan to
stop supporting them. The newly introduced redbot-update command (see `../update_red`)
should help making it easy to migrate your Red installation to a newer Python version.


For Developers
**************

Removals
~~~~~~~~

`SimpleMenu`'s ``select_menu`` attribute
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

.. deprecated-removed:: 3.5.14 60

The `SimpleMenu`'s ``select_menu`` attribute has been deprecated.

Any behaviour enabled by the usage of this attribute should no longer be depended on.
If you need this for something and cannot replace it with the other functionality,
create an issue on Red's issue tracker.

Downloader's shared libraries
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

.. deprecated-removed:: 3.2.0 2500

Shared libraries have been deprecated in favor of pip-installable libraries.
Shared libraries do not provide any functionality that can't already be achieved
with pip requirements *and* as such don't provide much value in return for
the added complexity.

Known issues, especially those related to hot-reload, were not handled automatically
for shared libraries, same as they are not handled for the libraries installed
through pip.
