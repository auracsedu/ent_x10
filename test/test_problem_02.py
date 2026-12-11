import ast
import inspect
import random

import problem_02
from problem_02 import selection_sort

def test_sorted나_sort를_쓰지_않는다():
    tree = ast.parse(inspect.getsource(problem_02))
    for node in ast.walk(tree):
        if isinstance(node, ast.Call):
            f = node.func
            assert not (isinstance(f, ast.Name) and f.id == "sorted"), "sorted()를 쓰지 말고 직접 정렬하세요"
            assert not (isinstance(f, ast.Attribute) and f.attr == "sort"), ".sort()를 쓰지 말고 직접 정렬하세요"


def test_교재_예시():
    arr = [5, 3, 8, 1, 2]
    result = selection_sort(arr)
    assert arr == [1, 2, 3, 5, 8], f"정렬 결과가 {arr}, 기대값 [1, 2, 3, 5, 8]"
    assert result == 3, f"교환 횟수가 {result!r}, 기대값 3 (최솟값이 이미 제자리면 교환하지 않습니다)"


def test_제자리_정렬이다():
    arr = [3, 1, 2]
    original = arr
    selection_sort(arr)
    assert arr is original and arr == [1, 2, 3], "받은 리스트 arr 자체를 정렬해야 합니다"


def test_정렬되어_있으면_교환_0번():
    arr = [1, 2, 3, 4]
    assert selection_sort(arr) == 0
    assert selection_sort([]) == 0
    assert selection_sort([9]) == 0


def test_거꾸로():
    arr = [3, 2, 1]
    assert selection_sort(arr) == 1, "3 <-> 1 한 번이면 끝납니다"
    assert arr == [1, 2, 3]
    arr = [4, 3, 2, 1]
    assert selection_sort(arr) == 2
    assert arr == [1, 2, 3, 4]


def test_최솟값이_여럿이면_가장_앞의_것():
    # 값은 같지만 서로 다른 객체를 넣어, 어느 쪽을 골랐는지 확인합니다
    class Card:
        def __init__(self, v, tag):
            self.v, self.tag = v, tag

        def __lt__(self, other):
            return self.v < other.v

        def __gt__(self, other):
            return self.v > other.v

        def __le__(self, other):
            return self.v <= other.v

        def __ge__(self, other):
            return self.v >= other.v

    arr = [Card(5, "가"), Card(5, "나"), Card(2, "다")]
    selection_sort(arr)
    got = [(c.v, c.tag) for c in arr]
    assert got == [(2, "다"), (5, "나"), (5, "가")], (
        f"결과가 {got}. 1회전에 2와 맨 앞 5(가)가 교환되어 [2, 5(나), 5(가)]가 됩니다 "
        "(교재의 불안정 예시). 2회전에는 5(나)가 가장 앞의 최솟값이라 교환하지 않습니다"
    )


def test_무작위():
    rng = random.Random(20)
    for _ in range(50):
        arr = [rng.randint(-20, 20) for _ in range(rng.randint(0, 30))]
        expected = sorted(arr)
        selection_sort(arr)
        assert arr == expected, f"정렬 결과가 틀렸습니다: {arr}"
