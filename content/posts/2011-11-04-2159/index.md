---
title: "Fritzing 라이브러리 만들기"
date: 2011-11-04T11:53:09Z
lastmod: 2019-03-15T03:44:25Z
slug: "2159"
categories: ["Open Source Hardware"]
tags: ["아두이노", "mbed", "wiz820io", "Fritzing", "fritzing 라이브러리 만드는 법"]
wp_id: 2159
orig_link: "http://openmicrolab.com/fritzing-%eb%9d%bc%ec%9d%b4%eb%b8%8c%eb%9f%ac%eb%a6%ac-%eb%a7%8c%eb%93%a4%ea%b8%b0/"
missing_images: 3
---

Frtizing이라는 툴을 지난번에 소개한 적이 있다. [독일의 오픈 소스툴](http://liketheocean.tistory.com/159)
이 툴을 직접 사용을 해봤는데, 실제 피지컬한 보드를 가지고 설계를 하는 듯한 느낌이 있고 이것을 다시 회로로 변환을 해주는 것이 흥미롭다. 전자공학을 하는 초보자들에게는 좋은 툴인 동시에 이미 많이 개발된 파트 라이브러리 덕에 문서 작업에 유용하게 쓰일 수 있다.
이미 아두이노, 아두이노 이더넷 쉴드, Xbee, mbed…등등의 파트들이 제작이 되어 있다.

<em>(원본 이미지 유실)</em>

자신만의 라이브러리를 만들여면 이미지 작업을 해야하는데, 이미 만들어 놓은 라이브러리를 수정해서 사용하면 좀 편하다. 이미지 파일은 벡터기반의 SVG포맷으로 만들어야 한다. 따라서 오픈 소스 툴인 [InkScape](http://inkscape.org/)를 사용하던지 상용툴인 어도비사의 일러스트레이터를 사용해야 한다. 구체적인 정보: [http://fritzing.org/learning/tutorials/creating-custom-parts/](http://fritzing.org/learning/tutorials/creating-custom-parts/)

필자가 만들어본 WIZ820io Fritzing 라이브러리

<em>(원본 이미지 유실)</em>

아두이노 보드와 연결된 WIZ820io 회로

<em>(원본 이미지 유실)</em>
