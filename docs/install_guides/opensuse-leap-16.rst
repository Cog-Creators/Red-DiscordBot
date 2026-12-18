.. _install-opensuse-leap-16:
.. os-image-location::

    [opensuse-leap-160]
    download_type = 'xml'
    url = 'https://download.opensuse.org/distribution/leap/16.0/appliances/Leap-16.0-Minimal-VM.x86_64-Cloud.qcow2.meta4'
    url_xpath = '/_:metalink/_:file/_:url/text()'
    checksum_xpath = '/_:metalink/_:file/_:hash[@type="sha-256"]/text()'

    [opensuse-leap-160-arm]
    download_type = 'xml'
    arch = 'aarch64'
    url = 'https://download.opensuse.org/distribution/leap/16.0/appliances/Leap-16.0-Minimal-VM.aarch64-Cloud.qcow2.meta4'
    url_xpath = '/_:metalink/_:file/_:url/text()'
    checksum_xpath = '/_:metalink/_:file/_:hash[@type="sha-256"]/text()'

    [opensuse-leap-161]
    download_type = 'xml'
    url = 'https://download.opensuse.org/distribution/leap/16.1/appliances/Leap-16.1-Minimal-VM.x86_64-Cloud.qcow2.meta4'
    url_xpath = '/_:metalink/_:file/_:url/text()'
    checksum_xpath = '/_:metalink/_:file/_:hash[@type="sha-256"]/text()'

    [opensuse-leap-161-arm]
    download_type = 'xml'
    arch = 'aarch64'
    url = 'https://download.opensuse.org/distribution/leap/16.1/appliances/Leap-16.1-Minimal-VM.aarch64-Cloud.qcow2.meta4'
    url_xpath = '/_:metalink/_:file/_:url/text()'
    checksum_xpath = '/_:metalink/_:file/_:hash[@type="sha-256"]/text()'

=====================================
Installing Red on openSUSE Leap 16.0+
=====================================

.. include:: _includes/supported-arch-x64+aarch64.rst

.. include:: _includes/linux-preamble.rst

-------------------------------
Installing the pre-requirements
-------------------------------

openSUSE Leap 16.0+ has all required dependencies available in official repositories. Install them
with zypper:

.. prompt:: bash

    sudo zypper -n install python313 python313-devel git-core java-25-openjdk-headless nano
    sudo zypper -n install -t pattern devel_basis

.. Include common instructions:

.. include:: _includes/create-env-with-venv3.13.rst

.. include:: _includes/install-and-setup-red-unix.rst
