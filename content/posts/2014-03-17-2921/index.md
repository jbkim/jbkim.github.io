---
title: "SPI of Arduino"
date: 2014-03-17T09:50:04Z
lastmod: 2014-03-17T09:50:44Z
slug: "2921"
categories: ["Arduino", "Open Source Hardware"]
tags: ["Arduino", "아두이노", "SPI"]
wp_id: 2921
orig_link: "http://openmicrolab.com/spi-of-arduino/"
missing_images: 0
---

### SPI of Arduino

<table>
<thead>
<tr>
	<th>Arduino</th><th>MOSI</th><th>MISO</th><th>SCK</th>
</tr>
</thead>
<tbody>
<tr>
	<td>Uno</td><td>D11 or ICSP4</td><td>D12 or ICSP1</td><td>D13 or ICSP3</td>
</tr>
<tr>
	<td>Mega2560</td><td>51 or ICSP4</td><td>50 or ICSP1</td><td>52 or ICSP3</td>
</tr>
<tr>
	<td>Leonardo</td><td>ICSP4</td><td>ICSP1</td><td>ICSP3</td>
</tr>
<tr>
	<td>Due</td><td>ICSP4</td><td>ICSP1</td><td>ICSP3</td>
</tr>
</tbody>
</table>

> SPI 신호들은 ICSP핀이나 보드의 우측 상단(AREF 있는 쪽)에 같이 연결된 경우도 있으나, 그렇지 않은 경우도 있다. 그러므로 SPI를 사용하는 쉴드를 디자인 할 경우 라우팅을 쉽게하기 위해 한쪽만 SPI를 사용하려면 ICSP핀 쪽에만 연결을 하면 된다.
