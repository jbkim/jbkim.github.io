---
title: "ESD 모델"
date: 2011-04-19T10:48:25Z
lastmod: 2013-06-07T14:03:50Z
slug: "1802"
categories: ["Infomation", "Development"]
tags: ["ESD", "ESD 모델", "HBM", "mm"]
wp_id: 1802
orig_link: "http://openmicrolab.com/esd-%eb%aa%a8%eb%8d%b8/"
missing_images: 5
---

HBM, MM, CDM 3가지 모델이 있으며, 각각의 테스트에 해당하는 테스트 회로와 입력 stress 파형의 조건이 다르다.
파형은 rise time (Tr), delay time(Td), 입력 전류 최대치(Ipeak) 가 각각 다르다.
아래 각각의 파형에 기준치가 기록이 되어 있다.

<strong>1. HBM (Human Body Model)</strong>

<em>(원본 이미지 유실)</em>

The HBM pulse peak current at 400 V must be 0.27 +/- 10% A

<em>(원본 이미지 유실)</em>

Three examples of industry standards that define HBM ESD testing are JEDEC’s<em>JESD22-A114</em>, the <em>MIL-STD-883 Method 3015</em> and ESD Association’s <em>ESD STM5.1: Electrostatic Discharge Sensitivity Testing — Human Body Model</em>

<strong>2. MM (Machine Model)</strong>

<em>(원본 이미지 유실)</em>

The MM peak current at 400 V must be 5.8 +/- 20% A



<em>(원본 이미지 유실)</em>

Two examples of industry standards that define MM ESD testing are JEDEC’s <em>JESD22-A115</em> and ESD Association’s <em>ESD STM5.2: Electrostatic Discharge Sensitivity Testing — Machine Model.</em>

<strong>3. CDM (Charged Device Model)</strong>

<em>(원본 이미지 유실)</em>

The CDM peak current at 400 V must be 2.1 +/- 20% A

Two examples of industry standards that define CDM ESD testing are JEDEC’s <em>JESD22-C101</em> and ESD Association’s <em>ESD STM5.3.1: Electrostatic Discharge Sensitivity Testing — Charged Device Model</em>

<strong>4. ESD Sensitivity Classfication Levels</strong>

<strong>Table 1.</strong> ESDS Component Sensitivity Classification – Human Body Model

(Per ESD STM5.1-1998\*)



<table><br>
<tbody><br>
<tr><br>
<th><br>
<p><b>Class</b></p></th><br>
<th><br>
<p><b>Voltage Range</b></p></th></tr><br>
<tr><br>
<td><br>
<p>Class 0</p></td><br>
<td><br>
<p>&lt; 250 volts</p></td></tr><br>
<tr><br>
<td><br>
<p>Class 1A</p></td><br>
<td><br>
<p>250 volts to &lt; 500 volts</p></td></tr><br>
<tr><br>
<td><br>
<p>Class 1B</p></td><br>
<td><br>
<p>500 volts to &lt; 1,000 volts</p></td></tr><br>
<tr><br>
<td><br>
<p>Class 1C</p></td><br>
<td><br>
<p>1000 volts to &lt; 2,000 volts</p></td></tr><br>
<tr><br>
<td><br>
<p>Class 2</p></td><br>
<td><br>
<p>2000 volts to &lt; 4,000 volts</p></td></tr><br>
<tr><br>
<td><br>
<p>Class 3A</p></td><br>
<td><br>
<p>4000 volts to &lt; 8000 volts</p></td></tr><br>
<tr><br>
<td><br>
<p>Class 3B</p></td><br>
<td><br>
<p>&gt; = 8000 volts</p></td></tr></tbody></table>



<strong>Table 2.</strong> ESDS Component Sensitivity Classification – Machine Model
(Per ESD STM5.2-1999\*)

<table><br>
<tbody><br>
<tr><br>
<th><br>
<p><b>Class</b></p></th><br>
<th><br>
<p><b>Voltage Range</b></p></th></tr><br>
<tr><br>
<td><br>
<p>Class M1</p></td><br>
<td><br>
<p>&lt; 100 volts</p></td></tr><br>
<tr><br>
<td><br>
<p>Class M2</p></td><br>
<td><br>
<p>100 volts to &lt; 200 volts</p></td></tr><br>
<tr><br>
<td><br>
<p>Class M3</p></td><br>
<td><br>
<p>200 volts to &lt; 400 volts</p></td></tr><br>
<tr><br>
<td><br>
<p>Class M4</p></td><br>
<td><br>
<p>&gt; or = 400 volts</p></td></tr></tbody></table>



<strong>Table 3.</strong> ESDS Component Sensitivity Classification – Charged Device Model
(Per ESD STM5.3.1-1999\*)

<table><br>
<tbody><br>
<tr><br>
<th><br>
<p><b>Class</b></p></th><br>
<th><br>
<p><b>Voltage Range</b></p></th></tr><br>
<tr><br>
<td><br>
<p>Class C1</p></td><br>
<td><br>
<p>&lt;125 volts</p></td></tr><br>
<tr><br>
<td><br>
<p>Class C2</p></td><br>
<td><br>
<p>125 volts to &lt; 250 volts</p></td></tr><br>
<tr><br>
<td><br>
<p>Class C3</p></td><br>
<td><br>
<p>250 volts to &lt; 500 volts</p></td></tr><br>
<tr><br>
<td><br>
<p>Class C4</p></td><br>
<td><br>
<p>500 volts to &lt; 1,000 volts</p></td></tr><br>
<tr><br>
<td><br>
<p>Class C5</p></td><br>
<td><br>
<p>1,000 volts to &lt; 1,500 volts</p></td></tr><br>
<tr><br>
<td><br>
<p>Class C6</p></td><br>
<td><br>
<p>1,500 volts to &lt; 2,000 volts</p></td></tr><br>
<tr><br>
<td><br>
<p>Class C7</p></td><br>
<td><br>
<p>=&gt;2,000 volts</p></td></tr></tbody></table>

출처: [http://www.siliconfareast.com/esd.htm](http://www.siliconfareast.com/esd.htm)
