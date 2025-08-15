import subprocess
from typing import List

class IPMIManager:
    """Simple wrapper around ipmitool for IPMI operations."""

    def __init__(self, host: str, user: str, password: str):
        self.host = host
        self.user = user
        self.password = password

    def _run_ipmitool(self, args: List[str]) -> subprocess.CompletedProcess:
        cmd = [
            "ipmitool",
            "-I",
            "lanplus",
            "-H",
            self.host,
            "-U",
            self.user,
            "-P",
            self.password,
        ] + args
        return subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            check=False,
        )

    def get_power_status(self) -> str:
        result = self._run_ipmitool(["chassis", "power", "status"])
        if result.returncode == 0:
            return result.stdout.strip()
        raise RuntimeError(result.stderr.strip())

    def power_on(self) -> str:
        result = self._run_ipmitool(["chassis", "power", "on"])
        if result.returncode == 0:
            return result.stdout.strip()
        raise RuntimeError(result.stderr.strip())

    def power_off(self) -> str:
        result = self._run_ipmitool(["chassis", "power", "off"])
        if result.returncode == 0:
            return result.stdout.strip()
        raise RuntimeError(result.stderr.strip())

    def reboot(self) -> str:
        result = self._run_ipmitool(["chassis", "power", "cycle"])
        if result.returncode == 0:
            return result.stdout.strip()
        raise RuntimeError(result.stderr.strip())
