---
title: "유용한 툴 – IO Ninja"
date: 2010-07-14T08:31:48Z
lastmod: 2013-06-07T14:07:45Z
slug: "1629"
categories: ["Development", "Tool"]
tags: ["wireshark 패킷분석기 packet capture TCP/IP", "IO-Ninja", "Serial", "tcp", "tibbo", "udp"]
wp_id: 1629
orig_link: "http://openmicrolab.com/%ec%9c%a0%ec%9a%a9%ed%95%9c-%ed%88%b4-io-ninja/"
missing_images: 3
---

이 툴은 Tibbo ([www.tibbo.com](http://www.tibbo.com/))에서 제공을 하는 Serial, TCP, UDP 전송기능 및 Wireshark의 packet capture 기능이 통합되어 있는 툴입니다. Packet capture를 위해서는 Wireshark 처럼 WInpcap을 사용을 합니다.
원래는 개인용으로 30불에 판매를 하는 툴인데, Evaluation 버젼은 [http://tibbo.com/downloads/ninja.html](http://tibbo.com/downloads/ninja.html%20) 에서 다운로드 가능합니다. 사용기간이 지나도 “Continue evaluation”버튼을 누르면 계속 사용이 가능합니다.
<em>(원본 이미지 유실)</em>
저 같은 경우는 TCP 테스트의 경우에는 [Socket tester](http://liketheocean.tistory.com/entry/%EC%9C%A0%EC%9A%A9%ED%95%9C-%ED%88%B4-Socket-Tester)를 사용을 하고, UDP를 테스트를 할때 이툴을 사용합니다. 물론 packet을 capture 할때는 Wireshark를 사용합니다. 사용법은 매우 간단한데, 프로그램을 실행시킨후 New Session에서 원하는 통신방식을 클릭하고, IP와 port를 설정을 하면 됩니다.
즉 TCP client의 경우는 Connection Socket을 선택을 하고,TCP server의 경우 Listener Socket을 선택, UDP의 경우 UDP Socket을 선택을 하면 됩니다.
<em>(원본 이미지 유실)</em>
예를 들어 UDP Socket을 선택을 한 경우 Local에는 자신이 바인딩할 port를 입력을 하고, Remote에는 통신을 할 peer의 IP 및 Port number를 입력을 하고, 번개모양의 아이콘을 클릭하면 됩니다.
데이터는 아래창에 입력을 한후 send를 하면 됩니다.
<em>(원본 이미지 유실)</em>

아래 파일을 받아서 설치…cfile3.uf.1334E54B4DDA1EF419D59A.zip
