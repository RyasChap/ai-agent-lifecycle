"""Python loads this by itself in every test run, so the size of a team doesn't depend on whose computer runs the tests."""
import os

CORES, GB = int(os.environ.get("TEST_CORES", 8)), int(os.environ.get("TEST_GB", 16))
real = os.sysconf if hasattr(os, "sysconf") else None
os.cpu_count = lambda: CORES
os.sysconf = lambda name: {"SC_PAGE_SIZE": 4096, "SC_PHYS_PAGES": GB * 2 ** 30 // 4096}[name] if name in ("SC_PAGE_SIZE", "SC_PHYS_PAGES") or not real else real(name)
