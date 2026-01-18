from dataclasses import field, dataclass
from typing import Any, Tuple, TypeVar
import abc

from ._field import _fieldRef
from ..visitors._visitor import Visitor

V = TypeVar("V", Visitor)


@dataclass(frozen=True)
class Expr(abc.ABC):
    @abc.abstractmethod
    def accept(self, visitor: V) -> None:
        pass


@dataclass(frozen=True)
class And(Expr):
    items: Tuple[Expr, ...] = field(default_factory=tuple)

    def accept(self, visitor: V) -> None:
        visitor.visit_and(self)


@dataclass(frozen=True)
class Or(Expr):
    items: Tuple[Expr, ...] = field(default_factory=tuple)

    def accept(self, visitor: V) -> None:
        visitor.visit_or(self)


@dataclass(frozen=True)
class Neq(Expr):
    field: _fieldRef
    value: Any

    def accept(self, visitor: V) -> None:
        visitor.visit_neq(self)


@dataclass(frozen=True)
class Eq(Expr):
    field: _fieldRef
    value: Any

    def accept(self, visitor: V) -> None:
        visitor.visit_eq(self)


@dataclass(frozen=True)
class In(Expr):
    field: _fieldRef
    values: Tuple[Any, ...] = field(default_factory=tuple)

    def accept(self, visitor: V) -> None:
        visitor.visit_in(self)


@dataclass(frozen=True)
class NotIn(Expr):
    field: _fieldRef
    values: Tuple[Any, ...] = field(default_factory=tuple)

    def accept(self, visitor: V) -> None:
        visitor.visit_not_in(self)


@dataclass(frozen=True)
class Gt(Expr):
    field: _fieldRef
    value: Any

    def accept(self, visitor: V) -> None:
        visitor.visit_gt(self)


@dataclass(frozen=True)
class Lt(Expr):
    field: _fieldRef
    value: Any

    def accept(self, visitor: V) -> None:
        visitor.visit_lt(self)


@dataclass(frozen=True)
class Like(Expr):
    field: _fieldRef
    pattern: str

    def accept(self, visitor: V) -> None:
        visitor.visit_like(self)


@dataclass(frozen=True)
class IsNull(Expr):
    field: _fieldRef

    def accept(self, visitor: V) -> None:
        visitor.visit_is_null(self)
