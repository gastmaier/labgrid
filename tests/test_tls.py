import grpc
from labgrid.remote.common import load_tls_channel_credentials, _SSL_SYSTEM


def test_load_tls_none_returns_none():
    assert load_tls_channel_credentials(None) is None


def test_load_tls_system_returns_credentials():
    assert isinstance(load_tls_channel_credentials(_SSL_SYSTEM), grpc.ChannelCredentials)


def test_load_tls_explicit_path_returns_credentials(tmp_path):
    ca = tmp_path / "ca.crt"
    ca.write_bytes(b"dummy")
    assert isinstance(load_tls_channel_credentials(str(ca)), grpc.ChannelCredentials)
