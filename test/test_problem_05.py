import ast
import inspect
import random

import problem_05
from problem_05 import partition, quick_sort

def test_sorted나_sort를_쓰지_않는다():
    tree = ast.parse(inspect.getsource(problem_05))
    for node in ast.walk(tree):
        if isinstance(node, ast.Call):
            f = node.func
            assert not (isinstance(f, ast.Name) and f.id == "sorted"), "sorted()를 쓰지 말고 직접 정렬하세요"
            assert not (isinstance(f, ast.Attribute) and f.attr == "sort"), ".sort()를 쓰지 말고 직접 정렬하세요"


# ---- (1) partition ----


def test_partition_교재_첫_분할():
    arr = [5, 3, 8, 1, 2]
    p = partition(arr, 0, 4)
    assert p == 1, f"pivot 2가 놓인 위치는 1이어야 합니다: {p!r}"
    assert arr == [1, 2, 8, 5, 3], f"분할 결과가 {arr}, 기대값 [1, 2, 8, 5, 3]"


def test_partition_교재_두번째_분할():
    arr = [1, 2, 8, 5, 3]
    p = partition(arr, 2, 4)
    assert p == 2
    assert arr == [1, 2, 3, 5, 8]


def test_partition은_구간_밖을_건드리지_않는다():
    arr = [100, 9, 7, 8, -100]
    p = partition(arr, 1, 3)
    assert arr[0] == 100 and arr[4] == -100, f"구간 밖 원소가 바뀌었습니다: {arr}. lo와 hi만 쓰세요"
    assert p == 2 and arr == [100, 7, 8, 9, -100], f"결과 {arr}, 위치 {p!r}"


def test_partition_pivot이_가장_크거나_작을_때():
    arr = [3, 1, 2, 9]
    assert partition(arr, 0, 3) == 3
    assert arr == [3, 1, 2, 9]
    arr = [3, 1, 2, 0]
    assert partition(arr, 0, 3) == 0
    assert arr == [0, 1, 2, 3]


def test_partition_성질():
    rng = random.Random(50)
    for _ in range(100):
        arr = [rng.randint(-9, 9) for _ in range(rng.randint(1, 20))]
        before = list(arr)
        pivot = arr[-1]
        p = partition(arr, 0, len(arr) - 1)
        assert sorted(arr) == sorted(before), "partition은 원소를 잃거나 더하지 않습니다"
        assert arr[p] == pivot
        assert all(x <= pivot for x in arr[:p]), "pivot 왼쪽은 모두 pivot 이하"
        assert all(x > pivot for x in arr[p + 1 :]), "pivot 오른쪽은 모두 pivot보다 큼"


# ---- (2) quick_sort ----


def test_quick_sort_교재_예시():
    arr = [5, 3, 8, 1, 2]
    result = quick_sort(arr)
    assert arr == [1, 2, 3, 5, 8], f"정렬 결과가 {arr}"
    assert result is None, "quick_sort는 arr를 제자리에서 정렬하고 아무것도 돌려주지 않습니다"


def test_quick_sort_작은_입력():
    arr = []
    quick_sort(arr)
    assert arr == []
    arr = [1]
    quick_sort(arr)
    assert arr == [1]
    arr = [2, 1]
    quick_sort(arr)
    assert arr == [1, 2]


def test_quick_sort_구간만_정렬():
    arr = [9, 5, 4, 3, 0]
    quick_sort(arr, 1, 3)
    assert arr == [9, 3, 4, 5, 0], f"arr[1..3]만 정렬해야 합니다: {arr}"


def test_quick_sort_무작위():
    rng = random.Random(51)
    for _ in range(50):
        arr = [rng.randint(-30, 30) for _ in range(rng.randint(0, 40))]
        expected = sorted(arr)
        quick_sort(arr)
        assert arr == expected, f"정렬 결과가 틀렸습니다: {arr}"
