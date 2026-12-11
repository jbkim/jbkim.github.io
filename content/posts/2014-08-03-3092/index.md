---
title: "PCB Trace 저항값 계산기"
date: 2014-08-03T14:57:49Z
lastmod: 2014-08-03T14:57:49Z
slug: "3092"
categories: ["Development", "Tool"]
tags: ["pcb", "저항값"]
wp_id: 3092
orig_link: "http://openmicrolab.com/pcb-trace-%ec%a0%80%ed%95%ad%ea%b0%92-%ea%b3%84%ec%82%b0%ea%b8%b0/"
missing_images: 1
---

PCB의 선폭, 동박의 두께, 길이를 입력하면 저항값을 얻을 수 있다.

<em>(원본 이미지 유실)</em>

<strong>Electrical Equations:</strong>
Resistance = Resistivity\*Length/Area\*(1 + (Temp\_Co\*(Temp – 25))
Where, Area = Thickness\*Width
A copper Thickness of 1 oz/ft^2 = 0.0035 cm
Copper Resistivity = 1.7E-6 ohm-cm
Copper Temp\_Co = 3.9E-3 ohm/ohm/C

<strong>Thermal Equations:</strong>
Thermal\_Resistance = Thermal\_Resistivity\*Length/Area
Copper Thermal\_Resistivity = 0.249 cm-K/W (at 300K)

관련 링크: [http://circuitcalculator.com/wordpress/2006/01/24/trace-resistance-calculator](http://circuitcalculator.com/wordpress/2006/01/24/trace-resistance-calculator)
