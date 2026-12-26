from types import SimpleNamespace
from unittest.mock import AsyncMock, Mock

import discord
import pytest

from redbot.cogs.warnings import warnings as warnings_module
from redbot.core import Config, commands


@pytest.fixture()
def cog(config, monkeypatch):
    monkeypatch.setattr(Config, "get_conf", lambda *args, **kwargs: config)
    monkeypatch.setattr(warnings_module.modlog, "create_case", AsyncMock())
    return warnings_module.Warnings(SimpleNamespace(get_channel=lambda channel_id: None))


@pytest.fixture()
def warn_ctx():
    """Context whose bot records the commands that the actions run."""

    def member(member_id, top_role):
        attrs = {"id": member_id, "mention": f"<@{member_id}>", "guild": guild, "bot": False}
        return Mock(spec=discord.Member, top_role=top_role, **attrs)

    async def get_context(message, *, cls=commands.Context):
        commands_run.append(message.content)

    guild = SimpleNamespace(id=1, owner=None)
    commands_run = []
    return SimpleNamespace(
        author=member(2, top_role=2),
        target=member(3, top_role=1),
        guild=guild,
        channel=SimpleNamespace(id=4),
        message=SimpleNamespace(id=5, author=None, content="", created_at=None),
        prefix="!",
        clean_prefix="!",
        bot=SimpleNamespace(get_context=get_context, invoke=AsyncMock()),
        send=AsyncMock(),
        tick=AsyncMock(),
        commands_run=commands_run,
    )


async def add_action(cog, guild, **action_commands):
    await cog.config.guild(guild).toggle_dm.set(False)
    await cog.config.guild(guild).toggle_channel.set(False)
    await cog.config.guild(guild).allow_custom_reasons.set(True)
    await cog.config.guild(guild).actions.set(
        [{"action_name": "test", "points": 1, "drop_command": None, **action_commands}]
    )


@pytest.mark.parametrize(
    "command,expected",
    (
        ("{prefix}say {user} confined for: {reason}", "!say <@3> confined for: spam {user}"),
        ("{prefix}mute {user}", "!mute <@3>"),
    ),
)
async def test_action_gets_reason_of_warning(cog, warn_ctx, command, expected):
    await add_action(cog, warn_ctx.guild, exceed_command=command)

    await cog.warn.callback(cog, warn_ctx, warn_ctx.target, 1, reason="spam {user}")

    assert warn_ctx.commands_run == [expected]


async def test_action_gets_description_of_registered_reason(cog, warn_ctx):
    await add_action(cog, warn_ctx.guild, exceed_command="{prefix}say {reason}")
    await cog.config.guild(warn_ctx.guild).reasons.set(
        {"spam": {"points": 1, "description": "Sending the same message again and again"}}
    )

    await cog.warn.callback(cog, warn_ctx, warn_ctx.target, 1, reason="Spam")

    assert warn_ctx.commands_run == ["!say Sending the same message again and again"]


@pytest.mark.parametrize(
    "reason,expected", (("appealed", "!unmute <@3> appealed"), (None, "!unmute <@3> "))
)
async def test_lifted_action_gets_reason_of_unwarn(cog, warn_ctx, reason, expected):
    await add_action(
        cog,
        warn_ctx.guild,
        exceed_command=None,
        drop_command="{prefix}unmute {user} {reason}",
    )
    await cog.warn.callback(cog, warn_ctx, warn_ctx.target, 1, reason="spam")

    await cog.unwarn.callback(cog, warn_ctx, warn_ctx.target, "5", reason=reason)

    assert warn_ctx.commands_run == [expected]
