---
title: "Intel Hex 파일 포맷"
date: 2017-02-06T03:14:38Z
lastmod: 2017-02-06T05:21:29Z
slug: "3887"
categories: ["Infomation", "Development"]
tags: ["Hex", "intel hex"]
wp_id: 3887
orig_link: "http://openmicrolab.com/intel-hex-%ed%8c%8c%ec%9d%bc-%ed%8f%ac%eb%a7%b7/"
missing_images: 0
---

Intel hex파일 포맷은 다음과 같은 형태이다.

```
:llaaaatt[dd...]cc
```

- <strong>:</strong> 콜론은 레코드의 시작을 의미
- <strong><em>ll</em></strong> 데이터의 길이 – 2 바이트
- <strong><em>aaaa</em></strong> 어드레스
- <strong><em>tt</em></strong> 레코드의 타입
  <strong>00</strong> – data record
  <strong>01</strong> – end-of-file record
  <strong>02</strong> – extended segment address record
  <strong>04</strong> – extended linear address record
  <strong>05</strong> – start linear address record (MDK-ARM only)
- <strong><em>dd</em></strong> 데이터
- <strong><em>cc</em></strong> 체크섬. 계산은 레코드의 값을 모두 더하고 2의 보수를 취한다.

```
:020000040000FA
```

예를 들어 위와 같은 경우

- <strong>02</strong> 데이터 사이즈는 2
- <strong>0000</strong> 어드레스
- <strong>04</strong> extended linear address record
- <strong>0000</strong> upper 16 bits of the address.
- <strong>FA</strong> 체크섬 01h + NOT(02h + 00h + 00h + 04h).

End of File의 레코드는 다음과 같다.

```
:00000001FF
```

<strong>참고</strong>

- [https://ko.wikipedia.org/wiki/%EC%9D%B8%ED%85%94\_HEX](https://ko.wikipedia.org/wiki/%EC%9D%B8%ED%85%94_HEX)
- [http://www.keil.com/support/docs/1584/](http://www.keil.com/support/docs/1584/)
