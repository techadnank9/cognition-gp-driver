"""Fast fallback entry: camera road-geometry planner plus the mandatory pit stop."""

from participants.cv_planner import Driver as _Planner
from participants.worker_policy import Driver as _Worker


class Drive(_Worker):
    def load(self, weights_dir=None) -> None:
        self.policy = _Planner()

    def _drive(self, observation):
        return self.policy.drive(observation)
