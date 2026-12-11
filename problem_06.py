"""
문제 6. 성적표 정렬 (sorted와 key, 안정 정렬 쓰기)

이제 정렬을 직접 만들지 않고 파이썬의 sorted()를 씁니다. 파이썬의 sorted()와
list.sort()는 Timsort라는 "안정" 정렬입니다. 크기가 같은 원소는 원래 순서가
그대로 유지됩니다.

학생 한 명은 (이름, 반, 점수) 튜플입니다. 예: ("민준", 2, 87)
아래 세 함수를 작성하세요. 세 함수 모두 받은 리스트 students를 바꾸지 않고
"새" 리스트를 돌려줍니다.

(1) by_score(students)
    점수가 높은 순서로 정렬한 학생 리스트. 점수가 같으면 "원래 리스트에서 앞에
    있던 학생"이 먼저 옵니다.

(2) ranking(students)
    점수가 높은 순서, 점수가 같으면 이름의 가나다(문자열 오름차순) 순서로 정렬한
    학생 리스트.

(3) by_class_then_score(students)
    반 번호 오름차순으로 정렬하되, 같은 반 안에서는 점수가 높은 순서. 반과 점수가
    모두 같으면 원래 리스트에서 앞에 있던 학생이 먼저.
    단, 이 함수는 "key에 튜플을 쓰지 말고" sorted()를 두 번 불러서 만들어 보세요.
    (테스트는 결과만 봅니다. 아래 "안정 정렬로 생각하는 법"을 읽으세요)

예시
    students = [
        ("민준", 2, 87),
        ("서연", 1, 92),
        ("도윤", 2, 92),
        ("하은", 1, 87),
        ("가온", 1, 92),
    ]

    (1) by_score(students)
        -> [("서연", 1, 92), ("도윤", 2, 92), ("가온", 1, 92), ("민준", 2, 87), ("하은", 1, 87)]
           # 92점 셋은 원래 순서(서연, 도윤, 가온) 그대로

    (2) ranking(students)
        -> [("가온", 1, 92), ("도윤", 2, 92), ("서연", 1, 92), ("민준", 2, 87), ("하은", 1, 87)]
           # 92점 셋은 가나다순

    (3) by_class_then_score(students)
        -> [("서연", 1, 92), ("가온", 1, 92), ("하은", 1, 87),
            ("도윤", 2, 92), ("민준", 2, 87)]
           # 1반이 먼저, 반 안에서는 점수 높은 순. 1반 92점 둘은 원래 순서(서연, 가온)

key로 생각하는 법
    sorted(리스트, key=함수) 는 원소마다 함수를 불러 나온 값으로 비교합니다.
        sorted(students, key=lambda s: s[2])                  점수 오름차순
        sorted(students, key=lambda s: s[2], reverse=True)    점수 내림차순
    key가 튜플을 돌려주면 첫 칸부터 차례로 비교합니다. 숫자 하나만 거꾸로 하고
    싶을 때는 부호를 바꾸면 됩니다.
        key=lambda s: (-s[2], s[0])    점수 내림차순, 같으면 이름 오름차순
    reverse=True 를 써도 같은 값끼리의 원래 순서는 유지됩니다. (뒤집지 않습니다)

안정 정렬로 생각하는 법
    기준이 둘일 때, "덜 중요한 기준으로 먼저" 정렬하고 "더 중요한 기준으로 나중에"
    한 번 더 정렬해도 됩니다. 두 번째 정렬이 안정 정렬이라서, 반이 같은 학생끼리는
    첫 번째 정렬(점수)에서 정한 순서가 그대로 남기 때문입니다.
    교재의 선택 정렬처럼 불안정한 정렬로는 이 방법이 통하지 않습니다.

힌트
    - lambda s: s[2] 는 def f(s): return s[2] 를 한 줄로 쓴 것입니다.
    - (3)은 sorted(sorted(students, key=점수, reverse=True), key=반) 꼴입니다.
"""


def by_score(students: list) -> list:
    raise NotImplementedError


def ranking(students: list) -> list:
    raise NotImplementedError


def by_class_then_score(students: list) -> list:
    raise NotImplementedError
