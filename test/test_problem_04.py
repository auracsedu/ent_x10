import ast
import inspect
import random

import problem_04
from problem_04 import merge, merge_sort


class Card:
    def __init__(self, v, tag):
        self.v, self.tag = v, tag

    def __lt__(self, other):
        return self.v < other.v

    def __le__(self, other):
        return self.v <= other.v

    def __gt__(self, other):
        return self.v > other.v

    def __ge__(self, other):
        return self.v >= other.v


def test_sorted나_sort를_쓰지_않는다():
    tree = ast.parse(inspect.getsource(problem_04))
    for node in ast.walk(tree):
        if isinstance(node, ast.Call):
            f = node.func
            assert not (isinstance(f, ast.Name) and f.id == "sorted"), "sorted()를 쓰지 말고 직접 정렬하세요"
            assert not (isinstance(f, ast.Attribute) and f.attr == "sort"), ".sort()를 쓰지 말고 직접 정렬하세요"


# ---- (1) merge ----


def test_merge_예시():
    assert merge([1, 4, 7], [2, 3, 9]) == [1, 2, 3, 4, 7, 9]


def test_merge_한쪽이_비었을_때():
    assert merge([], [2, 5]) == [2, 5]
    assert merge([3], []) == [3]
    assert merge([], []) == []


def test_merge_한쪽이_먼저_바닥남():
    assert merge([1, 2], [3, 4, 5]) == [1, 2, 3, 4, 5], "왼쪽이 바닥나면 오른쪽의 남은 것을 모두 붙입니다"
    assert merge([4, 5, 6], [1]) == [1, 4, 5, 6], "오른쪽이 바닥나면 왼쪽의 남은 것을 모두 붙입니다"


def test_merge는_새_리스트를_만들고_입력을_바꾸지_않는다():
    left, right = [1, 3], [2]
    result = merge(left, right)
    assert left == [1, 3] and right == [2], "merge가 left나 right를 바꿨습니다 (pop이나 remove를 쓰지 마세요)"
    assert result is not left and result is not right


def test_merge_같은_값이면_왼쪽을_먼저():
    left = [Card(1, "L1"), Card(3, "L3")]
    right = [Card(1, "R1"), Card(3, "R3")]
    got = [c.tag for c in merge(left, right)]
    assert got == ["L1", "R1", "L3", "R3"], f"결과가 {got}. 같은 값이면 왼쪽을 먼저 넣어야 합니다"


# ---- (2) merge_sort ----


def test_merge_sort_교재_예시():
    arr = [5, 3, 8, 1, 2]
    result = merge_sort(arr)
    assert result == [1, 2, 3, 5, 8], f"결과가 {result!r}"
    assert arr == [5, 3, 8, 1, 2], "merge_sort는 원래 리스트를 바꾸지 않습니다"


def test_merge_sort_작은_입력():
    assert merge_sort([]) == []
    arr = [7]
    result = merge_sort(arr)
    assert result == [7]
    assert result is not arr, "원소가 1개여도 새 리스트(복사본)를 돌려줍니다"


def test_merge_sort_무작위():
    rng = random.Random(40)
    for _ in range(50):
        arr = [rng.randint(-30, 30) for _ in range(rng.randint(0, 40))]
        before = list(arr)
        assert merge_sort(arr) == sorted(before)
        assert arr == before


def test_merge_sort_안정_정렬이다():
    arr = [Card(2, "가"), Card(1, "나"), Card(2, "다"), Card(1, "라"), Card(2, "마")]
    got = [c.tag for c in merge_sort(arr)]
    assert got == ["나", "라", "가", "다", "마"], f"결과가 {got}. 같은 값의 원래 순서가 유지되어야 합니다"


def test_merge_sort_큰_입력도_빠르다():
    rng = random.Random(41)
    arr = [rng.randint(0, 10**6) for _ in range(20000)]
    assert merge_sort(arr) == sorted(arr)
