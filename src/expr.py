from dataclasses import dataclass
from math import gcd
from enum import StrEnum

class MathematicalConstants(StrEnum):
    E = "e"
    PI = "pi"
    I = "i"

class BaseExpr:
    __slots__ = ()

@dataclass(frozen=True, slots=True)
class Integer(BaseExpr):
    value: int

@dataclass(frozen=True, slots=True)
class Rational(BaseExpr):
    num: int
    den: int

    def __post_init__(self) -> None:
        if self.den <= 1:
            raise ValueError("den of Rational is <= 1")
        elif gcd(self.num, self.den) != 1:
            raise ValueError("gcd of Rational is not 1")
    
    @staticmethod
    def from_ints(num: int, den: int) -> Rational | Integer:
        if den == 0:
            raise ZeroDivisionError()
        elif den < 0:
            num = -num
            den = -den
        divisor = gcd(num, den)
        num = num // divisor
        den = den // divisor
        if den == 1:
            return Integer(num)
        return Rational(num, den)

@dataclass(frozen=True, slots=True)
class Symbol(BaseExpr):
    name: str

    def __post_init__(self) -> None:
        if not self.name.isidentifier():
            raise ValueError("Symbol name not identifier")
        elif self.name in MathematicalConstants:
            raise ValueError("Symbol name is a reserved constant")
        
@dataclass(frozen=True, slots=True)
class Constant(BaseExpr):
    name: MathematicalConstants

@dataclass(frozen=True, slots=True)
class Undefined(BaseExpr):
    pass

@dataclass(frozen=True, slots=True)
class Add(BaseExpr):
    operands: tuple[Expr, ...]

    def __post_init__(self)-> None:
        if len(self.operands) < 2:
            raise ValueError("too few operands")
        
@dataclass(frozen=True, slots=True)
class Mul(BaseExpr):
    operands: tuple[Expr, ...]

    def __post_init__(self) -> None:
        if len(self.operands) < 2:
            raise ValueError("too few operands")

@dataclass(frozen=True, slots=True)
class Pow(BaseExpr):
    base: Expr
    exponent: Expr

@dataclass(frozen=True, slots=True)
class Factorial(BaseExpr):
    operand: Expr

@dataclass(frozen=True, slots=True)
class Sub(BaseExpr):
    left: Expr
    right: Expr

@dataclass(frozen=True, slots=True)
class Div(BaseExpr):
    left: Expr
    right: Expr
    

@dataclass(frozen=True, slots=True)
class Neg(BaseExpr):
    operand: Expr

@dataclass(frozen=True, slots=True)
class Func(BaseExpr):
    name: str
    args: tuple[Expr, ...]

    def __post_init__(self) -> None:
        if not self.name.isidentifier():
            raise ValueError("Name is not an identifier")
        elif self.name in MathematicalConstants:
            raise ValueError("Name is a reserved constant")
        if len(self.args) < 1:
            raise ValueError("Functions take at least 1 argument")  

type Expr = Integer | Rational | Symbol | Constant | Undefined | Add | Mul | Pow | Factorial | Sub | Div | Neg | Func
