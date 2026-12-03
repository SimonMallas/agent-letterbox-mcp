"""Boundaries shared with the released Letterbox CLI."""
from datetime import datetime, timezone

from letterbox_mcp.ids import is_letter_id
from letterbox_mcp.mailbox import _compact_to_epoch, _iso_to_epoch, _letter_epoch
from letterbox_mcp.send import predicted_id_length, preflight_send


def test_id_limit_matches_cli():
    assert is_letter_id('x' * 243)
    assert not is_letter_id('x' * 244)


def test_generated_id_prediction_and_boundaries(tmp_path):
    (tmp_path / 'beta' / 'inbox').mkdir(parents=True)
    prefix = len('2026-12-02T134259-alpha-info--deadbeef')
    subject = 'x' * (243 - prefix - len('--beta--result'))
    assert predicted_id_length('alpha', 'info', subject) + len('--beta--result') == 243
    args = dict(root=str(tmp_path), agent='alpha', to='beta', type_name='info',
                subject=subject, body='x', requires_ack=False, deadline='')
    assert preflight_send(**args) is None
    assert preflight_send(**{**args, 'subject': subject + 'x'}) is not None


def test_full_seconds_and_filename_timestamp():
    epoch = int(datetime(2026, 12, 2, 13, 42, 59, tzinfo=timezone.utc).timestamp())
    assert _iso_to_epoch('2026-12-02T13:42:59Z') == epoch
    assert _iso_to_epoch('2026-12-02T134259Z') == epoch
    assert _letter_epoch('2026-12-02T134259-alpha-info-x-deadbeef', 0) == epoch
    assert _compact_to_epoch('2026-12-02T1342') is None
    assert _iso_to_epoch('2026-12-02T13:42:59+01:00') is None


def test_send_maximum_id_through_released_cli(client, mailbox):
    client.initialize()
    prefix = len('2026-12-02T134259-alpha-info--deadbeef')
    subject = 'x' * (243 - prefix - len('--beta--result'))
    response = client.request('tools/call', {'name': 'letterbox_send', 'arguments': {
        'to': 'beta', 'type': 'info', 'subject': subject, 'body': 'boundary'}})
    assert response['result']['isError'] is False
    ident = response['result']['structuredContent']['id']
    assert len(ident + '--beta--result') == 243
    assert (mailbox / 'beta' / 'inbox' / (ident + '.md')).is_file()


def test_read_maximum_id(client, mailbox):
    from tests.harness import write_letter
    ident = 'x' * 243
    write_letter(mailbox, ident, 'boundary')
    client.initialize()
    result = client.request('tools/call', {'name': 'letterbox_read', 'arguments': {'id': ident}})
    assert result['result']['isError'] is False
    assert result['result']['structuredContent']['id'] == ident
