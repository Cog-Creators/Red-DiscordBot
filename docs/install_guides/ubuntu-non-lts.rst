.. _install-ubuntu-non-lts:
.. os-image-location::

    [ubuntu-2610]
    download_type = 'html'
    url = 'https://cloud-images.ubuntu.com/stonking/current/'
    url_xpath = '''
    concat(
        "../",
        substring-before(substring-after(/html/head/title, "daily ["), "]"),
        "/stonking-server-cloudimg-amd64.img"
    )
    '''
    checksum_file_url_xpath = '''
    concat(
        "../",
        substring-before(substring-after(/html/head/title, "daily ["), "]"),
        "/SHA256SUMS"
    )
    '''

    [ubuntu-2610-amd64v3]
    download_type = 'html'
    url = 'https://cloud-images.ubuntu.com/stonking/current/'
    url_xpath = '''
    concat(
        "../",
        substring-before(substring-after(/html/head/title, "daily ["), "]"),
        "/stonking-server-cloudimg-amd64v3.img"
    )
    '''
    checksum_file_url_xpath = '''
    concat(
        "../",
        substring-before(substring-after(/html/head/title, "daily ["), "]"),
        "/SHA256SUMS"
    )
    '''

    [ubuntu-2610-arm]
    download_type = 'html'
    arch = 'aarch64'
    url = 'https://cloud-images.ubuntu.com/stonking/current/'
    url_xpath = '''
    concat(
        "../",
        substring-before(substring-after(/html/head/title, "daily ["), "]"),
        "/stonking-server-cloudimg-arm64.img"
    )
    '''
    checksum_file_url_xpath = '''
    concat(
        "../",
        substring-before(substring-after(/html/head/title, "daily ["), "]"),
        "/SHA256SUMS"
    )
    '''

    [ubuntu-2610-arm-raspi]
    download_type = 'html'
    arch = 'aarch64'
    machine_type = 'raspi3b'
    image_format = 'raw+xz'
    url = 'https://cdimage.ubuntu.com/ubuntu-server/stonking/daily-preinstalled/current/'
    url_xpath = '''
    concat(
        /html/head/link[@rel="canonical"]/@href, "/stonking-preinstalled-server-arm64+raspi.img.xz"
    )
    '''
    checksum_file_url_xpath = '"SHA256SUMS"'


=========================================
Installing Red on Ubuntu non-LTS versions
=========================================

.. include:: _includes/supported-arch-x64+aarch64.rst

.. include:: _includes/linux-preamble.rst

-------------------------------
Installing the pre-requirements
-------------------------------

Now install the pre-requirements with apt:

.. prompt:: bash

    sudo apt update
    sudo apt -y install python3.14 python3.14-dev python3.14-venv git openjdk-25-jre-headless build-essential nano

.. Include common instructions:

.. include:: _includes/create-env-with-venv3.14.rst

.. include:: _includes/install-and-setup-red-unix.rst
