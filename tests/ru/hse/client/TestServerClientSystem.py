import os
import shutil
import socket
import time
from pathlib import Path
from subprocess import PIPE, STDOUT, Popen, TimeoutExpired
from uuid import uuid4

import pytest

from ru.hse.client.Client import Client


def _wait_for_server(process: Popen, port: int, log_path: Path) -> None:
    # The Java server prints this only after registering all routes.
    ready_message = f"Server is running on http://localhost:{port}"
    deadline = time.monotonic() + 12
    while process.poll() is None and time.monotonic() < deadline:
        if ready_message in log_path.read_text(encoding="utf-8", errors="replace"):
            return
        time.sleep(0.1)
    log = log_path.read_text(encoding="utf-8", errors="replace")
    raise RuntimeError(f"Java server did not become ready on port {port}:\n{log}")


class TestServerClientSystem:
    @pytest.fixture(scope="module")
    def server_for_tests(self, tmp_path_factory):
        if server_url := os.getenv("SERVER_URL"):
            yield server_url
            return

        with socket.socket() as sock:
            sock.bind(("127.0.0.1", 0))
            port = sock.getsockname()[1]

        java = shutil.which("java")
        if java is None:
            pytest.fail("The system tests require Java on PATH.")

        project_root = Path(__file__).resolve().parents[4]
        working_dir = tmp_path_factory.mktemp("java-server")
        server_dir = working_dir / "server"
        shutil.copytree(project_root / "server", server_dir)
        log_path = working_dir / "server.log"
        with log_path.open("w+", encoding="utf-8") as log:
            with Popen(
                [java, "-jar", "HomeTask04Java.jar", str(port)],
                cwd=server_dir,
                stdin=PIPE,
                stdout=log,
                stderr=STDOUT,
                text=True,
            ) as process:
                try:
                    _wait_for_server(process, port, log_path)
                    yield f"http://127.0.0.1:{port}"
                finally:
                    if process.poll() is None:
                        try:
                            process.communicate("stop\n", timeout=5)
                        except TimeoutExpired:
                            process.kill()
                            process.wait()

    @pytest.fixture
    def client(self, server_for_tests):
        return Client(server_for_tests, None)

    def test_client_register_success(self, client):
        # arrange
        suffix = uuid4().hex[:8]
        login = f"loginRegisterCorrect_{suffix}"

        # act
        account = client.register(login, "somePassword")

        # assert
        assert account is not None
        assert account.active_session is not None

        client.logout(account)

    def test_client_login_success(self, client):
        # arrange
        suffix = uuid4().hex[:8]
        login = f"loginCorrectForRelogin_{suffix}"
        account = client.register(login, "somePassword")
        client.logout(account)

        # act
        account = client.login(login, "somePassword")

        # assert
        assert account is not None
        assert account.active_session is not None

        client.logout(account)
