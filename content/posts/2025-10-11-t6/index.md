---
title: "퀄컴의 아두이노 인수"
date: 2025-10-11T03:57:13Z
lastmod: 2025-10-11T03:59:34Z
slug: "t6"
categories: ["Development", "임베디드"]
tags: ["Arduino", "Edge Impulse", "아두이노", "퀄컴"]
tistory_id: 6
orig_link: "https://jbkimdev.tistory.com/6"
missing_images: 0
---

Qualcomm이 Arduino를 인수했으며, 이 인수를 발표하면서 <strong>Arduino UNO Q</strong>라는 새 보드를 출시했다.
Arduino는 Qualcomm의 자회사가 되었지만, 기존 Arduino 제품군 및 운영 방식은 계속 유지될 예정이라는 게 양사 설명이다.

## 주요 내용

### 인수 및 조직 변화

- Qualcomm은 이번 인수로 Arduino를 완전 자회사로 편입했다. (인수 금액은 공개되지 않음)
- 하지만 Arduino 쪽은 “비즈니스는 평소대로 계속”할 것이며, 기존 제품 라인이나 파트너십, 제품 지원 등이 유지된다고 발표됨.
- Qualcomm은 특히 자사의 SoC(System on Chip) 기술을 Arduino 생태계에 제공하는 역할을 하게 될 예정이라고 함.

### Arduino UNO Q

![](img-1a6aa4d1.jpg)

- “<strong>UNO Q</strong>”는 기존 Arduino UNO의 폼팩터(크기/모양)를 유지하면서도, <strong>독립 실행 가능한 Linux 기반 싱글보드 컴퓨터</strong> 기능을 갖춘 보드다.
- 하드웨어 구조는 “듀얼 브레인(dual brain)” 아키텍처로 설계되었다. 즉, Linux를 구동하는 Qualcomm Dragonwing 칩 + 실시간 동작을 처리하는 STM32 마이크로컨트롤러를 함께 사용하는 방식.

  - 메인 칩: [Qualcomm Dragonwing <strong>QRB2210</strong>](https://www.qualcomm.com/products/internet-of-things/robotics-processors/qrb2210)

    - 64비트 Arm Cortex-A53 코어 4개 (최대 2GHz)
    - 그래픽 처리기(Adreno GPU), 이미지 신호 처리기(ISP) 포함
  - 메모리 / 저장장치: 기본형은 2 GB LPDDR4 + 16 GB eMMC (추후 4 GB / 32 GB 모델도 출시 예정)
  - 연결성: 듀얼 밴드 Wi-Fi 5, Bluetooth 5.1 등
  - 마이크로컨트롤러: STMicro <strong>STM32U585</strong>

    - Cortex-M33 코어 1개 (최대 160 MHz)
    - 768 kB SRAM, 2 MB 플래시메모리
  - 인터페이스:

    - 기존 Arduino UNO 핀 헤더와 호환
    - 보드-투-보드(board-to-board) 고밀도 커넥터 (확장용 캐리어 보드 연결용)
    - USB Type-C 포트 (비디오 출력, 카메라 입력 등)
    - 다양한 일반 입출력(GPIO), ADC, PWM, I²C, SPI, UART, CAN 등
  - 기타: RGB LED, LED 매트릭스, 버튼, 원격 디버깅 커넥터 등 포함
- <strong>주요 사양 요약</strong>
- <strong>개발 환경 / 소프트웨어</strong>

  - 새롭게 발표된 <strong>Arduino App Lab</strong>이라는 통합 개발 환경(IDE)이 제공됨.

    - microcontroller 쪽 코딩(전통적인 Arduino 스케치)
    - 프로세서(Linux) 쪽 개발 (Python 등)
    - AI / 머신러닝 모델 통합 개발
    - <strong>Edge Impulse</strong>와 통합되어, 미리 훈련된 모델 사용 또는 사용자 맞춤 모델 구현 가능
  - 사용 모드

    - USB로 PC에 연결해 개발하는 전통적 모드
    - 완전 독립 실행 모드 (모니터, 키보드, 마우스를 연결해 App Lab을 UNO Q에서 직접 실행)
  - 오픈 소스 약속

    - 소프트웨어: GPLv3 또는 Mozilla Public License 적용
    - 하드웨어 설계도·스키마: Creative Commons Attribution-ShareAlike 4.0 라이선스로 공개
    - 덕분에 제3자가 설계 복제, 파생 제품 제작 가능
- <strong>출시 및 가격</strong>

  - 2 GB / 16 GB 모델: $44 (Arduino 공식몰 및 리셀러 통해 주문 가능), 배송은 10월 25일부터 시작 예정
  - 4 GB / 32 GB 모델: 11월 주문 개시 예정, 가격은 $59이며 연말까지 배송 목표

## 나의 생각

- 퀄컴이 Edge Impuse와 아두이노를 인수함에 따라 사용자는 퀄컴칩 + ST 마이크로의 MCU 가 결합된 보드를 사용하게 됨
- 이것의 의미는 임베디드 환경에서도 AI를 사용하게 되는 엣지 AI 응용이 많이 나오게 될 듯 함.
- 이젠 Arduino가 단순한 MCU 기반 보드에서 <strong>Linux 기반 AI/엣지 컴퓨팅 플랫폼</strong>으로 진화.
- Qualcomm의 SoC와 결합해 <strong>고성능·저전력 하이브리드 보드</strong> 라인업 확장.
- 기존 Arduino 사용자에게는 <strong>UNO 호환성 유지</strong>, 신규 개발자에게는 <strong>AI·IoT 애플리케이션 진입장벽 완화</strong> 효과.
- 향후 <strong>AIoT, 로봇, 스마트센서, 임베디드 학습</strong> 분야에서 강력한 경쟁력을 가질 것으로 예상됨.
