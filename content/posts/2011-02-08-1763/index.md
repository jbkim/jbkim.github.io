---
title: "W7100 TCP loopback"
date: 2011-02-08T04:20:32Z
lastmod: 2013-06-07T14:10:51Z
slug: "1763"
categories: ["Wiznet"]
tags: ["SDCC", "iMCU design contest", "iMCU W7100", "Loopback", "W7100", "WIZNET", "위즈네트"]
wp_id: 1763
orig_link: "http://openmicrolab.com/w7100-tcp-loopback/"
missing_images: 1
---

[위즈네트](http://www.wiznet.co.kr/)의 [W7100](http://www.wiznet.co.kr/Sub_Modules/en/product/Product_Detail.asp?cate1=5&cate2=40&cate3=41&pid=1001)을 이용한 loopback소스입니다.

cfile10.uf.1564FB4D4D50CCD605E1B3.zip

W7100이 8051기반인데 많이 사용하는 Keil 컴파일러 대신에 [SDCC](http://liketheocean.tistory.com/entry/무료-8051-컴파일러-SDCC) 를 사용했습니다.
사용된 소스는 [iMCU design contest](http://www.circuitcellar.com/iMCU/)에 출품한 Clayton Gumbrel([clayton@gumbrell.net](mailto:clayton@gumbrell.net))의 [Remote Finger](http://www.circuitcellar.com/iMCU/winners/HM/003198.html)소스를 수정했습니다.

수정 내용은 소스를 간단하게 하기 위해 UART를 인터럽트를 사용하지 않는 루틴으로 바꾸고, application code는 제거를 하고 TCP loopback 코드를 포팅햇습니다.

아래 사진은 [SDCC](http://liketheocean.tistory.com/entry/무료-8051-컴파일러-SDCC)로 컴파일을 하고 나서 WizISP로 W7100EVB에 코드를 다운로드한 후 ping을 한 것을 캡쳐한 그림입니다.
<em>(원본 이미지 유실)</em>

[Circuit Cellar](http://www.circuitcellar.com/)의 project editor인 David Tweed가 쓴 iMCU W7100 article 첨부 합니다.
cfile30.uf.1775AE594D50C35C269DDB.pdf
