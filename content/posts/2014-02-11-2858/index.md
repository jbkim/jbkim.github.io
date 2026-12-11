---
title: "TCP, UDP 포트 넘버"
date: 2014-02-11T09:06:07Z
lastmod: 2014-02-11T09:06:35Z
slug: "2858"
categories: ["Infomation", "Development", "Network"]
tags: ["tcp", "IANA", "UDP 포트 넘버", "Well-known port number", "포트넘버 등록"]
wp_id: 2858
orig_link: "http://openmicrolab.com/tcp-udp-%ed%8f%ac%ed%8a%b8-%eb%84%98%eb%b2%84/"
missing_images: 0
---

TCP, UDP의 포트 넘버 0~1023번까지는 Well-Known Port로 불리우며 [IANA](http://www.iana.org/)에서 TCP 및 UDP 포트넘버의 일부이다. 일반적으로 포트 번호는 다음과 같이 세 가지로 나눌 수 있다.

- 0번 ~ 1023번: 잘 알려진 포트 (well-known port)
- 1024번 ~ 49151번: 등록된 포트 (registered port)
- 49152번 ~ 65535번: 동적 포트 (dynamic port)

더 자세한 정보: [http://en.wikipedia.org/wiki/List\_of\_TCP\_and\_UDP\_port\_numbers#cite\_note-IANA-1](http://en.wikipedia.org/wiki/List_of_TCP_and_UDP_port_numbers#cite_note-IANA-1)

> 따라서 응용프로그램에서 다른 포트와 충돌을 일으키지않고 사용을 하려면 49152 ~ 65535사이의 포트를 사용을 한다. 만약 Registered Port에 등록을 하려면 아래 주소에서 신청을 하면 되는데, IANA에서 심사후 등록여부를 결정한다고 한다. [http://www.iana.org/cgi-bin/usr-port-number.pl](http://www.iana.org/cgi-bin/usr-port-number.pl)
