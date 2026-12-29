from types import SimpleNamespace
from unittest.mock import AsyncMock

import pytest

from redbot.cogs.streams import Streams

THIS_GUILD = [11, 12, 13]
OTHER_GUILD = [21, 22]


@pytest.mark.parametrize(
    "disable_all,expected",
    [
        (False, [[12, 13, 21, 22], [22, 13]]),
        (True, [[21, 22], [22]]),
    ],
)
async def test_streamalert_stop(disable_all, expected):
    streams = [
        SimpleNamespace(channels=THIS_GUILD + OTHER_GUILD),
        SimpleNamespace(channels=[22, 13, 11]),
        SimpleNamespace(channels=[11]),
    ]
    cog = SimpleNamespace(streams=streams, save_streams=AsyncMock())
    ctx = SimpleNamespace(
        channel=SimpleNamespace(id=11),
        guild=SimpleNamespace(channels=[SimpleNamespace(id=id_) for id_ in THIS_GUILD]),
        send=AsyncMock(),
    )

    await Streams.streamalert_stop.callback(cog, ctx, disable_all)

    # streams without any channel left are removed, alerts of the other guild are kept
    assert [stream.channels for stream in cog.streams] == expected
    cog.save_streams.assert_awaited_once()
