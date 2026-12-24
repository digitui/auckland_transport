"""When live data may be requested.

Pure helpers with no Home Assistant imports. A window is written ``HH:MM-HH:MM``
in local time. The end is exclusive, and a window whose end is earlier than its
start runs past midnight and belongs to the day it started on.
"""

from __future__ import annotations

import re
from collections.abc import Iterable
from dataclasses import dataclass
from datetime import datetime, time

WEEKDAYS = ("mon", "tue", "wed", "thu", "fri", "sat", "sun")

_WINDOW_RE = re.compile(
    r"^\s*(\d{1,2}):(\d{2})\s*(?:-|\u2013|to)\s*(\d{1,2}):(\d{2})\s*$", re.IGNORECASE
)


@dataclass(frozen=True, slots=True)
class Window:
    """One daily period during which live data is requested."""

    start: time
    end: time

    @classmethod
    def parse(cls, text: str) -> Window:
        """Parse ``HH:MM-HH:MM``, raising ValueError when it is not valid."""
        match = _WINDOW_RE.match(text)
        if match is None:
            raise ValueError(f"Invalid time window: {text!r}")
        hour1, minute1, hour2, minute2 = (int(part) for part in match.groups())
        # 24:00 is a natural way to write "until midnight".
        if (hour2, minute2) == (24, 0):
            hour2 = 0
        window = cls(time(hour1, minute1), time(hour2, minute2))
        if window.start == window.end:
            raise ValueError(f"Empty time window: {text!r}")
        return window

    def __str__(self) -> str:
        """Return the normalised ``HH:MM-HH:MM`` form."""
        return f"{self.start:%H:%M}-{self.end:%H:%M}"


@dataclass(frozen=True, slots=True)
class PollingSchedule:
    """The windows and weekdays chosen for one stop."""

    windows: tuple[Window, ...] = ()
    days: frozenset[str] = frozenset(WEEKDAYS)

    @classmethod
    def from_options(
        cls, windows: Iterable[str] | None, days: Iterable[str] | None
    ) -> PollingSchedule:
        """Build a schedule; no windows means all day, no days means every day."""
        return cls(
            tuple(Window.parse(item) for item in windows or ()),
            frozenset(days or WEEKDAYS),
        )

    def is_active(self, now: datetime) -> bool:
        """Return True when live data may be requested at local time ``now``."""
        today = WEEKDAYS[now.weekday()] in self.days
        if not self.windows:
            return today
        yesterday = WEEKDAYS[now.weekday() - 1] in self.days
        clock = now.time()
        for window in self.windows:
            if window.start < window.end:
                if today and window.start <= clock < window.end:
                    return True
            elif (today and clock >= window.start) or (yesterday and clock < window.end):
                return True
        return False
