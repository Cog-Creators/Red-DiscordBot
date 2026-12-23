from collections import namedtuple

from redbot.core import modlog

import discord
import pytest


@pytest.fixture
async def mod(config, monkeypatch, red):
    from redbot.core import Config

    with monkeypatch.context() as m:
        m.setattr(Config, "get_conf", lambda *args, **kwargs: config)

        await modlog._init(red)
        return modlog


async def test_modlog_register_casetype(mod):
    ct = {"name": "ban", "default_setting": True, "image": ":hammer:", "case_str": "Ban"}
    casetype = await mod.register_casetype(**ct)
    assert casetype is not None


class FakeDiscordHTTPException(discord.HTTPException):
    def __init__(self) -> None:
        pass


async def test_modlog_case_create(mod, ctx, monkeypatch, member_factory, empty_user):
    from datetime import datetime, timezone

    # Run casetype register test to register casetype in this test too
    await test_modlog_register_casetype(mod)

    usr = member_factory.get()
    guild = ctx.guild
    bot = ctx.bot
    case_type = "ban"
    moderator = ctx.author
    reason = "Test 12345"
    created_at = datetime.now(timezone.utc)
    # mod.create_case needs bot to have a user object. Without a connection to discord it would be none by default.
    # due to the implementation of bot.user we need to set the user as part of bot._connection
    mock_connection = namedtuple("Connection", "user")
    monkeypatch.setattr(bot, "_connection", mock_connection(empty_user))

    def fake_get_or_fetch_user(user_id: int) -> None:
        raise FakeDiscordHTTPException()

    monkeypatch.setattr(bot, "get_or_fetch_user", fake_get_or_fetch_user)
    case = await mod.create_case(bot, guild, created_at, case_type, usr, moderator, reason)
    assert case is not None
    assert case.user == usr
    assert case.action_type == case_type
    assert case.moderator == moderator
    assert case.reason == reason
    assert case.created_at == int(created_at.timestamp())


async def test_modlog_set_modlog_channel(mod, ctx):
    await mod.set_modlog_channel(ctx.guild, ctx.channel)
    assert await mod.get_modlog_channel(ctx.guild) == ctx.channel.id
