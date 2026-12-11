---
title: "SDCC  putchar 버그 수정"
date: 2011-06-01T08:13:29Z
lastmod: 2011-06-01T08:13:29Z
slug: "1836"
categories: ["Open Source Hardware"]
tags: ["8051", "SDCC", "printf", "W7100A", "무료컴파일러"]
wp_id: 1836
orig_link: "http://openmicrolab.com/sdcc-putchar-%eb%b2%84%ea%b7%b8-%ec%88%98%ec%a0%95/"
missing_images: 0
---

지난번 포스팅때 [8051 무료 컴파일러인 SDCC](http://liketheocean.tistory.com/83)를 소개했었고, 이를 이용해서 [W7100 TCP loopback 코드까지](http://liketheocean.tistory.com/84)만들어 봤었다.
이미 그때도 printf가 잘 안되어서 이상하다고 했었는데, 이번에 telnet 코드를 포팅하면서 문제를 해결했다.
문제는 SDCC 컴파일러가 제대로 C 코드를 ASM으로 변환을 해주지 못하는게 원인… 역시 무료 컴파일러라서 그런가???

void putchar (char c)
{
SBUF = c;
while(!TI);
TI = 0;
}

위 putchar 함수가 어셈으로 변환된 코드를 보니 TI = 0 을 CLR TI 로 변환을 하지 않네요.
그래서 다음과 같이 inline assembler를 사용해서 수정을 하니 잘 동작을 합니다.

void putchar (char c)
{
SBUF = c;
while(!TI);
\_\_asm
clr TI
\_\_endasm;
}

W7100A에 telnet server code를 SDCC로 포팅한 코드로 첨부.

cfile29.uf.181ED1344DE5F44423398E.zip
