"""Compare local checkout identity without discovering or contacting repositories."""

from __future__ import annotations

import os
import re
import subprocess
from pathlib import Path
from urllib.parse import urlsplit


class IdentityError(ValueError):
    pass


def normalize_remote_url(value: str) -> tuple[str, int | None, str]:
    """Accept credential-free HTTPS and Git SSH URLs; preserve path case."""
    if not isinstance(value, str) or not value or value != value.strip() or "?" in value or "#" in value or any(ord(c) < 32 for c in value):
        raise IdentityError("Invalid repository remote identity")
    shorthand = re.fullmatch(r"git@([A-Za-z0-9.-]+):([A-Za-z0-9._/-]+)", value)
    if shorthand:
        host, path = shorthand.groups()
        if path.startswith("/"):
            raise IdentityError("Absolute SCP-style paths are not normalized as project identities")
        port = None
    else:
        try:
            url = urlsplit(value)
            if url.scheme not in ("https", "ssh") or not url.hostname or url.query or url.fragment:
                raise ValueError()
            if url.password is not None or url.username not in (None, "git"):
                raise ValueError()
            if url.scheme == "https" and url.username is not None:
                raise ValueError()
            host, port, path = url.hostname, url.port, url.path
            if not path.startswith("/") or path.startswith("//"):
                raise ValueError()
        except (ValueError, TypeError) as exc:
            raise IdentityError("Invalid or credential-bearing remote identity") from exc
        if port == (443 if url.scheme == "https" else 22):
            port = None
    path = path.lstrip("/").removesuffix(".git")
    if (not re.fullmatch(r"[A-Za-z0-9.-]+", host) or
            not re.fullmatch(r"[A-Za-z0-9._/-]+", path) or
            any(part in ("", ".", "..") for part in path.split("/"))):
        raise IdentityError("Unsupported repository remote identity")
    return host.lower(), port, path


def read_local_git(checkout: Path, *args: str) -> list[str]:
    env = {key: value for key, value in os.environ.items() if not key.startswith("GIT_")}
    env.update(GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_GLOBAL=os.devnull,
               GIT_OPTIONAL_LOCKS="0", GIT_TERMINAL_PROMPT="0")
    try:
        result = subprocess.run(["git", "-C", str(checkout), *args],
                                env=env, capture_output=True, text=True,
                                check=False, timeout=5)
    except (OSError, subprocess.TimeoutExpired, UnicodeError) as exc:
        raise IdentityError("Local Git metadata is unavailable") from exc
    if result.returncode:
        raise IdentityError("Local Git metadata is unavailable")
    return result.stdout.splitlines()


def _upstream_matches(checkout: Path, expected: tuple[str, int | None, str]) -> bool:
    """Use a single local upstream only to explain an origin mismatch."""
    try:
        urls = read_local_git(checkout, "config", "--local", "--no-includes", "--get-all", "remote.upstream.url")
        return len(urls) == 1 and normalize_remote_url(urls[0]) == expected
    except IdentityError:
        return False


def verify_checkout(checkout: Path, expected_url: str) -> None:
    expected = normalize_remote_url(expected_url)
    roots = read_local_git(checkout, "rev-parse", "--show-toplevel")
    if len(roots) != 1 or Path(roots[0]).resolve() != checkout.resolve():
        raise IdentityError("The selected directory is not the exact checkout root")
    urls = read_local_git(checkout, "config", "--local", "--no-includes", "--get-all", "remote.origin.url")
    if len(urls) == 1 and normalize_remote_url(urls[0]) == expected:
        return
    message = "The selected checkout's origin does not match the configured repository identity"
    if len(urls) == 1 and _upstream_matches(checkout, expected):
        message += (". A matching upstream suggests a possible fork. Confirm the intended "
                    "checkout explicitly. This token still requires a matching origin.")
    raise IdentityError(message)
