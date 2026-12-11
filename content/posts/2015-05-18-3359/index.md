---
title: "MX 레코드"
date: 2015-05-18T09:02:36Z
lastmod: 2021-03-08T03:16:50Z
slug: "3359"
categories: ["Infomation"]
tags: ["MX 레코드", "구글 앱스 MX 레코드 값", "이메일"]
wp_id: 3359
orig_link: "http://openmicrolab.com/mx-%eb%a0%88%ec%bd%94%eb%93%9c/"
missing_images: 0
---

MX 레코드는 사용자의 메일 계정을 호스팅하는 서버로 메일을 전송하는 도메인에 연결된 DNS 설정이다. 이 설정은 도메인 호스트가 관리하며, 메일이 제대로 전송되도록 하기 위해 일반적으로 여러 개의 서버에 레코드를 만든다. 이렇게 하는 이유는 서버 하나가 다운되더라도 메일이 다른 서버로 라우팅하기 위해서인데, 10, 20, 30 등의 값을 사용하여 우선순위를 부여하며, 숫자가 작을수록 우선순위가 높다.

### Google Apps MX 레코드 값

<table>
<tbody>
<tr>
<th>이름/호스트/별칭</th>
<th>TTL*(Time To Live)</th>
<th>레코드 유형</th>
<th>우선순위</th>
<th>값/응답/목적지</th>
</tr>
<tr>
<td>공백 또는 @</td>
<td>3,600</td>
<td>MX</td>
<td>1</td>
<td>ASPMX.L.GOOGLE.COM</td>
</tr>
<tr>
<td>공백 또는 @</td>
<td>3,600</td>
<td>MX</td>
<td>5</td>
<td>ALT1.ASPMX.L.GOOGLE.COM</td>
</tr>
<tr>
<td>공백 또는 @</td>
<td>3,600</td>
<td>MX</td>
<td>5</td>
<td>ALT2.ASPMX.L.GOOGLE.COM</td>
</tr>
<tr>
<td>공백 또는 @</td>
<td>3,600</td>
<td>MX</td>
<td>10</td>
<td>ALT3.ASPMX.L.GOOGLE.COM</td>
</tr>
<tr>
<td>공백 또는 @</td>
<td>3,600</td>
<td>MX</td>
<td>10</td>
<td>ALT4.ASPMX.L.GOOGLE.COM</td>
</tr>
</tbody>
</table>
