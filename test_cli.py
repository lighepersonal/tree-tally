"""Exercise the CLI against a working example."""

from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


class CommandTest(unittest.TestCase):
    def test_example(self):
        files = {'sample/a.TXT': 'text\n', 'sample/nested/b.txt': 'ok\n', 'sample/LICENSE': 'MIT\n'}
        cli = Path(__file__).resolve().with_name("cli.py")
        with tempfile.TemporaryDirectory() as directory:
            workspace = Path(directory)
            for name, content in files.items():
                path = workspace / name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(content.encode("utf-8"))
            result = subprocess.run(
                [sys.executable, str(cli), *['sample']],
                cwd=workspace,
                text=True,
                capture_output=True,
                check=False,
            )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout, '.txt 2 files 8 bytes\n(none) 1 files 4 bytes\n')


if __name__ == "__main__":
    unittest.main()
