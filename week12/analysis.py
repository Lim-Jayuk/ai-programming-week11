import pandas as pd


def 정제(df):
    print("시작       ", len(df))
    df = df.dropna(subset=["점수"])
    print("빈 칸 제거 ", len(df))
    df = df.drop_duplicates()
    print("중복 제거  ", len(df))
    df["반"] = df["반"].astype(str).str.strip()
    df["과목"] = df["과목"].astype(str).str.strip()
    df = df[(df["점수"] >= 0) & (df["점수"] <= 100)]
    print("범위 밖 제거", len(df))
    return df.reset_index(drop=True)


def 반별평균(df):
    return df.groupby("반")["점수"].mean()


def 과목반별평균(df):
    return df.groupby(["과목", "반"])["점수"].mean()


def 반별통계(df):
    stats = df.groupby("반")["점수"].agg(
        개수="count",
        평균="mean",
        중앙값="median",
        최댓값="max",
    )
    return stats.round(2)


if __name__ == "__main__":
    원본 = pd.read_csv("scores_2026.csv")
    print("빈 칸:", 원본["점수"].isna().sum())
    print("중복:", 원본.duplicated().sum())
    print("반 unique:", 원본["반"].unique())
    print("과목 unique:", 원본["과목"].unique())
    print(원본["점수"].describe())

    정제된 = 정제(원본)
    print("\n[반별 평균]")
    print(반별평균(정제된))
    print("\n[과목 x 반 평균]")
    print(과목반별평균(정제된))
    print("\n[반별 통계]")
    print(반별통계(정제된))

    print("\n[합계·개수 일치 확인]")
    print("그룹 합계 합:", 정제된.groupby("반")["점수"].sum().sum(), "/ 전체 합계:", 정제된["점수"].sum())
    print("그룹 개수 합:", 정제된.groupby("반")["점수"].count().sum(), "/ 전체 행 수:", len(정제된))