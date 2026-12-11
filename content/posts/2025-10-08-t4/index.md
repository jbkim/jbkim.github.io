---
title: "PPG 책 요약 - 4장"
date: 2025-10-08T11:28:32Z
lastmod: 2025-10-08T11:58:20Z
slug: "t4"
categories: ["HealthCare", "PPG"]
tags: ["PPG", "신호처리"]
tistory_id: 4
orig_link: "https://jbkimdev.tistory.com/4"
missing_images: 0
---

## 📘 Photoplethysmography Signal Processing and Synthesis

<strong>저자: Elisa Mejía-Mejía, John Allen, Karthik Budidha, Chadi El-Hajj, Panicos A. Kyriacou, Peter H. Charlton</strong>

---

### 1. 서론

PPG 신호는 비침습적이고 저비용이라는 장점으로 임상 및 웨어러블 기기에 널리 사용된다. 기존에는 <strong>심박수</strong>와 <strong>산소포화도</strong> 측정이 주된 용도였지만, 최근에는 자율신경, 호흡, 혈관 기능 등 <strong>더 광범위한 생리 정보 추출</strong>을 목표로 연구가 활발히 진행되고 있다.
이 장은 <strong>신호 처리와 합성(synthesis)</strong> 두 축으로 구성되어 있으며, 전처리 → 분석 → 학습 → 파라미터 추정 → 합성의 전체 과정을 다룬다

### 2. PPG 신호의 개요

- <strong>생리적 기원</strong>: 심박출에 따른 말초 혈류 변화.
- <strong>신호 형식</strong>: 파형의 형태, 파형의 기울기, 맥파의 파생 신호(1차·2차 미분)에서 다양한 생리적 지표 추출 가능.
- <strong>획득 과정</strong>: 광원·검출기 선택, 센서 압력, 체위, 피부색, 온도 등의 영향을 받음.
- <strong>측정 위치</strong>: 손가락, 귀, 이마, 발끝 등 부위별로 신호 특성이 다름.

---

### 3. PPG 신호 처리 (Signal Processing)

![](img-e18fe8a4.png)

#### (1) 전처리 (Preprocessing)

- <strong>디지털 필터링</strong>: 저주파(0.1 Hz 이하)·고주파(40 Hz 이상) 잡음을 제거.

  - FIR(유한 임펄스 응답)과 IIR(무한 임펄스 응답) 필터가 사용된다.

![](img-0c92c3d8.png)

![](img-77135502.png)

- <strong>기저선 보정 및 정규화</strong>: DC drift 제거, 파형 정렬, 진폭 스케일링.
- <strong>파생 신호 계산</strong>:

  - 1차 미분: 상승속도(VPG)
  - 2차 미분: 혈관 탄성 지표(SDPPG, b/a, d/a 등) 계산.

![](img-2fd781eb.png)

![](img-b9384ad2.png)

- <strong>잡음 제거</strong>: 움직임·호흡·환경광 영향 제거를 위해 적응필터, 주성분분석(PCA), 독립성분분석(ICA) 등이 사용됨

#### (2) 시간영역 분석 (Time-Domain Analysis)

- 주로 <strong>맥파의 형태적 특징</strong>을 이용한다.

  - 상승시간, 맥파 폭, 진폭비, dicrotic notch 시점 등.
- <strong>맥파 간 지연(Pulse Arrival Time, PAT)</strong> 또는 전달시간(Pulse Transit Time, PTT)을 통해 혈압과 동맥 강직도를 추정할 수 있다.
- 양쪽 손이나 발에서 동시에 측정한 양측 비교 분석(Bilateral Comparison)으로 말초혈관 질환(PAD) 진단 가능

#### (3) 주파수영역 분석 (Frequency-Domain Analysis)

- PPG의 주파수 스펙트럼은 <strong>심박 리듬(≈1 Hz)</strong>, 저주파 혈관성분(0.04–0.4 Hz)을 포함한다.
- 푸리에 변환(FFT)으로 진폭·위상 스펙트럼 계산.
- 파워 스펙트럼 밀도(PSD)와 <strong>Welch 방법</strong>을 통해 평균 주파수 성분을 구한다.
- 최근에는 <strong>AR, MA, ARMA 모델</strong> 및 <strong>SVD 기반 MUSIC 알고리즘</strong>과 같은 고급 스펙트럼 분석 기법도 사용된다

#### (4) 시·주파수 분석 (Time-Frequency Analysis)

- 신호를 시간과 주파수 축에서 동시에 분석한다.
- <strong>STFT(Short-Time Fourier Transform)</strong>: 짧은 구간별 주파수 변화 관찰.
- <strong>Wavelet Transform (CWT, DWT)</strong>:

  - 비정상 신호나 순간적 사건(예: 맥파 왜곡, 하이퍼이미아 반응)을 검출하는 데 유리.
  - 시간-주파수 해상도의 trade-off 없이 국소적 필터링 가능.
  - MATLAB 등의 툴에서 Morlet, Daubechies, Haar 등 다양한 웨이브릿이 사용됨

#### (5) 머신러닝과 딥러닝 (Machine Learning & Deep Learning)

- <strong>고전적 기법</strong>: SVM, 랜덤포레스트, KNN 등으로 PPG 품질 평가·분류·회귀 수행.
- <strong>딥러닝 기법</strong>: CNN, LSTM, Autoencoder, GRU 등으로 혈압·혈당·스트레스·부정맥 예측에 활용.
- <strong>신호 품질 평가(QA)</strong>: 나쁜 품질의 PPG 세그먼트를 자동 검출하는 네트워크도 개발됨

#### (6) 비선형 분석 (Nonlinear Analysis in Phase Space)

- 위상공간 임베딩(Phase-Space Embedding)으로 신호를 다차원 궤적 형태로 변환.
- PPG 파형을 2D 또는 3D 공간상의 ‘Attractor’로 표현하여 맥파 패턴, 주기성, 복잡도 등을 분석함.
- <strong>Takens’ Theorem</strong>을 기반으로 한 <strong>대칭 투영(Symmetric Projection)</strong> 기법이 사용됨.
- 심혈관계의 <strong>동적 안정성 및 비선형성</strong>을 시각화 가능

#### (7) 생리적 파라미터 추정 (Estimating Physiological Parameters)

- <strong>혈압</strong>: ECG–PPG 간 지연(PAT/PTT) 분석으로 예측.
- <strong>호흡률</strong>: PPG의 주기적 진폭변화를 이용해 추정.
- <strong>자율신경 활성도</strong>: 저주파/고주파 성분 비율(LF/HF ratio) 분석.
- <strong>좌심실 박출시간(LVET)</strong>: 맥파 상승·하강 구간의 시간차로 계산 가능.
- <strong>혈관 탄성도</strong>: 파형의 파생지표(b/a, d/a, SDPPG slope ratio 등)로 평가.

---

### 4. PPG 신호 합성 (Signal Synthesis)

- 합성은 <strong>실제 측정이 어렵거나 비용이 큰 상황에서 가상 PPG를 생성</strong>하는 방법이다.
- 두 가지 주요 목적

  1. 임상 실험 전 <strong>시뮬레이션 기반 검증(Proof-of-Concept)</strong>
  2. <strong>Analysis-by-Synthesis</strong>: 수학적 파라미터 기반 분석.
- <strong>단계 1 – 개별 맥파 모델링</strong>:

  - 심장에서 발생한 전방파와 혈관에서 반사된 후방파의 합으로 표현.
  - 수학적 모델(가우시안, 감쇠 사인파 등) 또는 물리모델(혈류역학 기반)을 사용.
- <strong>단계 2 – 연속 신호 합성</strong>:

  - 규칙적 또는 불규칙한 맥파열로 변환.
  - 잡음, 부정맥, 리듬 불규칙성 등 현실적 요소를 포함.
- <strong>활용 사례</strong>:

  - 공개 합성 도구(Tang et al., 2020) 및 건강인 샘플 데이터베이스(Charlton et al., 2019).
  - 합성 PPG는 알고리즘 검증, 신호 품질 평가, 학습 데이터 확장에 활용됨
