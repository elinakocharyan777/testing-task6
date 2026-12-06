# Vulture scans src on its own, so it cannot see callers outside that directory.
from ru.hse.IAuthorizationSource import IAuthorizationSource
from ru.hse.client.Client import Client

Client  # Entry point instantiated by the test suites and client code.
Client.get_account_manager  # Test-facing accessor documented on the method.
IAuthorizationSource.ping  # Part of the public interface implemented by ApiClient.
