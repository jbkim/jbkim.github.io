---
title: "광전용적맥파(Photoplethysmography)란?"
date: 2025-10-05T03:34:08Z
lastmod: 2025-10-08T11:17:02Z
slug: "t1"
categories: ["HealthCare", "PPG"]
tags: ["Masimo", "PPG"]
tistory_id: 1
orig_link: "https://jbkimdev.tistory.com/1"
missing_images: 0
---

Photoplethysmography - 줄여서 PPG라고 부르는데, 한글로는 광전용적맥파라고 부름.

같은 이름의 책이 있는데, PPG에 대한 기술적인 내용과 신호처리에 대한 내용이 있어서 이 책의 내용을 요약해서 정리하려고 한다.

![ppg\_book.png](ppg_book-1f0491be.png)

### 📘 Chapter 1 요약: Introduction to Photoplethysmography

<strong>저자: Panicos A. Kyriacou</strong>

---

#### 1.1 Photoplethysmography (PPG)의 원리

- PPG는 <strong>광학 기반, 비침습적 측정 기술</strong>로 피부를 통해 빛을 조사하고 반사/투과되는 빛을 검출하여 <strong>혈액량의 변화를 파악</strong>한다.
- 파형은 크게 두 성분으로 나눔:

  - <strong>AC 성분</strong>: 심장 박동과 동기화된 맥파 → 맥박수, 심혈관계 변화를 반영.
  - <strong>DC 성분</strong>: 혈관 및 조직의 기저 혈류량과 관련된 저주파 성분.
- 장점: 간단하고 저비용, 실시간 측정 가능, 휴대성과 웨어러블에 적합.

---

#### 1.2 Photoplethysmography의 역사

- <strong>1930년대</strong>: Hertzman이 처음으로 광학적 혈류 측정을 보고.
- <strong>1940~50년대</strong>: 연구자들이 <strong>손가락, 귓불</strong>에서 PPG 신호를 기록하며 혈류 연구에 적용.
- <strong>1970년대</strong>: Aoyagi가 PPG와 Beer–Lambert 법칙을 기반으로 <strong>산소포화도 측정(SpO₂) 원리</strong>를 개발 → <strong>펄스옥시미터의 탄생</strong>.
- <strong>1980~90년대</strong>: 마취, 중환자 관리 등 임상 표준으로 확산. 그러나 움직임/노이즈 문제 발생.
- <strong>1990년대 후반</strong>: [Masimo](https://www.masimo.com/)사의 <strong>Signal Extraction Technology (SET®)</strong> 도입 → 움직임/정맥혈 간섭 보정, 임상적 신뢰도 향상.
- <strong>2000년대 이후</strong>: 웨어러블 디바이스, 스마트워치 등에서 광범위하게 사용. 산소포화도 외에도 스트레스, 혈압, 혈류역학 분석 등 다양한 응용 확대 .

---

#### 1.3 Chapter Overview

- 이 책은 <strong>PPG의 과학적 원리, 기술, 신호 처리, 임상 및 헬스케어 응용</strong>을 포괄적으로 다룸.
- 1장은 기본 개념과 역사를 정리하며, 이후 챕터는 다음을 다룸:

  - <strong>Chapter 2</strong>: PPG 신호의 기원과 이론적 배경 (Beer–Lambert 법칙, 광-조직 상호작용).
  - <strong>Chapter 3</strong>: PPG 기술 – 광학/전자 구성요소, 단일 및 다중 파장 장치 설계.
  - <strong>Chapter 4</strong>: 신호 처리 및 합성 – 전처리, 시간/주파수 분석, ML 기법.
  - <strong>Chapter 5 이후</strong>: 산소포화도, 혈류, 말초혈관 질환, 동맥강직도, 자율신경 평가, 임상 및 웨어러블 응용, 새로운 연구방향 .

---

✅ <strong>요약</strong>

- PPG는 단순한 기술이지만, <strong>맥박, 산소포화도, 혈압, 자율신경계 지표 등</strong> 다양한 생리학적 정보를 제공.
- 기술 발전(예: SET®)과 웨어러블 확산으로 의료·헬스케어 분야에서 중요성이 크게 증가.
