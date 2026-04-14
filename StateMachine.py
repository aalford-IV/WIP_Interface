from dataclasses import dataclass, field
from enum import Enum
from typing import Callable

type Action[C] = Callable[[C], None]

@dataclass
class StateMachine[S: Enum, E: Enum, C] : 
    transitions: dict[tuple[S, E], tuple[S, Action[C]]] = field(default_factory= dict[tuple[S, E], tuple[S, Action[C]]])

    def add_transistion(self, from_state: S, event: E, to_state: S, func: Action[C]) -> None:
        self.transitions[(from_state, event)] = (to_state, func)