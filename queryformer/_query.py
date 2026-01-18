from functools import singledispatch
import inspect
from typing import Any, Iterable, Union, Dict, Callable, Optional


from .schemas._expressions import (
    Expr,
    And,
    Or,
    Eq,
    In,
    NotIn,
    Gt,
    Lt,
    Like,
    IsNull,
    Neq,
)
from .schemas._field import _fieldRef


def and_(*exprs: Expr) -> And:
    if exprs:
        return And(tuple(exprs))

    raise ValueError("and_ requires at least one expr")


def or_(*exprs: Expr) -> Or:
    if exprs:
        return Or(tuple(exprs))
    raise ValueError("or_ requires at least one expr")


class _field:
    ref: _fieldRef

    _BLOCKED_TYPES_FOR_SINGLE = (list, tuple, set, dict)

    def __init__(self, field):
        self.ref = field

    _COMPARISONS: Dict[str, str] = {
        "=": "eq",
        "IN": "in_",
        "NOT IN": "not_in_",
        ">": "gt",
        "<": "lt",
        "LIKE": "like",
        "!=": "not_eq",
        "IS NULL": "is_null",
    }

    _LOGICAL: Dict[str, Callable[[Any], Expr]] = {"AND": and_, "OR": or_}

    def eq(self, value: Any) -> Eq:
        if isinstance(value, self._BLOCKED_TYPES_FOR_SINGLE):
            raise ValueError("the operator eq expected a single value")
        return Eq(self.ref, value)

    def not_eq(self, value: Any) -> Neq:
        if isinstance(value, self._BLOCKED_TYPES_FOR_SINGLE):
            raise ValueError("the operator not_eq expected a single value")

        return Neq(self.ref, value)

    def in_(self, values: Iterable[Any]) -> Union[In, Eq]:
        v = values
        if not isinstance(values, Iterable):
            v = [v]

        if len(v) == 1:
            return Eq(self.ref, v[0])
        return In(self.ref, v)

    def not_in_(self, values: Iterable[Any]) -> Union[NotIn, Neq]:
        v = values
        if not isinstance(values, Iterable):
            v = [v]

        if len(v) == 1:
            return Neq(self.ref, v[0])
        return NotIn(self.ref, v)

    def is_null(self) -> IsNull:
        return IsNull(self.ref)

    def gt(self, value: Any) -> Gt:
        if isinstance(value, self._BLOCKED_TYPES_FOR_SINGLE):
            raise ValueError("the operator gt expected a single value")

        return Gt(self.ref, value)

    def lt(self, value: Any) -> Lt:
        if isinstance(value, self._BLOCKED_TYPES_FOR_SINGLE):
            raise ValueError("the operator lt expected a single value")
        return Lt(self.ref, value)

    def like(self, pattern: str) -> Like:
        return Like(self.ref, pattern)

    def op(self, op: str, value: Optional[Any] = None) -> Expr:
        "field('name').op(\"<\", 4)"
        if op in self._COMPARISONS.keys():
            method = self._COMPARISONS[op]
            if hasattr(self, method):
                c = getattr(self, method)

                sig = inspect.signature(c)
                if len(sig.parameters) == 0:
                    if value is None:
                        return c()
                    raise ValueError(
                        "%s method doesn't need in value, provided {value: %s}"
                        % (method, value)
                    )
                return c(value)
            raise ValueError("for {operator: %s} method doesn't exist" % op)

        raise ValueError("the {operator: %s} operator doesn't exist" % op)


@singledispatch
def _field_builder(arg: Union[str, int]) -> _field:
    raise TypeError(f"field type must be a string or int, but is {type(arg)}")


@_field_builder.register(str)
def _(arg: str) -> _field:
    if arg.isdigit():
        return _field(_fieldRef(kind="id", value=int(arg)))
    return _field(_fieldRef(kind="name", value=arg))


@_field_builder.register(int)
def _(arg: int) -> _field:
    return _field(_fieldRef(kind="id", value=arg))
