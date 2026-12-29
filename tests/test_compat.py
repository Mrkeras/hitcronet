import asyncio
import threading
from contextvars import ContextVar

import pytest

from hitcronet import get_profile
from hitcronet._compat import to_thread
from hitcronet.client import _merge_headers


def test_to_thread_copies_context_and_forwards_arguments():
    marker = ContextVar('marker')

    def worker(value, *, suffix):
        result = marker.get() + value + suffix
        marker.set('worker')
        return threading.get_ident(), result

    async def run():
        marker.set('caller')
        thread, result = await to_thread(worker, ':', suffix='ok')
        assert thread != threading.get_ident()
        assert result == 'caller:ok'
        assert marker.get() == 'caller'
        with pytest.raises(ValueError):
            await to_thread(int, 'invalid')

    asyncio.run(run())


def test_builtin_json_returns_independent_data():
    sample = get_profile('chrome158')
    sample.clear()
    assert get_profile('chrome158')


def test_header_overrides_keep_order_and_duplicates():
    defaults = (('X-Test', 'default'), ('Accept', 'text/plain'))
    headers = [('x-test', 'first'), ('X-Test', 'second')]
    assert _merge_headers(defaults, headers) == (
        ('Accept', 'text/plain'), ('x-test', 'first'), ('X-Test', 'second'),
    )
