# pypurs: raw
import math

_DIGITS = "0123456789abcdefghijklmnopqrstuvwxyz"


def fromStringImpl(just):
    def _g1(nothing):
        def _g2(s):
            st = s.strip()
            if not st:
                return just(0)
            try:
                if st.startswith(("0x", "0X", "-0x", "-0X", "+0x", "+0X")):
                    return just(int(st, 16))
                if st.startswith(("0o", "0O", "-0o", "-0O", "+0o", "+0O")):
                    return just(int(st, 8))
                if st.startswith(("0b", "0B", "-0b", "-0B", "+0b", "+0B")):
                    return just(int(st, 2))
                return just(int(st, 10))
            except ValueError:
                return nothing

        return _g2

    return _g1


def fromStringAsImpl(just):
    def _g1(nothing):
        def _g2(radix):
            def _g3(val):
                try:
                    return just(int(val, radix))
                except ValueError:
                    return nothing

            return _g3

        return _g2

    return _g1


def fromNumberImpl(just):
    def _g1(nothing):
        def _g2(n):
            if isinstance(n, bool) or not math.isfinite(n) or n != math.trunc(n):
                return nothing
            return just(int(n))

        return _g2

    return _g1


def fromInt(n):
    return int(n)


def fromTypeLevelInt(s):
    return int(s)


def toNumber(n):
    try:
        return float(n)
    except OverflowError:
        return -math.inf if n < 0 else math.inf


def biAdd(x):
    return lambda y: x + y


def biMul(x):
    return lambda y: x * y


def biSub(x):
    return lambda y: x - y


def biMod(x):
    def _g(y):
        if y == 0:
            return 0
        yy = -y if y < 0 else y
        return ((x % yy) + yy) % yy

    return _g


def biDiv(x):
    def _g(y):
        if y == 0:
            return 0
        m = biMod(x)(y)
        return (x - m) // y

    return _g


def biDegree(x):
    return -x if x < 0 else x


biZero = 0
biOne = 1


def pow(x):
    return lambda y: (x**y) if y >= 0 else 0


def _not(x):
    return ~x


def _or(x):
    return lambda y: x | y


def xor(x):
    return lambda y: x ^ y


def _and(x):
    return lambda y: x & y


globals()["not"] = _not
globals()["or"] = _or
globals()["and"] = _and


def shl(x):
    return lambda n: x << n if n >= 0 else x >> (-n)


def shr(x):
    return lambda n: x >> n if n >= 0 else x << (-n)


def biEquals(x):
    return lambda y: x == y


def biCompare(x):
    def _g(y):
        if x == y:
            return 0
        return 1 if x > y else -1

    return _g


def toString(x):
    return str(x)


def asIntN(bits):
    def _g(n):
        if bits <= 0:
            return 0
        mask = (1 << bits) - 1
        u = n & mask
        sign_bit = 1 << (bits - 1)
        return u - (1 << bits) if (u & sign_bit) else u

    return _g


def asUintN(bits):
    def _g(n):
        if bits <= 0:
            return 0
        return n & ((1 << bits) - 1)

    return _g


def toStringAs(radix):
    def _g(i):
        if i == 0:
            return "0"
        neg = i < 0
        n = -i if neg else i
        chars = []
        while n > 0:
            n, r = divmod(n, radix)
            chars.append(_DIGITS[r])
        if neg:
            chars.append("-")
        chars.reverse()
        return "".join(chars)

    return _g
