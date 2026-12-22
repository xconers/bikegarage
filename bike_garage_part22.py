# === Stage 22: Взвешенный рейтинг ===
# Project: BikeGarage
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Dict, Iterable, Sequence, TypeVar, Union

T = TypeVar("T")

DEFAULT_WEIGHTS = {
    "общее состояние": 0.40,
    "скорость движения": 0.25,
    "надежность": 0.20,
    "эстетика": 0.15,
}


@dataclass(frozen=True)
class WeightedMetric:
    """Один показатель с весом в диапазоне от 0 до 1."""

    name: str
    weight: float = 0.0
    value: float = 0.0

    @property
    def normalized_weight(self) -> float:
        return self.weight

    def score(self) -> float:
        return self.value


@dataclass(frozen=True)
class BikeRating:
    """Результат рейтинга велосипеда по взвешенной сумме показателей."""

    bike_name: str
    bike_type: str
    overall_score: float
    metrics: Dict[str, WeightedMetric] = field(default_factory=dict)

    def __post_init__(self) -> None:
        object.__setattr__(self, "overall_score", self._compute())

    def _compute(self) -> float:
        total_weight = sum(m.weight for m in self.metrics.values())
        if total_weight <= 0:
            return 0.0
        weighted_sum = sum(
            m.weight * m.value for m in self.metrics.values()
        )
        return weighted_sum / total_weight


def build_metrics(
    bike_name: str,
    bike_type: str,
    metrics: Sequence[WeightedMetric],
    weights: Mapping[str, float] = DEFAULT_WEIGHTS,
) -> BikeRating:
    """Собрать рейтинг велосипеда из показателей и весов."""

    metric_map = {m.name: m for m in metrics}
    for key, weight in weights.items():
        if key in metric_map:
            metric_map[key] = WeightedMetric(
                name=key,
                weight=weight,
                value=metric_map[key].value,
            )
    return BikeRating(
        bike_name=bike_name,
        bike_type=bike_type,
        overall_score=0.0,
        metrics=metric_map,
    )


def rank_bikes(
    bikes: Iterable[BikeRating],
    descending: bool = True,
) -> list[BikeRating]:
    """Отсортировать рейтинг велосипедов по общему баллу."""

    return sorted(bikes, key=lambda b: b.overall_score, reverse=descending)
