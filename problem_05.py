"""
문제 5. 퀵 정렬 (pivot을 기준으로 나누기)

두 단계로 나누어 두었고 테스트도 같은 순서입니다. (1)부터 만들고 테스트하세요.

(1) partition(arr, lo, hi)
    arr[lo..hi] 구간(양 끝 포함)만 다룹니다. 구간의 마지막 원소 arr[hi]를
    pivot으로 정하고, 구간 안의 원소를 다음 순서로 옮긴 뒤 pivot이 놓인 위치를
    돌려줍니다. 구간 밖의 원소는 건드리지 않습니다.

        i = lo - 1                           # "pivot 이하" 구역의 마지막 위치
        j = lo, lo+1, ..., hi-1 에 대해
            arr[j] <= pivot 이면 i를 1 늘리고 arr[i]와 arr[j]를 교환
        마지막으로 arr[i+1]과 arr[hi](pivot)를 교환하고 i+1을 돌려줌

    끝나면 pivot 왼쪽은 모두 pivot 이하, 오른쪽은 모두 pivot보다 큽니다.
    pivot은 자기 자리가 확정됩니다.

(2) quick_sort(arr, lo=0, hi=None)
    arr[lo..hi]를 제자리에서 오름차순으로 정렬합니다. 돌려주는 값은 없습니다.
    hi가 None이면 len(arr) - 1 로 봅니다. (그래서 quick_sort(arr) 로 전체를 정렬)

    - 구간에 원소가 1개 이하이면(lo >= hi) 아무것도 하지 않습니다.
    - 아니면 p = partition(arr, lo, hi) 로 나눈 뒤
      quick_sort(arr, lo, p - 1) 과 quick_sort(arr, p + 1, hi) 를 부릅니다.

예시
    (1) 교재 4.5의 첫 분할과 같습니다
    arr = [5, 3, 8, 1, 2]
    partition(arr, 0, 4)        -> 1
    arr                         -> [1, 2, 8, 5, 3]   # pivot 2 확정. 1은 왼쪽, 8 5 3은 오른쪽

        j=0  5 > 2   그대로
        j=1  3 > 2   그대로
        j=2  8 > 2   그대로
        j=3  1 <= 2  i=0, arr[0]<->arr[3]  -> 1 3 8 5 2
        끝   arr[1]<->arr[4]                -> 1 2 8 5 3,  1을 돌려줌

    arr = [1, 2, 8, 5, 3]
    partition(arr, 2, 4)        -> 2
    arr                         -> [1, 2, 3, 5, 8]   # [8, 5, 3]을 pivot 3으로 나눔

    (2)
    arr = [5, 3, 8, 1, 2]
    quick_sort(arr)
    arr                         -> [1, 2, 3, 5, 8]

정렬로 생각하는 법
    병합 정렬은 "나누는 건 쉽고 합치는 게 일"이었습니다. 퀵 정렬은 반대로
    "나누는 게 일이고 합칠 것이 없습니다". partition이 끝나면 pivot은 제자리이고,
    왼쪽과 오른쪽을 각각 정렬하면 전체가 정렬됩니다.

    이미 정렬된 리스트에 마지막 원소를 pivot으로 쓰면 pivot이 늘 가장 큽니다.
    그러면 한쪽으로만 쪼개져 깊이가 n이 되고 O(n^2) 이 됩니다. (숙제 extra 2)

힌트
    - partition은 arr[lo..hi] 의 위치만 씁니다. 0과 len(arr) - 1 을 쓰면 안 됩니다.
    - quick_sort에서 hi가 None인지는 if hi is None: 으로 검사합니다.
    - sorted() 나 .sort() 는 쓰지 않습니다.
"""


def partition(arr: list, lo: int, hi: int) -> int:
    raise NotImplementedError


def quick_sort(arr: list, lo: int = 0, hi: "int | None" = None) -> None:
    raise NotImplementedError
