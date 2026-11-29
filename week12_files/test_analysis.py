#import pandas as pd
#df = pd.read_csv("scores_2026.csv")

#print(df.shape) # (114, 5)
#print(df["점수"].isna().sum()) # 6 ← 빈 칸이 몇 개인가
#print(df.duplicated().sum()) # 4 ← 완전히 같은 행이 몇 개인가
#print(df["반"].unique()) # ['2반' '1반' '1반 '] ← 세 개?
#print(df["과목"].unique()) # ['수학' '프로그래밍' '영어' '프로그래밍 ']
#print(df["점수"].describe()) 

import pandas as pd
from analysis import 정제, 반별_평균

본 = 정제(pd.read_csv("scores_2026.csv"))
미니 = 정제(pd.read_csv("mini.csv"))
def test_정제하면_100행이_남는다():           
    assert len(본) == 100

def test_반은_두_종류만_남는다():             
    assert sorted(본["반"].unique()) == ["1반", "2반"]

def test_그룹합이_전체합과_같다():             
    assert 본.groupby("반")["점수"].sum().sum() == 본["점수"].sum()

def test_손계산과_일치한다():                 
    assert 반별_평균(미니)["1반"] == 80.0