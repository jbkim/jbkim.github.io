---
title: "RTS/CTS flow control"
date: 2011-03-22T06:17:04Z
lastmod: 2013-06-07T14:03:51Z
slug: "1787"
categories: ["Infomation", "Development"]
tags: ["시리얼통신", "Flow control", "RTS/CTS flow control"]
wp_id: 1787
orig_link: "http://openmicrolab.com/rtscts-flow-control/"
missing_images: 3
---

시리얼 통신에서 H/W flow control은 RTS, CTS signal을 사용을 한다.
아래 자료는 ST의 칩 데이터시트에서 가져온 내용인데, RTS/CTS flow control에 대해 쉽게 이해가 된다.

<strong><u>RTS 신호가 RX 회로쪽에 CTS 신호가 TX 회로쪽에 연결이 되어 있다는 점에 유의하자.
</u></strong>

<em>(원본 이미지 유실)</em>

<em>(원본 이미지 유실)</em>

<em>(원본 이미지 유실)</em>

<strong>1. RTS flow control</strong>
RTS 신호는 수신이 가능한 상태이면 Low로 되며, 수신이 불가능하면 High로 한다.

<strong>2. CTS flow control</strong>
TX를 하기전에 CTS 입력을 확인해서 CTS가 Low이면 데이터를 보낸다.

<strong>즉 Hardware Flow control을 사용한다면, 데이터를 보내기전에 CTS 입력(상대방의 RTS)을 확인하여 이것이 Low이면 데이터를 보내고, 데이터를 수신시에는 버퍼가 어느 정도까지 차면(buffer full) RTS를 High로 하고, 나머지 상태에서는 Low로 하면 된다.</strong>
