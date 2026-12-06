"""Landlock bootstrap regressions using mocked OS calls, without installing a sandbox; and the
execute right in a forked child that does install one."""
from contextlib import ExitStack
import ctypes
import os
from pathlib import Path
import sys
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import Mock, call, patch

from proofreader_evolve.harness import model_sandbox

LOADER = '/lib64/ld-linux-x86-64.so.2'  # the program loader an x86_64 interpreter names


class LandlockBootstrapTests(unittest.TestCase):
    def setUp(self):
        self.stack = self.enterContext(ExitStack())
        self.root = Path(self.enterContext(tempfile.TemporaryDirectory())).resolve()
        self.stack.enter_context(patch.object(model_sandbox.sys, 'platform', 'linux'))
        self.machine = self.stack.enter_context(
            patch.object(model_sandbox.platform, 'machine', return_value='x86_64'))
        # Reproduce the failing Python build without modifying the real os module.
        self.os = SimpleNamespace(open=Mock(return_value=102), close=Mock(), O_CLOEXEC=0o2000000)
        self.stack.enter_context(patch.object(model_sandbox, 'os', self.os))
        self.libc = Mock()
        self.libc.prctl.return_value = 0
        self.cdll = self.stack.enter_context(
            patch.object(model_sandbox.ctypes, 'CDLL', return_value=self.libc))

    def test_missing_o_path_uses_linux_flags_and_enforces_landlock(self):
        for architecture in ('x86_64', 'aarch64'):
            with self.subTest(architecture=architecture):
                self.machine.return_value = architecture
                self.os.open.reset_mock()
                self.os.close.reset_mock()
                self.libc.reset_mock()
                # ABI probe, ruleset creation, path rule, enforcement.
                self.libc.syscall.side_effect = [3, 101, 0, 0]
                model_sandbox.restrict_filesystem([self.root], [])
                self.os.open.assert_called_once_with(self.root, 0o12000000)
                self.assertEqual([c.args[0] for c in self.libc.syscall.call_args_list],
                                 [444, 444, 445, 446])
                self.libc.prctl.assert_called_once_with(38, 1, 0, 0, 0)
                self.assertEqual(self.os.close.call_args_list, [call(102), call(101)])

    def test_missing_close_on_exec_also_preserves_linux_flags(self):
        del self.os.O_CLOEXEC
        self.libc.syscall.side_effect = [3, 101, 0, 0]
        model_sandbox.restrict_filesystem([self.root], [])
        self.os.open.assert_called_once_with(self.root, 0o12000000)

    def test_native_flags_are_used_when_available(self):
        self.os.O_PATH = 0o10000000
        self.libc.syscall.side_effect = [3, 101, 0, 0]
        model_sandbox.restrict_filesystem([self.root], [])
        self.os.open.assert_called_once_with(self.root, self.os.O_PATH | self.os.O_CLOEXEC)

    def test_unsupported_platform_never_uses_linux_fallback(self):
        self.machine.return_value = 'unsupported'
        with self.assertRaisesRegex(RuntimeError, 'require Linux'):
            model_sandbox.restrict_filesystem([self.root], [])
        self.cdll.assert_not_called()
        self.os.open.assert_not_called()

    def test_unavailable_landlock_still_fails_closed(self):
        for abi in (-1, 2):
            with self.subTest(abi=abi):
                self.libc.syscall.side_effect = [abi]
                with self.assertRaisesRegex(RuntimeError, 'isolation unavailable'):
                    model_sandbox.restrict_filesystem([self.root], [])
                self.os.open.assert_not_called()

    def test_enforcement_failure_propagates_and_closes_descriptors(self):
        self.libc.syscall.side_effect = [3, 101, 0, -1]
        with self.assertRaisesRegex(OSError, 'Landlock enforcement failed'):
            model_sandbox.restrict_filesystem([self.root], [])
        self.assertEqual(self.os.close.call_args_list, [call(102), call(101)])

    def allowed(self):
        """The access mask of every path rule handed to the kernel."""
        return [c.args[3]._obj.allowed_access for c in self.libc.syscall.call_args_list if c.args[0] == 445]

    def test_only_execute_paths_carry_the_execute_right(self):
        program = self.root / 'program'
        program.write_text('')
        self.libc.syscall.side_effect = [3, 101, 0, 0, 0]
        model_sandbox.restrict_filesystem([self.root], [self.root])
        self.assertEqual([mask & 1 for mask in self.allowed()], [0, 0])
        self.libc.reset_mock()
        self.libc.syscall.side_effect = [3, 101, 0, 0, 0]
        model_sandbox.restrict_filesystem([self.root], [], execute_paths=[program])
        self.assertEqual(self.allowed(), [(1 << 2) | (1 << 3), (1 << 0) | (1 << 2)])


class ExecuteRightTests(unittest.TestCase):
    """The execute right in a forked child under the real boundary (needs Landlock)."""

    def outcome(self, execute_paths):
        """0 when the child could start this interpreter again, 13 when that was refused."""
        program = os.path.realpath(sys.executable)
        pid = os.fork()
        if pid == 0:
            code = 4
            try:
                model_sandbox.restrict_filesystem([*model_sandbox.runtime_paths(), sys.prefix], [],
                                                  execute_paths=execute_paths)
                os.execv(program, [program, '-I', '-c', 'pass'])
            except PermissionError:
                code = 13
            finally:
                os._exit(code)
        return os.waitstatus_to_exitcode(os.waitpid(pid, 0)[1])

    def test_a_program_starts_only_when_it_is_named(self):
        if sys.platform != 'linux' or ctypes.CDLL(None).syscall(444, 0, 0, 1) < 3:
            self.skipTest('no Landlock on this machine')
        program = os.path.realpath(sys.executable)
        self.assertEqual(self.outcome(()), 13)
        self.assertEqual(self.outcome([LOADER]), 13)
        self.assertEqual(self.outcome([program, LOADER]), 0)
