from typing import Optional, Union
from typing_extensions import Literal
from dataclasses import dataclass

@dataclass(frozen=True)
class _fieldRef:
    kind: Optional[Literal["id", "name"]] = None
    value: Optional[Union[str, int]] = None

    def __repr__(self):
        return f"{self.value}"