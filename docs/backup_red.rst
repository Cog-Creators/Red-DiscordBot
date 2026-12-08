.. _backup-red:

============================
Backing Up and Restoring Red
============================

Red can be backed up and restored to any system as long as it is a supported per our `end-user-guarantees`.
The system it's restored to can be different from the system that was backed up.

.. note::

    Some 3rd-party cogs may not support all systems that Core Red supports and such cogs may therefore not work,
    if restored to an unsupported system. This does not affect cogs that do not impose additional restrictions.

.. contents::
    :local:
    :depth: 2

What is included in a backup
****************************

A backup made with ``redbot-setup backup`` is a ``.tar.gz`` archive that contains:

- the instance's configuration (its original name, data path and storage backend details),
- all files stored in the instance's data path, including the data of Red's core and of all cogs
  (both core and 3rd-party ones). If your instance uses the PostgreSQL storage backend,
  the data is exported from the database and stored in the backup in JSON format.
- the list of repos added through Downloader (their URLs, names and branches)
  and the list of cogs installed from them, including the commits they were installed from.

The following are **not** included in the backup:

- The code of the 3rd-party repos and cogs installed through Downloader, as well as the libraries
  they depend on. Instead, during restore, the repos are cloned again from their URLs and the cogs
  are reinstalled from the same commits they were originally installed from. This means that if
  a repo no longer exists, has become private, or no longer contains the commit a cog was installed from,
  that cog will not be restored automatically - you will need to find and install it again yourself.
- Cogs stored in custom cog paths (added with ``[p]addpath``) that are located outside of the instance's
  data path. If you use such paths, you should back them up separately.
- Lavalink's jar file and Audio's log files. If you use the managed Lavalink node, it will be downloaded again when Audio cog is loaded.
- Red itself and the virtual environment it is installed in. You will need to `install Red <install-guides>`
  before restoring the backup.

Creating backups
****************

Windows
-------

To make a backup, perform the following steps:

#. Stop the bot, ideally with ``[p]shutdown``.
#. Activate your venv.

    .. prompt:: batch

        "%userprofile%\redenv\Scripts\activate.bat"
#. Backup your Red instance with the following command:

    .. prompt:: batch
        :prompts: (redenv) C:\\>

        redbot-setup backup <your instance name>

    .. attention::

        Replace ``<your instance name>`` with the name of the instance you want to backup.
#. The command will create a backup file for you and show you the path to it.

.. tip::
    
    If you want to backup your instance to a custom folder,
    you can run the ``redbot-setup backup`` command as shown below,
    replacing ``C:\path\to\backup\folder`` with the path to the folder that
    you want to backup your instance to:

    .. prompt:: batch
        :prompts: (redenv) C:\\>

        redbot-setup backup <your instance name> C:\path\to\backup\folder

Linux & Mac
-----------

To make a backup, perform the following steps:

#. Stop the bot, ideally with ``[p]shutdown``.
#. Activate your venv.

    .. prompt:: bash

        source ~/redenv/bin/activate
#. Backup your Red instance with the following command:

    .. prompt:: bash
        :prompts: (redenv) $

        redbot-setup backup <your instance name>

    .. attention::

        Replace ``<your instance name>`` with the name of the instance you want to backup.
#. The command will create a backup file for you and show you the path to it.

.. tip::
    
    If you want to backup your instance to a custom folder,
    you can run the ``redbot-setup backup`` command as shown below,
    replacing ``/path/to/backup/folder`` with the path to the folder that
    you want to backup your instance to:

    .. prompt:: bash
        :prompts: (redenv) $

        redbot-setup backup <your instance name> /path/to/backup/folder

Restoring backups
*****************

Windows
-------

To restore a backup, perform the following steps:

#. `Install Red <windows-install-guide>` on the new machine/location, skipping the ``redbot-setup`` step.
#. Activate your venv.

    .. prompt:: batch

        "%userprofile%\redenv\Scripts\activate.bat"
#. Restore your Red instance with the following command:

    .. prompt:: batch
        :prompts: (redenv) C:\\>

        redbot-setup restore C:\path\to\backup\file.tar.gz

    .. attention::

        Replace ``C:\path\to\backup\file.tar.gz`` with the path to the backup file
        that you want to restore from.

#. The command will guide you through the restore process.

Linux & Mac
-----------

To restore a backup, perform the following steps:

#. `Install Red <install-guides>` on the new machine/location, skipping the ``redbot-setup`` step.
#. Activate your venv.

    .. prompt:: bash

        source ~/redenv/bin/activate
#. Restore your Red instance with the following command:

    .. prompt:: bash
        :prompts: (redenv) $

        redbot-setup restore /path/to/backup/file.tar.gz

    .. attention::

        Replace ``/path/to/backup/file.tar.gz`` with the path to the backup file
        that you want to restore from.

#. The command will guide you through the restore process.
