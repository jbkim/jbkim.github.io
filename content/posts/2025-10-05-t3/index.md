---
title: "PPG 책요약 - 3장"
date: 2025-10-05T12:36:52Z
lastmod: 2025-10-08T11:16:50Z
slug: "t3"
categories: ["HealthCare", "PPG"]
tags: ["PPG"]
tistory_id: 3
orig_link: "https://jbkimdev.tistory.com/3"
missing_images: 0
---

## 📘 Photoplethysmography Technology

<strong>저자: Karthik Budidha & Panicos A. Kyriacou</strong>

---

### 1. 서론

PPG 기술은 1930년대의 단순 광검출 방식에서 출발해, 현재는 <strong>LED, 포토다이오드, ADC, 신호처리 회로가 통합</strong>된 초소형 시스템으로 발전했다. 이 장에서는 PPG 시스템을 구성하는 주요 전자·광학 블록의 구조와 설계 원리를 다룬다.
기본적으로 단일 파장(one-wavelength) 시스템을 중심으로 설명하고, 이후 다중 파장(multi-wavelength) 시스템으로 확장한다.

---

### 2. 단일 파장 PPG 시스템 구성

<strong>주요 구성요소</strong>

- LED (광원, emitter)
- Photodiode (검출기, detector)
- Emitter Driver (전류 제어 회로)
- Transimpedance Amplifier (TIA)
- Signal Conditioning Filters
- Amplifier
- Analog-to-Digital Converter (ADC)

이 구조는 다음 순서로 동작한다.
빛 방출 → 조직 투과 또는 반사 → 포토전류 변환 → 신호 증폭 및 필터링 → 디지털 변환

---

### 3. 구성 블록별 원리

#### (1) 광학부 – Emitter와 Detector

- <strong>Emitter (LED)</strong>

  - PPG의 광원으로 사용되며, p–n 접합에서 전자의 재결합으로 광자를 방출한다.
  - 파장 선택 기준

    - <strong>660 nm (적색)과 940 nm (근적외선)</strong>: <strong>산소포화도(SpO₂) 측정용</strong>
    - <strong>540 nm (녹색): 심박수 측정용</strong>
  - FWHM(Full Width at Half Maximum)이 20 nm 이하인 좁은 대역 LED가 이상적이다.
- <strong>Photodiode (Detector)</strong>

  - 검출된 빛을 전류로 변환한다.
  - 반사형 또는 투과형 구조에 따라 빛의 경로가 달라진다.
  - 높은 감도, 빠른 응답속도, 파장 일치성이 중요하다.

---

#### (2) Emitter Driver

- LED는 전류 구동 소자이므로 일정한 전류를 안정적으로 공급해야 한다.
- 전류 제어 회로가 불안정하면 신호 왜곡과 LED 과열이 발생할 수 있다.

---

#### (3) Transimpedance Amplifier (TIA)

- 포토다이오드에서 생성된 미세 전류(μA 단위)를 전압으로 변환한다.
- 변환식: Vout = –Iin × Rf
- 피드백 저항 Rf는 감도와 대역폭을 결정하며, 너무 크면 잡음이 커지고 너무 작으면 신호가 약해진다.

---

#### (4) 신호 컨디셔닝 (Signal Conditioning)

- TIA 출력에는 고주파 노이즈와 전원 간섭이 포함되어 있다.
- 이를 제거하기 위해 <strong>밴드패스 필터를 사용</strong>한다.

  - <strong>고역 차단 주파수: 약 10~40 Hz</strong>
  - <strong>저역 차단 주파수: 약 0.1~0.4 Hz</strong>
- AC 성분은 맥박 주기를 반영하고, DC 성분은 조직의 기저 혈류를 나타낸다.
- <strong>일반적으로 2차 Butterworth 필터(Sallen-Key 구성)가 사용</strong>된다.

---

#### (5) 아날로그-디지털 변환 (ADC)

- 아날로그 전압을 디지털로 변환한다.
- 주요 고려 요소

  1. 분해능(Resolution) – 비트 수가 높을수록 정밀
  2. 양자화 오차(Quantization Error) – 입력값과 디지털 표현값의 차이
  3. 샘플링 주파수(fs) – <strong>신호 주파수의 최소 2배 이상(나이퀴스트 기준)</strong>
- <strong>Sigma-Delta형 ADC가 고선형성과 저잡음 특성으로 PPG에 적합하다 (16~24비트).</strong>

---

### 4. 다중 파장 시스템

- 여러 파장(녹색, 적색, 근적외선)을 순차적으로 구동해 각 파장별 신호를 분리 측정한다.
- 구성요소

  - 다중 LED 드라이버
  - 포토다이오드 배열
  - 샘플-앤-홀드 증폭기(Sample and Hold Amplifier, SHA)
  - 다중화 회로(Multiplexer / Demultiplexer)
- SHA의 커패시터 용량이 너무 크면 신호가 평활화되고, 너무 작으면 톱니형 노이즈가 생긴다.
  최적값은 약 100 nF이다.

---

### 5. 미래 동향

- 반도체 및 통신 기술 발전으로 소형·저전력·고감도·저비용 PPG 센서가 빠르게 개발되고 있다.
- 대표적인 상용 통합 모듈

  - TI AFE4410 (통합형 아날로그 프론트엔드)
  - Maxim MAX30102, MAX86150 (심박·SpO₂ 측정용)
  - Osram SFH7070, SFH7072 (LED + PD 일체형 칩)
- 향후에는 다중 스펙트럼 기반 비침습 혈액 성분 분석(Hb, HbA1c 등)으로 응용이 확장될 전망이다.
