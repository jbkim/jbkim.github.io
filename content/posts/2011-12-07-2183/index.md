---
title: "Ethernet 시스템 Layout guide"
date: 2011-12-07T10:04:53Z
lastmod: 2013-06-07T14:06:11Z
slug: "2183"
categories: ["Development", "Network"]
tags: ["Ethernet", "Ethernet PHY", "layout guide"]
wp_id: 2183
orig_link: "http://openmicrolab.com/ethernet-%ec%8b%9c%ec%8a%a4%ed%85%9c-layout-guide/"
missing_images: 0
---

임베디드 시스템에서 Ethernet은 물리적으로 <strong>Ethernet Controller + Magnetic + RJ45</strong>로 이루어 진다.
Ethernet Controller는 다시 <strong>Etherent MAC + PHY</strong>로 구성이 되는데, Ethernet MAC의 경우 최근 MCU에 들어가 있는 경우가 많고 MAC/PHY칩으로 존재하기도 한다.
Magnetic의 경우 코일이 감겨진 transformer를 얘기하는데 RJ45잭 안에 이 Magnetic이 들어가 있는 경우 흔히 MagJack이라고 불리운다. 사실 MagJack은 [BelFuse](http://www.belfuse.com/ProdList-MagJack.asp?pPrLinID=3&pPrLin=MagJack%20Connector%20Modules&pCat=ALL&pRCM=Y&pReset=Y&pOrder=BelPartNumber)사의 trade mark이다. PoE를 지원하는 MagJack의 경우 이전 [포스트](http://liketheocean.tistory.com/166)를 참고.
임베디드 시스템에서 Ethernet의 하드웨어를 구현시 PCB 레이아웃을 할때는 PHY의 뒷단 부터는 신호의 무결성을 위해
신경을 써야 한다. 대부분 PHY칩 업체의 가이드를 따르면 되며, 모든 벤더들의 가이드 역시 대동소이하다.

<strong>Micrel사의 디자인 가이드</strong>

cfile4.uf.206119494EDEFD94288766.pdf

<strong>Davicom사의 디자인 가이드</strong>
cfile9.uf.15635D494EDEFD94263063.pdf
<strong>IC Plus사의 디자인 가이드</strong>

cfile3.uf.186107494EDEFD9528439C.pdf
<strong>Reaktek 사의 디자인 가이드</strong>

cfile24.uf.127843494EDEFD95061C16.pdf
