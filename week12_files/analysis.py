import pandas as pd


def 정제(df):
	df = df.copy()

	df = df.dropna(subset=["점수"])
	#print(len(df))

	df = df.drop_duplicates()
	#print(len(df))

	df["반"] = df["반"].str.strip()
	df["과목"] = df["과목"].str.strip()
	#print(len(df))

	df["점수"] = pd.to_numeric(df["점수"], errors="coerce")
	valid = df["점수"].between(0, 100) & (df["점수"] % 1 == 0)
	df = df.loc[valid].copy()
	df["점수"] = df["점수"].astype(int)
	#print(len(df))

	return df

#df = pd.read_csv("scores_2026.csv")
#df = 정제(df)


#df = df[df["과목"] == "수학"]
#print(len(df))

#반별_점수_평균 = df.groupby("반", as_index=False)["점수"].mean()

#과목별_반별_점수_평균 = df.groupby(["과목", "반"], as_index=False)["점수"].mean()

#print(반별_점수_평균)
#print(과목별_반별_점수_평균)

#반별_통계 = df.groupby("반", as_index=False).agg(
#	개수=("점수", "count"),
#	평균=("점수", "mean"),
#	중앙값=("점수", "median"),
#	최댓값=("점수", "max"),
#)

#반별_통계[["평균", "중앙값", "최댓값"]] = 반별_통계[["평균", "중앙값", "최댓값"]].round(2)
#print(반별_통계)

#print(df.groupby("반")["점수"].sum().sum())
#print(df["점수"].sum())   

#print(df.groupby("반")["점수"].count().sum())
#print(len(df))

#print(df[(df["반"]=="1반") & (df["과목"]=="수학")]["점수"])

#df = pd.read_csv("mini.csv")
#df = 정제(df)
#print(f"정제 후 행 수: {len(df)}")

#반별_평균 = df.groupby("반")["점수"].mean()
#print(f"1반 평균: {반별_평균['1반']}")
#print(f"2반 평균: {반별_평균['2반']}")

def 반별_평균(df):
    return df.groupby("반")["점수"].mean()
