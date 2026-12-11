---
title: "IBIS 모델"
date: 2010-09-20T02:05:49Z
lastmod: 2013-06-07T14:04:50Z
slug: "1667"
categories: ["Infomation", "Development"]
tags: ["IBIS", "IBIS model", "IBIS 모델"]
wp_id: 1667
orig_link: "http://openmicrolab.com/ibis-%eb%aa%a8%eb%8d%b8/"
missing_images: 1
---

<strong><em>(원본 이미지 유실)</em></strong>

IBIS는 “<strong>I/O Buffer Information Specification</strong>“의 약자입니다.

IBIS는 말 그대로 반도체 칩의 입출력 핀에 대한 정보를 담고 있어서 반도체 칩의 사용자들이 PCB를 설계할 때 신호 충실도(Signal Integrity) 및 EMI/EMC 관련 시물레이션 및 디자인에 필수적인 요소입니다. 즉 회로 설계를 위한 칩의 기본적인 I/O 정보를 담고 있습니다. 물론 보드가 복잡하고 High Speed의 보드일 경우에 그리고 이것을 해석하고 시뮬레이션 할 수 있는 툴이 있을 때 가능한 얘기입니다.



1990년 초, 인텔사에서 PCI 버스에 대한 엄격한 요구사항을 내 놓기 시작하여 그 특이한 형식이 대두되고 그 이후 반도체 제조회사, EDA 및 컴퓨터 제조관련회사 등 약 35개의 회원사를 구성하여 공개적인 표준규격을 정한 것이 바로 이것이 IBIS Model입니다.



이 IBIS 모델의 특징은 다음과 같습니다.

- 반도체 칩의 I/O 버퍼 특성을 I/V관계로 나타낸다.

- 회로에 대한 정보를 숨길 수 있어, 제작사에서 IBIS Model를 공개/보급이 가능함

- Spice Model과는 달리 상용 EDA 도구와 호환성을 가짐



IBIS모델은 반도체 칩의 I/O를 기준으로 칩을 모델링한 것이기 때문에 칩 내부의 정보는 회로설계자들이 알 수 없으므로 칩 제조사의 노하우나 기술들은 비밀이 보장되는 장점이 있습니다. 그리고 시뮬레이션 시간도 SPICE모델에 비해 몇배 빠릅니다.



보다 많은 정보는 IBIS 오픈 포럼에 ==\> [http://www.eda.org/ibis/](http://www.eda.org/ibis/)

함께 보면 좋은 자료 : [고속 디지털회로의 신호충실도와 복사해석](http://www.emccenter.or.kr/emc/board/detail.jsp?c_no=004003001&b_no=26&bt_no=20)
