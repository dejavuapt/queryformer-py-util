from __future__ import annotations
from typing import TypeVar
import abc

T = TypeVar("T")


class Visitor(abc.ABC):
    @abc.abstractmethod
    def visit_eq(self, el: T) -> None: ...

    @abc.abstractmethod
    def visit_neq(self, el: T) -> None: ...

    @abc.abstractmethod
    def visit_in(self, el: T) -> None: ...

    @abc.abstractmethod
    def visit_not_in(self, el: T) -> None: ...

    @abc.abstractmethod
    def visit_is_null(self, el: T) -> None: ...

    @abc.abstractmethod
    def visit_gt(self, el: T) -> None: ...

    @abc.abstractmethod
    def visit_lt(self, el: T) -> None: ...

    @abc.abstractmethod
    def visit_like(self, el: T) -> None: ...

    @abc.abstractmethod
    def visit_and(self, el: T) -> None: ...

    @abc.abstractmethod
    def visit_or(self, el: T) -> None: ...
