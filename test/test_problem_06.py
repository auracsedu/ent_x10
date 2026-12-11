import random

from problem_06 import by_class_then_score, by_score, ranking

STUDENTS = [
    ("민준", 2, 87),
    ("서연", 1, 92),
    ("도윤", 2, 92),
    ("하은", 1, 87),
    ("가온", 1, 92),
]


def fresh():
    return list(STUDENTS)


# ---- (1) by_score ----


def test_by_score_예시():
    got = by_score(fresh())
    assert got == [("서연", 1, 92), ("도윤", 2, 92), ("가온", 1, 92), ("민준", 2, 87), ("하은", 1, 87)], (
        f"결과가 {got}. 점수 높은 순, 같은 점수는 원래 순서 그대로입니다"
    )


def test_by_score는_입력을_바꾸지_않는다():
    s = fresh()
    result = by_score(s)
    assert s == STUDENTS, "받은 리스트를 바꾸면 안 됩니다. sorted()는 새 리스트를 만들고 .sort()는 원래 리스트를 바꿉니다"
    assert result is not s


def test_by_score_빈_리스트():
    assert by_score([]) == []


# ---- (2) ranking ----


def test_ranking_예시():
    got = ranking(fresh())
    assert got == [("가온", 1, 92), ("도윤", 2, 92), ("서연", 1, 92), ("민준", 2, 87), ("하은", 1, 87)], (
        f"결과가 {got}. 점수 높은 순, 같은 점수는 이름 가나다순입니다"
    )


def test_ranking은_입력을_바꾸지_않는다():
    s = fresh()
    ranking(s)
    assert s == STUDENTS


# ---- (3) by_class_then_score ----


def test_by_class_then_score_예시():
    got = by_class_then_score(fresh())
    assert got == [("서연", 1, 92), ("가온", 1, 92), ("하은", 1, 87), ("도윤", 2, 92), ("민준", 2, 87)], (
        f"결과가 {got}. 반 오름차순, 같은 반은 점수 높은 순, 둘 다 같으면 원래 순서입니다"
    )


def test_by_class_then_score는_입력을_바꾸지_않는다():
    s = fresh()
    by_class_then_score(s)
    assert s == STUDENTS


# ---- 무작위로 세 함수 모두 확인 ----


def test_무작위():
    rng = random.Random(60)
    names = ["가온", "나래", "다온", "라희", "마루", "바다", "사랑", "아라"]
    for _ in range(30):
        s = [(rng.choice(names), rng.randint(1, 3), rng.choice([70, 80, 90, 100])) for _ in range(rng.randint(0, 15))]
        assert by_score(list(s)) == [x for _, x in sorted(enumerate(s), key=lambda p: (-p[1][2], p[0]))]
        assert ranking(list(s)) == sorted(s, key=lambda x: (-x[2], x[0]))
        assert by_class_then_score(list(s)) == [x for _, x in sorted(enumerate(s), key=lambda p: (p[1][1], -p[1][2], p[0]))]
