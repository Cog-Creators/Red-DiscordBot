.. Publishing cogs for V3

Publishing cogs for Red
=======================

Users of Red install 3rd-party cogs using Downloader cog. To make your cog available
to install for others, you will have to create a git repository
and publish it on git repository hosting (for example `GitHub <https://github.com>`_)

Repository Template
-------------------

We have standardized what a repository's structure should look like to better assist
our Downloader system and provide essential information to the Red portal.

The main repository should contain at a minimum:

 - :ref:`An info.json file <info-json-format>`
 - One folder for each cog package in the repository

   - refer to :doc:`/guide_cog_creation` for information on how to create a valid cog package
   - you should also put :ref:`info.json file <info-json-format>` inside each cog folder

We also recommend adding a license and README file with general information about the repository.

For a simple example of what this might look like when finished,
take a look at `our example template <https://github.com/Cog-Creators/Applications>`_.

.. _info-json-format:

Info.json format
----------------

The optional info.json file may exist inside every package folder in the repo, 
as well as in the root of the repo. The following sections describe the valid 
keys within an info file (and maybe how the Downloader cog uses them).

Keys common to both repo and cog info.json (case sensitive)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

- ``author`` (list of strings) - list of names of authors of the cog or repo.

- ``description`` (string) - A long description of the cog or repo. For cogs, this 
  is displayed when a user executes ``[p]cog info``.

- ``install_msg`` (string) - The message that gets displayed when a cog 
  is installed or a repo is added
  
  .. tip:: You can use the ``[p]`` key in your string to use the prefix
      used for installing, and ``[botname]`` to show the bot's username.

- ``short`` (string) - A short description of the cog or repo. For cogs, this info 
  is displayed when a user executes ``[p]cog list``

Keys specific to the cog info.json (case sensitive)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

- ``end_user_data_statement`` (string) - A statement explaining what end user data the cog is storing.
  This is displayed when a user executes ``[p]cog info``. If the statement has changed since last update, user will be informed during the update.

- ``min_bot_version`` (string) - Min version number of Red in the format ``MAJOR.MINOR.MICRO``

- ``max_bot_version`` (string) - Max version number of Red in the format ``MAJOR.MINOR.MICRO``,
  if ``min_bot_version`` is newer than ``max_bot_version``, ``max_bot_version`` will be ignored

- ``min_python_version`` (list of integers) - Min version number of Python
  in the format ``[MAJOR, MINOR, PATCH]``

- ``hidden`` (bool) - Determines if a cog is visible in the cog list for a repo.

- ``disabled`` (bool) - Determines if a cog is available for install.

- ``required_cogs`` (dict mapping a cog name to repo URL) - A dict of required cogs that this cog depends on
  in the format ``{cog_name : repo_url}``.
  Downloader will not deal with this functionality but it may be useful for other cogs.

- ``requirements`` (list of strings) - list of required libraries that are
  passed to pip on cog install. ``SHARED_LIBRARIES`` do NOT go in this
  list.

- | ``optional_privileged_intents`` (dict mapping a privileged intent name to reason it's needed) - A dict of privileged intents
    that this cog needs for some of its functionality. When the bot doesn't have any of the optional privileged intents,
    the cog should still function to some degree, handling the lacking intents gracefully.
  | **Downloader will let the user install a cog**, when an optional privileged intent is missing.

  | *The key* is one of the following privileged intent names: ``message_content``, ``members``, ``presences``.
  | Privileged intents present in this dict cannot be present in the ``required_privileged_intents`` dict.
  | A cog that "needs" the ``message_content`` intent *only* for its text-based commands MUST NOT list it in this dict.

  *The value* should be a statement explaining the reason the intent specified in the key is needed.
  This statement should allow the user to understand what the intent is used for and *how* it is used
  such that they can describe it in their request for Privileged Intents sent to Discord.
  If you're aware of any specific caveats with what Discord accepts/rejects in the Privileged
  Intents application, it's worth pointing them out here. If you offer any additional materials
  that can be used when requesting the Privileged Intents such as sample answers, screenshots,
  or videos, you may link them here.

  | The ``optional_privileged_intents`` key can only be specified, when ``required_privileged_intents`` dict is present.

- ``required_privileged_intents`` (dict mapping a privileged intent name to reason it's needed) - A dict of privileged intents
  that this cog requires to function. When the bot doesn't have any of the required privileged intents, it may not work correctly
  (or outright refuse to load) and **Downloader will not allow the user to install it**.

  | *The key* is one of the following privileged intent names: ``message_content``, ``members``, ``presences``.
  | Privileged intents present in this dict cannot be present in the ``optional_privileged_intents`` dict.
  | A cog that "needs" the ``message_content`` intent *only* for its text-based commands MUST NOT list it in this dict.

  *The value* should be a statement explaining the reason the intent specified in the key is needed.
  This statement should allow the user to understand what the intent is used for and *how* it is used
  such that they can describe it in their request for Privileged Intents sent to Discord.
  If you're aware of any specific caveats with what Discord accepts/rejects in the Privileged
  Intents application, it's worth pointing them out here. If you offer any additional materials
  that can be used when requesting the Privileged Intents such as sample answers, screenshots,
  or videos, you may link them here.

  | When this is ``{}``, the cog can function without any privileged intents.
  | When this is not present (or ``None``), cog is assumed to likely require at least one of
    ``message_content`` or ``members`` intents with an unknown reason. Downloader will, however,
    allow the cog to be installed despite that since a dict has not been explicitly specified.

  .. note::

    Since the user may change intents configuration after cog is installed,
    the cog may be loaded even when some of the required privileged intents are not available.
    If the intent is truly required for the cog to function, it's recommended to check intents
    at load and raise ``CogLoadError``, if any intents you need are missing.
    You can use the `check_required_privileged_intents()` utility function to do this
    based on the data from the ``info.json`` file.

- ``tags`` (list of strings) - A list of strings that are related to the
  functionality of the cog. Used to aid in searching.

- ``type`` (string) - Optional, defaults to ``COG``. Must be either ``COG`` or
  ``SHARED_LIBRARY``. If ``SHARED_LIBRARY`` then ``hidden`` will be ``True``.

.. warning::
    Shared libraries are deprecated since version 3.2 and are marked for removal in the future.

Adding to the Index
-------------------

Repositories that are correctly configured can be added to the `public index of cogs <https://index.discord.red/>`_.

To be added to the index, make a pull request to the `Red-Index repository <https://github.com/Cog-Creators/Red-Index>`_ in the unapproved section. You can learn more about this process in the repository description.

To be added to the approved repositories, first see `guide_cog_creators`.
