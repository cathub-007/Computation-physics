### 26-2 전산물리학 프로젝트
## 2330007 김유민
## 추가분석: 디저트(3종)와 브랜드 검색 관심도 비교 분석
#==============================================================
import pandas as pd
import matplotlib.pyplot as plt
import os

os.chdir(os.path.dirname(os.path.abspath(__file__)))

# 그래프에서 한글이 깨져서 chatGPT에게 해결 방법을 물어보고 폰트 설정 코드를 받음
# 한글 폰트 설정
plt.rcParams['font.family'] = 'Malgun Gothic'
plt.rcParams['axes.unicode_minus'] = False

# 결과 저장 폴더 만들기
if not os.path.exists("brand_analysis_results"):
    os.makedirs("brand_analysis_results")


# 엑셀 파일 이름과 비교 대상 설정
files = [
    ["brand_day1.xlsx", "탕후루", "왕가 탕후루"],
    ["brand_day2.xlsx", "요거트 아이스크림", "요아정"],
    ["brand_day3.xlsx", "과일 찹쌀떡", "한정선"]]

# 분석 결과를 저장할 리스트
summary = []


## 각 파일 분석
for file_name, dessert_name, brand_name in files:

    # 엑셀 파일 읽기
    raw = pd.read_excel(file_name, header=None)

    # 날짜와 검색 관심도 가져오기
    date = pd.to_datetime(raw.iloc[7:, 0])

    dessert = raw.iloc[7:, 1].astype(float).reset_index(drop=True)
    brand = raw.iloc[7:, 3].astype(float).reset_index(drop=True)

    # 데이터프레임 만들기
    data = pd.DataFrame({"날짜": date.reset_index(drop=True),
        dessert_name: dessert, brand_name: brand})

    # 7일 이동 평균 계산: gpt에게 구간을 설정해서 평균을 내는 방법을 물어봄
    data[dessert_name + "_이동평균"] = data[dessert_name].rolling(window=7).mean()
    data[brand_name + "_이동평균"] = data[brand_name].rolling(window=7).mean()

    # 평균 관심도
    dessert_mean = data[dessert_name].mean()
    brand_mean = data[brand_name].mean()

    # 최고 관심도
    dessert_max = data[dessert_name].max()
    brand_max = data[brand_name].max()

    # 최고점 날짜: 최고점 날짜를 추출할 수 있는 코드 물어봄
    dessert_peak_date = data.loc[data[dessert_name].idxmax(), "날짜"]
    brand_peak_date = data.loc[data[brand_name].idxmax(), "날짜"]

    # 7일 이동평균 최고점 날짜
    dessert_smooth_date = data[dessert_name + "_이동평균"].idxmax()
    brand_smooth_date = data[brand_name + "_이동평균"].idxmax()

    dessert_smooth_date = data.loc[dessert_smooth_date, "날짜"]
    brand_smooth_date = data.loc[brand_smooth_date, "날짜"]

    # 최고점 날짜 차이
    peak_gap = (brand_peak_date - dessert_peak_date).days
    smooth_gap = (brand_smooth_date - dessert_smooth_date).days

    # 상관계수: gpt에게 두 변수의 선형적인 동향을 보고 어떤 관계가 있는지 알 수 있는 방법이 있는지 질문하여 피어슨 상관계수를 활용하는 법을 알게 됨
    correlation = data[dessert_name].corr(data[brand_name])

    smooth_correlation = data[dessert_name + "_이동평균"].corr(data[brand_name + "_이동평균"])

    # 분석 결과 저장
    summary.append({
        "비교 그룹": dessert_name + " vs " + brand_name,
        "디저트 평균 관심도": round(dessert_mean,2),
        "브랜드 평균 관심도": round(brand_mean,2),
        "디저트 최고 관심도": round(dessert_max,2),
        "브랜드 최고 관심도": round(brand_max,2),
        "디저트 최고점": dessert_peak_date.strftime("%Y-%m-%d"),
        "브랜드 최고점": brand_peak_date.strftime("%Y-%m-%d"),
        "최고점 날짜 차이(일)": peak_gap,
        "이동평균 디저트 최고점": dessert_smooth_date.strftime("%Y-%m-%d"),
        "이동평균 브랜드 최고점": brand_smooth_date.strftime("%Y-%m-%d"),
        "이동평균 최고점 차이(일)": smooth_gap,
        "일간 상관계수": round(correlation,3),
        "이동평균 상관계수": round(smooth_correlation,3)})

    
    # 일간 데이터와 7일 이동평균을 한 창에 표시
    fig, axes = plt.subplots(2,1,figsize=(9,8))

    # 위쪽: 일간 데이터
    axes[0].plot(data["날짜"], data[dessert_name], label=dessert_name)
    axes[0].plot(data["날짜"], data[brand_name], label=brand_name)

    axes[0].set_title("일간 검색 관심도")
    axes[0].set_ylabel("검색 관심도")
    axes[0].legend()
    axes[0].grid()

    # 아래쪽: 7일 이동평균
    axes[1].plot(data["날짜"],data[dessert_name + "_이동평균"],label=dessert_name + " 7일 평균")
    axes[1].plot(data["날짜"],data[brand_name + "_이동평균"],label=brand_name + " 7일 평균")

    axes[1].set_title("7일 이동평균 검색 관심도")
    axes[1].set_xlabel("날짜")
    axes[1].set_ylabel("검색 관심도")
    axes[1].legend()
    axes[1].grid()

    # 전체 그래프 제목
    fig.suptitle(dessert_name + " vs " + brand_name)

    plt.tight_layout() # 가로축 요소가 밀려서 표시되서, gpt에게 물어봄
    plt.savefig("brand_analysis_results/" + dessert_name + "_비교.png")
    plt.show()
    plt.close()


    # 분석 결과 출력
    print("\n==== " + dessert_name + " vs " + brand_name + " ====")

    print("디저트 평균 관심도:", round(dessert_mean,2))
    print("브랜드 평균 관심도:", round(brand_mean,2))

    print("디저트 최고점:", dessert_peak_date.strftime("%Y-%m-%d"))
    print("브랜드 최고점:", brand_peak_date.strftime("%Y-%m-%d"))

    print("최고점 날짜 차이:", peak_gap, "일")

    print("일간 상관계수:", round(correlation,3))
    print("이동평균 상관계수:", round(smooth_correlation,3))


# 전체 비교 결과 데이터프레임 만들기
result = pd.DataFrame(summary)

# 결과 엑셀 파일 저장: gpt에게 엑셀로 저장하는 방법 물어봄
with pd.ExcelWriter("brand_analysis_results/brand_analysis_result.xlsx") as writer:

    result.to_excel(writer, sheet_name="전체 비교 결과", index=False)

    # 각 그룹의 원자료와 이동평균 저장
    for file_name, dessert_name, brand_name in files:

        raw = pd.read_excel(file_name, header=None)

        date = pd.to_datetime(raw.iloc[7:, 0])

        data = pd.DataFrame({
            "날짜": date.reset_index(drop=True),
            dessert_name: raw.iloc[7:, 1].astype(float).reset_index(drop=True),
            brand_name: raw.iloc[7:, 3].astype(float).reset_index(drop=True)
        })

        data[dessert_name + "_이동평균"] = data[dessert_name].rolling(window=7).mean()
        data[brand_name + "_이동평균"] = data[brand_name].rolling(window=7).mean()

        sheet_name = dessert_name[:15]

        data.to_excel(writer, sheet_name=sheet_name, index=False)


print("\n===== 전체 비교 결과 =====")
print(result.to_string(index=False))

print("\n보조 분석이 완료되었습니다.")
print("brand_analysis_results 폴더를 확인하세요.")
