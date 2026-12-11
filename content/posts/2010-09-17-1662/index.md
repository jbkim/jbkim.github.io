---
title: "오실레이터, 크리스탈 가이드"
date: 2010-09-17T05:14:59Z
lastmod: 2013-06-07T14:04:50Z
slug: "1662"
categories: ["Infomation", "Development"]
tags: ["Gain margin", "MCU", "게인마진", "오실레이터", "크리스탈"]
wp_id: 1662
orig_link: "http://openmicrolab.com/%ec%98%a4%ec%8b%a4%eb%a0%88%ec%9d%b4%ed%84%b0-%ea%b0%80%ec%9d%b4%eb%93%9c/"
missing_images: 1
---

임베디스시스템에서 사용을 하는 모든 MCU에는 클럭 입력이 있습니다.

이 클럭은 사람으로 치면 심장과도 같은 존재입니다. 이게 없으면 MCU가 동작을 할 수 없겠죠. 일반적으로 클럭 입력으로 오실레이터나 크리스탈을 사용을 합니다.

이 둘의 차이는 크리스탈은 MCU의 발진 회로에 의해 동작을 하고, 오실레이터는 자체 전원입력을 받아서 독립적으로 동작을 하며, 일반적으로 크리스탈의 단가가 낮기 때문에 가능하면 크리스탈을 사용을 합니다. 대부분의 개발자들이 MCU의 datasheet에서 가이드하는 내용대로 디자인을 하는데, ST micro에서 좋은 가이드 문서가 있어서 한번 확인해 봤습니다.

<em>(원본 이미지 유실)</em>

- <strong>Rf</strong> : 피드백 저항, MCU에 따라서 이게 안에 없어서, 밖에다 연결을 해야 하는 경우도 있습니다. 주파수에 따라서 저항값이 달라집니다.



- <strong>Rext</strong>: 이건 OSC\_OUT쪽에 연결하여 전류를 제한합니다.



- <strong>Cs</strong> : 기생저항으로 PCB 패턴등으로 약 10pF정도로 생각하면 됩니다.



- <strong>CL1, CL2</strong>: 크리스탈 제조사에서 결정하는 값입니다.



Gain margin은 몰랐던 개념인데 한번 꼼꼼히 읽어볼 만합니다.

cfile8.uf.120575204C92F8904A5EDE.pdf

[<strong>ST 홈페이지에서 문서 다운로드</strong>](http://www.st.com/stonline/products/literature/an/15287.pdf)
