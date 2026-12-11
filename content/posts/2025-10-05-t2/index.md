---
title: "PPG 책 요약 -  2장"
date: 2025-10-05T04:19:24Z
lastmod: 2025-10-13T00:50:05Z
slug: "t2"
categories: ["HealthCare", "PPG"]
tags: ["Beer–Lambert", "PPG", "SpO2"]
tistory_id: 2
orig_link: "https://jbkimdev.tistory.com/2"
missing_images: 0
---

### 📘 Chapter 2 요약: The Origin of Photoplethysmography

<strong>저자: Panicos A. Kyriacou & Subhasri Chatterjee</strong>

---

#### 1. 서론

- PPG는 <strong>말초 혈류의 박동성 변화를 광학적으로 감지하는 비침습적 기술</strong>로, 맥파 분석과 <strong>산소포화도(SpO₂)</strong> 측정에 가장 널리 사용됨.
- 최근 웨어러블 기기의 확산으로 심혈관 모니터링, 스트레스 평가 등 응용 범위가 확장됨.
- 그러나 PPG 신호의 근본적인 기원(혈류? 산란? 조직변형?)에 대한 논쟁이 여전히 존재하며, 이 장에서는 <strong>광-조직 상호작용(light–tissue interaction)</strong>을 중심으로 PPG의 원리를 설명함

#### 2. PPG의 기본 동작 원리

- 심장 주기 동안의 <strong>혈액량 변화</strong>가 조직의 광흡수도(Absorbance)를 변화시킴.

  - <strong>수축기(systole)</strong>: 혈액량 ↑ → 광흡수 ↑ → 검출광 ↓
  - <strong>이완기(diastole)</strong>: 혈액량 ↓ → 광흡수 ↓ → 검출광 ↑
- 검출된 신호는 두 구성 요소로 나뉨:

  - <strong>DC 성분</strong>: 비맥동성(조직, 정맥 등), 서서히 변함
  - <strong>AC 성분</strong>: 맥동성(동맥혈), 심박동에 동기화
- 파형은 <strong>상승부(anacrotic), 하강부(catacrotic), 그리고 dicrotic notch(이완 시작점)</strong>으로 구성된다.
- 아래 그림은 빛 흡수도 변화와 PPG 파형 간의 관계도를 나타낸다.

  - 맥동 조직 성분에서의 빛 흡수는 PPG 파형 내 맥동성 AC 성분을 생성한다.
  - 비맥동성 조직 성분에서의 흡수는 PPG 파형의 천천히 변화하는 DC 성분에 기여한다. 수축기 및 이완기 부분의 흡수도는 각각 As와 Ad로 표기되며, 상응하는 광 강도는 각각 Is와 Id로 표기, 본 그림에서는 A와 I 사이의 정성적 대응 관계만 표시되었으며,
    수치적으로 이 변수들은 비선형적 관계를 가진다.

![](img-a78ae285.png)

#### 3. 이론적 배경 – Beer–Lambert 법칙

- 광이 매질을 통과할 때 <strong>흡수와 경로 길이</strong>에 따라 감쇠된다는 원리로, PPG의 기초 물리학적 근거임.
- <strong>일반형 Beer–Lambert 법칙</strong>:

  - A=ε⋅d⋅C (A: 흡광도, ε: 소광계수, d: 광경로, C: 농도)
  - 또는 It​=I0​e−εCd
- 위 수식을 말로 풀어서 설명을 하면
- <strong>빛의 세기(I₀)</strong>가 <strong>어떤 물질(예: 혈액, 조직, 용액 등)</strong>을 통과할 때, 그 물질은 빛을 <strong>흡수(absorption)</strong>하여 세기가 약해짐
- 남은 빛의 세기(<strong>Iₜ</strong>)는

  - 물질 속의 <strong>흡수계수(ε)</strong> — 물질 고유의 빛 흡수 능력,
  - <strong>농도(C)</strong> — 물질이 얼마나 많이 들어있는가,
  - <strong>광경로 길이(d)</strong> — 빛이 통과한 거리,
    이 세 가지 요인에 따라 <strong>지수적으로 감소함</strong>

### 🧠 <strong>직관적으로 표현하면</strong>

> “빛이 진하고 두꺼운 용액(또는 혈관)을 통과할수록 더 많이 흡수되어 약해진다.”

즉,

- <strong>ε</strong>가 클수록(흡수율 높은 물질일수록),
- <strong>C</strong>가 클수록(농도가 높을수록),
- <strong>d</strong>가 길수록(더 두꺼운 경로일수록),
  빛은 <strong>더 많이 감쇠되고</strong>, 검출기에는 <strong>적은 세기의 빛</strong>이 도달하게 된다.

### 🩸 <strong>PPG에서의 의미</strong>

PPG에서는 <strong>혈액의 양이 변하면 C(혈액 농도)</strong>가 변하므로,
흡광도(<strong>A</strong>)가 변하고, 검출된 빛의 세기(<strong>Iₜ</strong>)가 주기적으로 변하며, 이것이 <strong>맥파(AC 성분)</strong>로 관찰됨

### 4. PPG와 Pulse Oximetry의 관계

<strong>(1) 흡광도 변화 식</strong>

혈류 변화에 따라 흡광도가 변하므로, 수축기와 이완기의 차이는 다음과 같이 표현된다.

<strong>ΔAλ = ελ × l × ΔC = ln(Id / Is)</strong>

여기서

- ΔAλ : 파장 λ에서의 흡광도 변화
- ελ : 파장 λ에서의 흡수계수
- l : 광경로 길이
- ΔC : 혈액 농도의 변화
- Id : 이완기(diastole) 시 검출광 세기
- Is : 수축기(systole) 시 검출광 세기

<strong>(2) 산소포화도 계산식 (두 파장 사용)</strong>

<strong>R = ( (PPG\_AC / PPG\_DC)\_λ1 ) ÷ ( (PPG\_AC / PPG\_DC)\_λ2 )</strong>

여기서

- PPG\_AC : 맥동성 성분(AC)
- PPG\_DC : 비맥동성 성분(DC)
- λ1, λ2 : 두 파장 (예: 적색, 근적외선)
- R : SpO₂ 계산에 사용되는 비율

### 5. PPG 신호의 기원에 대한 세 가지 주요 가설

1. <strong>적혈구(RBC) 방향/변형 가설</strong>

   - 심장 주기에 따라 RBC 배열이 변하면서 광 산란 및 흡수가 변한다.
2. <strong>혈액량 분포 변화(BVV; Blood Volume Variation) 가설</strong>

   - 혈관의 팽창과 수축으로 인한 혈액 분포 변화가 흡광도 변화를 유발한다.
3. <strong>모세혈관 기계적 변형 가설</strong>

   - 맥압에 의해 피부조직이 미세하게 변형되며 산란 및 흡수 계수가 변한다.
   - 특히 녹색광 PPG의 경우 얕은 모세혈관층에서 이런 효과가 크게 나타난다.

### 6. 광-조직 상호작용 및 흡수/산란 특성

- 주요 흡수체: 산소혈색소(HbO₂), 탈산소혈색소(Hb), 멜라닌, 물.
- 각 물질의 흡수계수는 파장에 따라 다르므로, 다중파장 분석이 필요하다.
- 산란은 Mie 산란(콜라겐 섬유)과 Rayleigh 산란(세포소기관)이 복합적으로 일어난다.
- Monte Carlo 시뮬레이션은 광경로, 침투깊이, 흡수계수를 분석하여 PPG 신호가 주로 생성되는 층(진피, 모세혈관망 등)을 추정하는 데 사용된다.

아래 그림은 피부의 레이어와 LED 파장에 따라서 얼마나 깊숙히 침투하는지 보여주는 그림이다.

- 파장이 길면 더 깊이 침투한다.
- <strong>Blue \< Green \< Yellow \< Red \< NIR \< MIR</strong>

![](img-04beb39b.png)
