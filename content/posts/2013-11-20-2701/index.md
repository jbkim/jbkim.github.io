---
title: "Transformer없이 이더넷 구현하기"
date: 2013-11-20T11:14:11Z
lastmod: 2013-11-20T11:14:11Z
slug: "2701"
categories: ["Network"]
tags: ["Ethernet", "Ethernet PHY"]
wp_id: 2701
orig_link: "http://openmicrolab.com/transformer%ec%97%86%ec%9d%b4-%ec%9d%b4%eb%8d%94%eb%84%b7-%ea%b5%ac%ed%98%84%ed%95%98%ea%b8%b0/"
missing_images: 1
---

일반적으로 이더넷 응용에서는 PHY의 출력단에 트랜스포머가 필요하다. 하지만 길이가 짧은 경우나 특별한 응용의 경우 트랜스포머를 사용하지 않고 구현이 가능하다. 이 때는 TX+-, RX+- 신호에 DC 커플링 캐패시터 33nF를 연결을 한다.

\[wpdm\_file id=6\]

사실 이 내용보다는 IEEE802.3에서 요구하는 PHY signal의 형태가 다른 문서에서는 볼 수 없어서 귀중한 자료…

<em>(원본 이미지 유실)</em>
