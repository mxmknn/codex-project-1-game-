"""Manual public CLI grammar, lazy mode dispatch, and sole process error owner."""

from __future__ import annotations

import hashlib
import io
import os
import stat
import sys
import tempfile
from dataclasses import dataclass
from importlib import resources
from pathlib import Path
from typing import BinaryIO, Sequence

from .app import BackpressureTimeoutError
from .config import (
    CandidateResourceError,
    ConfigValidationError,
    load_config_bytes,
    load_default_config,
    load_direction_bytes,
    MAX_RESOURCE_BYTES,
)
from .diagnostics import SanitizedError, encode_error, encode_summary, project_headless, project_interactive
from .headless import HeadlessLifecycleError, run_headless
from .input_trace import TRACE_MAX_BYTES, TraceError, parse_trace_bytes


HELP_BYTES = resources.files("operation_skyshield.resources").joinpath("fixtures/cli/help.txt").read_bytes()
VERSION_BYTES = b"operation-skyshield 1.0.0\n"


class CLIError(ValueError):
    def __init__(self, code: str) -> None:
        super().__init__(code)
        self.code = code


@dataclass(frozen=True, slots=True)
class ParsedArgs:
    mode: str
    config_path: str | None
    directions_path: str | None
    release_manifest_path: str | None
    gameplay_output: str | None
    diagnostic_summary: str | None
    overwrite: bool
    trace_path: str | None
    ticks: int | None
    action: str | None = None


_VALUE_OPTIONS = {
    "--config": "config_path",
    "--directions": "directions_path",
    "--release-manifest": "release_manifest_path",
    "--gameplay-output": "gameplay_output",
    "--diagnostic-summary": "diagnostic_summary",
    "--trace": "trace_path",
    "--ticks": "ticks",
}
_FLAG_OPTIONS = {"--interactive", "--headless", "--overwrite", "--help", "--version"}


def parse_args(argv: Sequence[str]) -> ParsedArgs:
    argv = list(argv)
    standalone = next((token for token in argv if token in ("--help", "--version")), None)
    if standalone is not None:
        if argv != [standalone]:
            raise CLIError("CLI_HELP_NOT_STANDALONE" if standalone == "--help" else "CLI_VERSION_NOT_STANDALONE")
        return ParsedArgs("interactive", None, None, None, None, None, False, None, None, standalone[2:])
    values: dict[str, object] = {
        "config_path": None, "directions_path": None, "release_manifest_path": None,
        "gameplay_output": None, "diagnostic_summary": None, "trace_path": None, "ticks": None,
    }
    seen: set[str] = set()
    modes: list[str] = []
    overwrite = False
    index = 0
    while index < len(argv):
        token = argv[index]
        if not token.startswith("--"):
            raise CLIError("CLI_POSITIONAL_TOKEN")
        if token not in _VALUE_OPTIONS and token not in _FLAG_OPTIONS:
            raise CLIError("CLI_UNKNOWN_OPTION")
        if token in seen:
            raise CLIError("CLI_DUPLICATE_OPTION")
        seen.add(token)
        if token in ("--interactive", "--headless"):
            modes.append(token[2:])
            index += 1
            continue
        if token == "--overwrite":
            overwrite = True
            index += 1
            continue
        field = _VALUE_OPTIONS[token]
        if index + 1 >= len(argv) or argv[index + 1].startswith("--"):
            raise CLIError("CLI_MISSING_VALUE")
        raw = argv[index + 1]
        if not raw or "\x00" in raw:
            raise CLIError("CLI_PATH_INVALID")
        if field == "ticks":
            if not raw.isascii() or not raw.isdecimal() or (len(raw) > 1 and raw.startswith("0")):
                raise CLIError("CLI_TICKS_INVALID")
            parsed_ticks = int(raw)
            if parsed_ticks > 72_000_000:
                raise CLIError("CLI_TICKS_INVALID")
            values[field] = parsed_ticks
        else:
            values[field] = raw
        index += 2
    if len(modes) > 1:
        raise CLIError("CLI_MODE_CONFLICT")
    mode = modes[0] if modes else "interactive"
    if mode == "headless":
        if values["trace_path"] is None:
            raise CLIError("CLI_HEADLESS_REQUIRES_TRACE")
        if values["ticks"] is None:
            raise CLIError("CLI_HEADLESS_REQUIRES_TICKS")
        if values["gameplay_output"] is None:
            values["gameplay_output"] = "-"
    else:
        if values["trace_path"] is not None:
            raise CLIError("CLI_INTERACTIVE_FORBIDS_TRACE")
        if values["ticks"] is not None:
            raise CLIError("CLI_INTERACTIVE_FORBIDS_TICKS")
    if values["gameplay_output"] == "-" and values["diagnostic_summary"] == "-":
        raise CLIError("CLI_OUTPUT_STDOUT_CONFLICT")
    has_file = any(value not in (None, "-") for value in (values["gameplay_output"], values["diagnostic_summary"]))
    if overwrite and not has_file:
        raise CLIError("CLI_OVERWRITE_WITHOUT_FILE")
    return ParsedArgs(mode, overwrite=overwrite, action=None, **values)  # type: ignore[arg-type]


def _regular_input(path: str, *, maximum_bytes: int = MAX_RESOURCE_BYTES) -> bytes:
    candidate = Path(path)
    if not candidate.is_file():
        raise CLIError("PATH_INPUT_NOT_REGULAR")
    with candidate.open("rb") as stream:
        if not stat.S_ISREG(os.fstat(stream.fileno()).st_mode):
            raise CLIError("PATH_INPUT_NOT_REGULAR")
        raw = stream.read(maximum_bytes + 1)
    if len(raw) > maximum_bytes:
        raise ConfigValidationError("resource exceeds size limit", code="RESOURCE_TOO_LARGE")
    return raw


def _trace_input(path: str, *, maximum_bytes: int = TRACE_MAX_BYTES) -> bytes:
    candidate = Path(path)
    if not candidate.is_file():
        raise CLIError("PATH_INPUT_NOT_REGULAR")
    _trace_size_gate(candidate, maximum_bytes=maximum_bytes)
    with candidate.open("rb") as stream:
        return stream.read(maximum_bytes + 1)


def _trace_size_gate(candidate: Path, *, maximum_bytes: int = TRACE_MAX_BYTES) -> None:
    """Reject declared oversize files with bounded peak memory and exact LF index."""

    if candidate.stat().st_size <= maximum_bytes:
        return
    remaining = maximum_bytes
    line_feeds = 0
    with candidate.open("rb") as stream:
        while remaining:
            chunk = stream.read(min(1_048_576, remaining))
            if not chunk:
                return  # The file shrank; the normal bounded read re-evaluates its bytes.
            line_feeds += chunk.count(b"\n")
            remaining -= len(chunk)
    raise TraceError("TRACE_SIZE_LIMIT", 1 + line_feeds)


def _validate_paths(parsed: ParsedArgs) -> None:
    inputs = [value for value in (parsed.config_path, parsed.directions_path, parsed.release_manifest_path, parsed.trace_path) if value]
    outputs = [value for value in (parsed.gameplay_output, parsed.diagnostic_summary) if value not in (None, "-")]
    normalized_inputs = {Path(value).resolve() for value in inputs}
    normalized_outputs = [Path(value).resolve() for value in outputs]
    if len(normalized_outputs) != len(set(normalized_outputs)) or any(value in normalized_inputs for value in normalized_outputs):
        raise CLIError("PATH_COLLISION")
    input_identities = {(item.stat().st_dev, item.stat().st_ino) for item in normalized_inputs if item.exists()}
    existing_output_identities: set[tuple[int, int]] = set()
    for raw, target in zip(outputs, normalized_outputs, strict=True):
        parent = target.parent
        if not parent.is_dir():
            raise CLIError("PATH_OUTPUT_PARENT_INVALID")
        lexical = Path(raw)
        if lexical.is_symlink() or target.exists() and not target.is_file():
            raise CLIError("PATH_OUTPUT_TYPE_INVALID")
        if target.exists():
            identity = (target.stat().st_dev, target.stat().st_ino)
            if identity in input_identities or identity in existing_output_identities:
                raise CLIError("PATH_COLLISION")
            existing_output_identities.add(identity)
        if target.exists() and not parsed.overwrite:
            raise CLIError("PATH_TARGET_EXISTS")


class OutputFailure(OSError):
    def __init__(self, code: str, stage: str) -> None:
        super().__init__(code)
        self.code = code
        self.stage = stage


class _CleanBrokenPipe(Exception):
    pass


@dataclass(slots=True)
class _StdoutGameplaySink:
    file: BinaryIO
    completed_records: int = 0

    def write(self, raw: bytes) -> int:
        try:
            written = self.file.write(raw)
        except BrokenPipeError as exc:
            if self.completed_records:
                raise _CleanBrokenPipe from exc
            raise OutputFailure("OUTPUT_BROKEN_PIPE_EMPTY", "GAMEPLAY_WRITE") from exc
        except OSError as exc:
            raise OutputFailure("OUTPUT_WRITE_FAILED", "GAMEPLAY_WRITE") from exc
        if written is not None and written != len(raw):
            raise OutputFailure("OUTPUT_WRITE_FAILED", "GAMEPLAY_WRITE")
        self.completed_records += 1
        return len(raw) if written is None else written


def _write_direct(file: BinaryIO, raw: bytes, stage: str) -> None:
    try:
        written = file.write(raw)
    except (OSError, BrokenPipeError) as exc:
        raise OutputFailure("OUTPUT_WRITE_FAILED", stage) from exc
    if written is not None and written != len(raw):
        raise OutputFailure("OUTPUT_WRITE_FAILED", stage)


@dataclass(slots=True)
class _AtomicSink:
    target: Path
    overwrite: bool
    stage: str = "GAMEPLAY_WRITE"
    file: BinaryIO | None = None
    temp: Path | None = None
    _lexical_parent: Path | None = None
    _parent_identity: tuple[int, int] | None = None

    def __post_init__(self) -> None:
        self._lexical_parent = self.target.parent
        try:
            parent_stat = self._lexical_parent.stat()
        except OSError as exc:
            raise OutputFailure("OUTPUT_OPEN_FAILED", self.stage) from exc
        self._parent_identity = (parent_stat.st_dev, parent_stat.st_ino)
        self.target = self.target.resolve(strict=False)

    def _validate_parent(self) -> None:
        assert self._lexical_parent is not None and self._parent_identity is not None
        try:
            current = self._lexical_parent.stat()
        except OSError as exc:
            raise OutputFailure("OUTPUT_REPLACE_FAILED", self.stage) from exc
        if (current.st_dev, current.st_ino) != self._parent_identity:
            raise OutputFailure("OUTPUT_REPLACE_FAILED", self.stage)

    def open(self) -> BinaryIO:
        self._validate_parent()
        try:
            descriptor, name = tempfile.mkstemp(prefix=f".{self.target.name}.", suffix=".tmp", dir=self.target.parent)
            os.chmod(name, 0o600)
            self.temp = Path(name)
            self.file = os.fdopen(descriptor, "wb")
            return self.file
        except OSError as exc:
            raise OutputFailure("OUTPUT_OPEN_FAILED", self.stage) from exc

    def write(self, raw: bytes) -> int:
        assert self.file is not None
        try:
            written = self.file.write(raw)
        except (OSError, BrokenPipeError) as exc:
            raise OutputFailure("OUTPUT_WRITE_FAILED", self.stage) from exc
        if written is not None and written != len(raw):
            raise OutputFailure("OUTPUT_WRITE_FAILED", self.stage)
        return len(raw) if written is None else written

    def commit(self) -> None:
        assert self.file is not None and self.temp is not None
        try:
            self.file.flush()
        except OSError as exc:
            self.abort()
            raise OutputFailure("OUTPUT_FLUSH_FAILED", self.stage) from exc
        try:
            os.fsync(self.file.fileno())
        except OSError as exc:
            self.abort()
            raise OutputFailure("OUTPUT_FSYNC_FAILED", self.stage) from exc
        try:
            self.file.close()
        except OSError as exc:
            self.abort()
            raise OutputFailure("OUTPUT_FLUSH_FAILED", self.stage) from exc
        try:
            self._validate_parent()
            if self.overwrite:
                os.replace(self.temp, self.target)
            else:
                os.link(self.temp, self.target)
                self.temp.unlink()
            parent_flags = os.O_RDONLY | getattr(os, "O_DIRECTORY", 0)
            parent_fd = os.open(self.target.parent, parent_flags)
            try:
                os.fsync(parent_fd)
            except OSError as exc:
                if exc.errno not in (getattr(os, "EINVAL", 22), getattr(os, "ENOTSUP", 45)):
                    raise
            finally:
                os.close(parent_fd)
        except OutputFailure:
            self.abort()
            raise
        except OSError as exc:
            self.abort()
            raise OutputFailure("OUTPUT_REPLACE_FAILED", self.stage) from exc
        self.temp = None

    def abort(self) -> None:
        if self.file is not None and not self.file.closed:
            try:
                self.file.close()
            except OSError:
                pass
        if self.temp is not None:
            try:
                self.temp.unlink()
            except FileNotFoundError:
                pass
            self.temp = None


def _write_error(stderr: BinaryIO, code: str, exception_class: str, stage: str, record_index: int | None = None, tick: int | None = None) -> None:
    try:
        stderr.write(encode_error(SanitizedError(code, exception_class, record_index, stage, tick)))
    except Exception:
        pass


def main(argv: Sequence[str] | None = None, *, stdout: BinaryIO | None = None, stderr: BinaryIO | None = None) -> int:
    output = stdout if stdout is not None else sys.stdout.buffer
    errors = stderr if stderr is not None else sys.stderr.buffer
    try:
        parsed = parse_args(sys.argv[1:] if argv is None else argv)
        if parsed.action == "help":
            output.write(HELP_BYTES)
            return 0
        if parsed.action == "version":
            output.write(VERSION_BYTES)
            return 0
        _validate_paths(parsed)
        config = load_config_bytes(_regular_input(parsed.config_path)) if parsed.config_path else load_default_config()
        if parsed.directions_path:
            load_direction_bytes(_regular_input(parsed.directions_path))
        if parsed.release_manifest_path:
            _regular_input(parsed.release_manifest_path)
        if parsed.mode == "interactive":
            from .app import run_app
            interactive_atomic: _AtomicSink | None = None
            interactive_sink: _AtomicSink | _StdoutGameplaySink | None = None
            if parsed.gameplay_output == "-":
                interactive_sink = _StdoutGameplaySink(output)
            elif parsed.gameplay_output is not None:
                interactive_atomic = _AtomicSink(Path(parsed.gameplay_output), parsed.overwrite, "GAMEPLAY_WRITE")
                interactive_atomic.open()
                interactive_sink = interactive_atomic
            try:
                app_result = run_app(config, event_sink=interactive_sink.write if interactive_sink is not None else None)
                if interactive_atomic is not None:
                    interactive_atomic.commit()
            except Exception:
                if interactive_atomic is not None:
                    interactive_atomic.abort()
                raise
            if parsed.diagnostic_summary:
                summary = encode_summary(project_interactive(app_result, config=config))
                if parsed.diagnostic_summary == "-":
                    _write_direct(output, summary, "DIAGNOSTIC_WRITE")
                else:
                    diagnostic = _AtomicSink(Path(parsed.diagnostic_summary), parsed.overwrite, "DIAGNOSTIC_WRITE")
                    diagnostic.open()
                    try:
                        diagnostic.write(summary)
                        diagnostic.commit()
                    except Exception:
                        diagnostic.abort()
                        raise
            return app_result.status

        assert parsed.trace_path is not None and parsed.ticks is not None
        trace_raw = _trace_input(parsed.trace_path, maximum_bytes=TRACE_MAX_BYTES)
        trace = parse_trace_bytes(trace_raw, ticks=parsed.ticks, maximum_bytes=TRACE_MAX_BYTES)
        atomic: _AtomicSink | None = None
        gameplay_sink: BinaryIO | _AtomicSink | _StdoutGameplaySink
        if parsed.gameplay_output == "-":
            gameplay_sink = _StdoutGameplaySink(output)
        else:
            assert parsed.gameplay_output is not None
            atomic = _AtomicSink(Path(parsed.gameplay_output), parsed.overwrite, "GAMEPLAY_WRITE")
            atomic.open()
            gameplay_sink = atomic
        try:
            result = run_headless(trace, ticks=parsed.ticks, config=config, sink=gameplay_sink)
            if atomic is not None:
                atomic.commit()
        except Exception:
            if atomic is not None:
                atomic.abort()
            raise
        if parsed.diagnostic_summary:
            summary = encode_summary(project_headless(result, config=config, trace_digest=hashlib.sha256(trace_raw).hexdigest()))
            if parsed.diagnostic_summary == "-":
                _write_direct(output, summary, "DIAGNOSTIC_WRITE")
            else:
                diagnostic = _AtomicSink(Path(parsed.diagnostic_summary), parsed.overwrite, "DIAGNOSTIC_WRITE")
                diagnostic.open()
                try:
                    diagnostic.write(summary)
                    diagnostic.commit()
                except Exception:
                    diagnostic.abort()
                    raise
        return 0
    except CLIError as exc:
        stage = "PATH_VALIDATE" if exc.code.startswith("PATH_") else "CLI_PARSE"
        _write_error(errors, exc.code, "CLI_ERROR", stage)
        return 2
    except TraceError as exc:
        _write_error(errors, exc.code, "TRACE_ERROR", "TRACE_VALIDATE", exc.record_index)
        return 2
    except HeadlessLifecycleError as exc:
        _write_error(errors, exc.code, "LIFECYCLE_ERROR", "SIMULATE", exc.record_index, exc.tick)
        return 2
    except ConfigValidationError as exc:
        _write_error(errors, exc.code, "CONFIG_ERROR", "RESOURCE_VALIDATE")
        return 2
    except CandidateResourceError:
        _write_error(errors, "RESOURCE_DIGEST_MISMATCH", "CANDIDATE_ERROR", "RESOURCE_VALIDATE")
        return 3
    except _CleanBrokenPipe:
        return 0
    except BackpressureTimeoutError:
        _write_error(errors, "OUTPUT_BACKPRESSURE_TIMEOUT", "OUTPUT_ERROR", "GAMEPLAY_WRITE")
        return 4
    except OutputFailure as exc:
        _write_error(errors, exc.code, "OUTPUT_ERROR", exc.stage)
        return 4
    except OSError:
        _write_error(errors, "OUTPUT_WRITE_FAILED", "OUTPUT_ERROR", "GAMEPLAY_WRITE")
        return 4
    except Exception:
        _write_error(errors, "INTERNAL_UNEXPECTED", "INTERNAL_ERROR", "FINALIZE")
        return 1
