.. _install-opensuse-tumbleweed:
.. os-image-location::

    [opensuse-tumbleweed]
    download_type = 'xml'
    url = 'https://download.opensuse.org/tumbleweed/appliances/openSUSE-Tumbleweed-Minimal-VM.x86_64-Cloud.qcow2.meta4'
    url_xpath = '/_:metalink/_:file/_:url/text()'
    checksum_file_url_xpath = 'concat(/_:metalink/_:origin/text(), ".sha256")'

    [opensuse-tumbleweed-arm]
    download_type = 'xml'
    arch = 'aarch64'
    url = 'https://download.opensuse.org/ports/aarch64/tumbleweed/appliances/openSUSE-Tumbleweed-Minimal-VM.aarch64-Cloud.qcow2.meta4'
    url_xpath = '/_:metalink/_:file/_:url/text()'
    checksum_file_url_xpath = 'concat(/_:metalink/_:origin/text(), ".sha256")'

=====================================
Installing Red on openSUSE Tumbleweed
=====================================

.. include:: _includes/supported-arch-x64+aarch64.rst

.. include:: _includes/linux-preamble.rst

-------------------------------
Installing the pre-requirements
-------------------------------

openSUSE Tumbleweed has all required dependencies available in official repositories. Install them
with zypper:

.. prompt:: bash

    sudo zypper -n install python315 python315-devel git-core java-25-openjdk-headless nano
    sudo zypper -n install -t pattern devel_basis

.. Include common instructions:

.. include:: _includes/create-env-with-venv3.15.rst

.. include:: _includes/install-and-setup-red-unix.rst
