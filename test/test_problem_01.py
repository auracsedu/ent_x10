import ast
import inspect
import random

import problem_01
from problem_01 import bubble_sort


def test_sorted나_sort를_쓰지_않는다():
    tree = ast.parse(inspect.getsource(problem_01))
    for node in ast.walk(tree):
        if isinstance(node, ast.Call):
            f = node.func
            assert not (isinstance(f, ast.Name) and f.id == "sorted"), "sorted()를 쓰지 말고 직접 정렬하세요"
            assert not (isinstance(f, ast.Attribute) and f.attr == "sort"), ".sort()를 쓰지 말고 직접 정렬하세요"


def test_교재_예시():
    arr = [5, 3, 8, 1, 2]
    result = bubble_sort(arr)
    assert arr == [1, 2, 3, 5, 8], f"정렬 결과가 {arr}, 기대값 [1, 2, 3, 5, 8]"
    assert result == 4, f"회전 수가 {result!r}, 기대값 4 (교환 없이 끝난 마지막 회전도 셉니다)"


def test_제자리_정렬이다():
    arr = [3, 1, 2]
    original = arr
    bubble_sort(arr)
    assert arr is original and arr == [1, 2, 3], "받은 리스트 arr 자체를 정렬해야 합니다 (새 리스트를 만들지 않습니다)"


def test_이미_정렬되어_있으면_한_회전만():
    arr = [1, 2, 3, 4, 5, 6]
    assert bubble_sort(arr) == 1, "첫 회전에 교환이 없으면 바로 멈춰야 합니다"
    assert arr == [1, 2, 3, 4, 5, 6]


def test_빈_리스트와_한_개():
    assert bubble_sort([]) == 0
    arr = [7]
    assert bubble_sort(arr) == 0, "원소가 하나면 비교할 이웃이 없으므로 0회전입니다"
    assert arr == [7]


def test_회전은_많아야_n_빼기_1번():
    arr = [5, 4, 3, 2, 1]
    result = bubble_sort(arr)
    assert arr == [1, 2, 3, 4, 5]
    assert result == 4, f"원소가 5개면 회전은 많아야 4번입니다: {result!r}"


def test_같은_값이_있어도_된다():
    arr = [2, 1, 2, 1, 2]
    bubble_sort(arr)
    assert arr == [1, 1, 2, 2, 2]


def test_무작위():
    rng = random.Random(10)
    for _ in range(50):
        arr = [rng.randint(-20, 20) for _ in range(rng.randint(0, 30))]
        expected = sorted(arr)
        bubble_sort(arr)
        assert arr == expected, f"정렬 결과가 틀렸습니다: {arr}"


def test_회전_수():
    # 앞쪽이 모두 정렬되어 있고 맨 끝의 작은 값 하나가 앞으로 와야 하면, 한 회전에 한 칸씩만 앞으로 옴
    arr = [2, 3, 4, 5, 1]
    assert bubble_sort(arr) == 4
    # 맨 앞의 큰 값 하나는 한 회전 만에 끝까지 감 -> 1회전 + 확인 1회전
    arr = [5, 1, 2, 3, 4]
    assert bubble_sort(arr) == 2
