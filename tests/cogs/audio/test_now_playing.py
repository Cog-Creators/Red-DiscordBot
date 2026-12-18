import asyncio
from types import SimpleNamespace
from unittest.mock import AsyncMock, MagicMock

from redbot.cogs.audio.core.commands.controller import PlayerControllerCommands
from redbot.cogs.audio.core.utilities.menus.now_playing import NowPlayingView


EMOJI = {
    "prev": "\N{BLACK LEFT-POINTING DOUBLE TRIANGLE WITH VERTICAL BAR}\N{VARIATION SELECTOR-16}",
    "stop": "\N{BLACK SQUARE FOR STOP}\N{VARIATION SELECTOR-16}",
    "pause": "\N{BLACK RIGHT-POINTING TRIANGLE WITH DOUBLE VERTICAL BAR}\N{VARIATION SELECTOR-16}",
    "next": "\N{BLACK RIGHT-POINTING DOUBLE TRIANGLE WITH VERTICAL BAR}\N{VARIATION SELECTOR-16}",
    "close": "\N{CROSS MARK}",
}


def _make_view():
    ctx = MagicMock()
    ctx.invoke = AsyncMock()
    cog = MagicMock()
    view = NowPlayingView(ctx=ctx, cog=cog, has_queue=True)
    view.message = MagicMock()
    view.message.edit = AsyncMock()
    view.message.delete = AsyncMock()
    return view, ctx, cog


def _make_interaction():
    interaction = MagicMock()
    interaction.response.defer = AsyncMock()
    return interaction


async def test_now_playing_buttons_can_be_used_multiple_times():
    view, ctx, cog = _make_view()

    await view.button_pause.callback(_make_interaction())
    await view.button_pause.callback(_make_interaction())
    await view.button_next.callback(_make_interaction())
    await view.button_prev.callback(_make_interaction())

    assert not view.is_finished()
    view.message.edit.assert_not_awaited()
    assert [c.args[0] for c in ctx.invoke.await_args_list] == [
        cog.command_pause,
        cog.command_pause,
        cog.command_skip,
        cog.command_prev,
    ]
    view.stop()


async def test_now_playing_stop_button_ends_the_controls():
    view, ctx, cog = _make_view()

    await view.button_pause.callback(_make_interaction())
    await view.button_stop.callback(_make_interaction())

    assert view.is_finished()
    view.message.edit.assert_awaited_once_with(view=None)
    assert [c.args[0] for c in ctx.invoke.await_args_list] == [
        cog.command_pause,
        cog.command_stop,
    ]


class _FakeBot:
    """Stands in for ``Red.wait_for()`` with reaction events that the test dispatches."""

    def __init__(self):
        self.listeners = []

    async def wait_for(self, event, *, check):
        future = asyncio.get_running_loop().create_future()
        listener = (event, check, future)
        self.listeners.append(listener)
        try:
            return await future
        finally:
            self.listeners.remove(listener)

    async def dispatch(self, event, reaction, user):
        for _ in range(100):
            await asyncio.sleep(0)
            if any(e == event for e, _, f in self.listeners if not f.done()):
                break
        else:
            raise AssertionError(f"nothing is waiting for {event}")
        for e, check, future in list(self.listeners):
            if e == event and not future.done() and check(reaction, user):
                future.set_result((reaction, user))
        # let the controls handle the event before the next one is dispatched
        for _ in range(20):
            await asyncio.sleep(0)


def _make_reaction_context():
    bot = _FakeBot()
    cog = SimpleNamespace(
        bot=bot,
        _clear_react=AsyncMock(),
        command_prev=object(),
        command_pause=object(),
        command_skip=object(),
        command_stop=object(),
    )
    author = SimpleNamespace(id=1)
    ctx = SimpleNamespace(author=author, invoke=AsyncMock())
    message = SimpleNamespace(id=2, _state=SimpleNamespace(self_id=3), delete=AsyncMock())
    return bot, cog, ctx, message, author


def _reaction(name, message):
    return SimpleNamespace(emoji=EMOJI[name], message=message)


async def test_now_playing_reactions_can_be_used_multiple_times():
    bot, cog, ctx, message, author = _make_reaction_context()
    adding_reactions = MagicMock()
    controls = asyncio.create_task(
        PlayerControllerCommands._handle_now_reactions(
            cog, ctx, message, EMOJI, tuple(EMOJI.values()), adding_reactions
        )
    )

    await bot.dispatch("reaction_add", _reaction("pause", message), author)
    # removing a reaction counts as using it again
    await bot.dispatch("reaction_remove", _reaction("pause", message), author)
    await bot.dispatch("reaction_add", _reaction("next", message), author)
    await bot.dispatch("reaction_add", _reaction("prev", message), author)
    # reactions from other users are ignored
    await bot.dispatch("reaction_add", _reaction("next", message), SimpleNamespace(id=4))
    await asyncio.sleep(0)

    assert not controls.done()
    cog._clear_react.assert_not_awaited()
    adding_reactions.cancel.assert_not_called()
    assert [c.args[0] for c in ctx.invoke.await_args_list] == [
        cog.command_pause,
        cog.command_pause,
        cog.command_skip,
        cog.command_prev,
    ]

    await bot.dispatch("reaction_add", _reaction("close", message), author)
    await asyncio.wait_for(controls, timeout=5)
    message.delete.assert_awaited_once()
    adding_reactions.cancel.assert_called_once()
    await asyncio.sleep(0)
    assert not bot.listeners


async def test_now_playing_stop_reaction_ends_the_controls():
    bot, cog, ctx, message, author = _make_reaction_context()
    controls = asyncio.create_task(
        PlayerControllerCommands._handle_now_reactions(
            cog, ctx, message, EMOJI, tuple(EMOJI.values()), None
        )
    )

    await bot.dispatch("reaction_add", _reaction("pause", message), author)
    await bot.dispatch("reaction_add", _reaction("stop", message), author)
    await asyncio.wait_for(controls, timeout=5)

    cog._clear_react.assert_awaited_once_with(message, EMOJI)
    assert [c.args[0] for c in ctx.invoke.await_args_list] == [
        cog.command_pause,
        cog.command_stop,
    ]
    message.delete.assert_not_awaited()
    await asyncio.sleep(0)
    assert not bot.listeners
