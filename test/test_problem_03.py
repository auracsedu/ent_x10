import ast
import inspect
import random

import problem_03
from problem_03 import insertion_sort

def test_sorted나_sort를_쓰지_않는다():
    tree = ast.parse(inspect.getsource(problem_03))
    for node in ast.walk(tree):
        if isinstance(node, ast.Call):
            f = node.func
            assert not (isinstance(f, ast.Name) and f.id == "sorted"), "sorted()를 쓰지 말고 직접 정렬하세요"
            assert not (isinstance(f, ast.Attribute) and f.attr == "sort"), ".sort()를 쓰지 말고 직접 정렬하세요"


def test_교재_예시():
    arr = [5, 3, 8, 1, 2]
    result = insertion_sort(arr)
    assert arr == [1, 2, 3, 5, 8], f"정렬 결과가 {arr}, 기대값 [1, 2, 3, 5, 8]"
    assert result == 7, f"민 횟수의 합이 {result!r}, 기대값 7 (1 + 0 + 3 + 3)"


def test_제자리_정렬이다():
    arr = [3, 1, 2]
    original = arr
    insertion_sort(arr)
    assert arr is original and arr == [1, 2, 3], "받은 리스트 arr 자체를 정렬해야 합니다"


def test_정렬된_입력과_거꾸로():
    assert insertion_sort([1, 2, 3, 4]) == 0
    arr = [4, 3, 2, 1]
    assert insertion_sort(arr) == 6, "거꾸로 된 4개는 1 + 2 + 3 = 6번 밉니다"
    assert arr == [1, 2, 3, 4]
    assert insertion_sort([]) == 0
    assert insertion_sort([1]) == 0


def test_맨_앞에_넣기():
    arr = [2, 3, 4, 1]
    assert insertion_sort(arr) == 3
    assert arr == [1, 2, 3, 4], f"{arr}: 맨 앞(j = -1까지 내려간 경우)에 넣는 것을 확인하세요"


def test_같은_값은_밀지_않는다():
    arr = [2, 2, 2]
    assert insertion_sort(arr) == 0, "앞 원소가 더 클 때만 밉니다. 같으면 밀지 않습니다"
    arr = [3, 1, 1]
    assert insertion_sort(arr) == 2
    assert arr == [1, 1, 3]


def test_안정_정렬이다():
    class Card:
        def __init__(self, v, tag):
            self.v, self.tag = v, tag

        def __gt__(self, other):
            return self.v > other.v

        def __lt__(self, other):
            return self.v < other.v

    arr = [Card(5, "가"), Card(5, "나"), Card(2, "다"), Card(5, "라")]
    insertion_sort(arr)
    got = [(c.v, c.tag) for c in arr]
    assert got == [(2, "다"), (5, "가"), (5, "나"), (5, "라")], f"결과가 {got}. 같은 값의 원래 순서가 유지되어야 합니다"


def test_민_횟수는_역순_쌍의_개수():
    rng = random.Random(30)
    for _ in range(50):
        arr = [rng.randint(-10, 10) for _ in range(rng.randint(0, 25))]
        inv = sum(1 for i in range(len(arr)) for j in range(i + 1, len(arr)) if arr[i] > arr[j])
        expected = sorted(arr)
        result = insertion_sort(arr)
        assert arr == expected, f"정렬 결과가 틀렸습니다: {arr}"
        assert result == inv, f"민 횟수의 합 {result!r}, 기대값 {inv}"
