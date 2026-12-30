from types import SimpleNamespace

import pytest

from redbot.cogs.warnings.helpers import warning_points_add_check, warning_points_remove_check


class FakeBot:
    def __init__(self):
        self.invoked = []

    async def get_context(self, message, *, cls):
        return SimpleNamespace(message=message)

    async def invoke(self, ctx):
        self.invoked.append(ctx.message.content)


@pytest.fixture()
def warn_ctx(empty_guild):
    return SimpleNamespace(
        guild=empty_guild,
        message=SimpleNamespace(content="!warn"),
        prefix="!",
        bot=FakeBot(),
    )


@pytest.fixture()
def warn_config(config):
    config.register_guild(actions=[])
    return config


@pytest.mark.parametrize(
    "check, command_key",
    [
        (warning_points_add_check, "exceed_command"),
        (warning_points_remove_check, "drop_command"),
    ],
)
@pytest.mark.parametrize(
    "command, reason, expected",
    [
        ("{prefix}kick {user}", "breaking rules", "!kick <@1>"),
        ("{prefix}kick {user} {reason}", "breaking rules", "!kick <@1> breaking rules"),
        # braces in the reason are not placeholders
        ("{prefix}kick {user} {reason}", "used {user} {0}", "!kick <@1> used {user} {0}"),
    ],
)
async def test_action_command_placeholders(
    warn_config, warn_ctx, check, command_key, command, reason, expected
):
    action = {"action_name": "test", "points": 3, "exceed_command": None, "drop_command": None}
    action[command_key] = command
    await warn_config.guild(warn_ctx.guild).actions.set([action])
    user = SimpleNamespace(mention="<@1>")

    await check(warn_config, warn_ctx, user, 3, reason)

    assert warn_ctx.bot.invoked == [expected]
    # the message of the moderator is left alone
    assert warn_ctx.message.content == "!warn"
