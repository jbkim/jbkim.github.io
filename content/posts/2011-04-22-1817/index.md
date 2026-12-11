---
title: "Flash 내장 MCU에서 Flahs가 깨지는 현상 방지"
date: 2011-04-22T06:12:37Z
lastmod: 2013-06-07T14:03:50Z
slug: "1817"
categories: ["Infomation", "Development"]
tags: ["flash corruption", "Por", "power on reset"]
wp_id: 1817
orig_link: "http://openmicrolab.com/flash-%eb%82%b4%ec%9e%a5-mcu%ec%97%90%ec%84%9c-flahs%ea%b0%80-%ea%b9%a8%ec%a7%80%eb%8a%94-%ed%98%84%ec%83%81-%eb%b0%a9%ec%a7%80/"
missing_images: 1
---

최근의 MCU들은 대부분은 Flash를 내장을 하고 있으며 ISP(In System Programming), IAP(In Application Programming) 기능을 제공을 하고 있다. 간혹 불안한 전원 때문에 내부 Flash가 지워지는 경우가 있는데, 이럴 경우 대책은 다음과 같다.

<strong>해결책</strong>
간단히 얘기하면 내장된 POR(Power On Reset) 기능을 enable하거나, 외부에 POR칩을 달아주면 되는데, 원리는 MCU가 일정 전압 이하로 내려갈 경우에 리셋을 걸어주어 오동작을 방지하는 것이다.

<strong>POR의 선정</strong>
외부에 POR 칩을 달때 임계전압(Threshold Voltae: Vt) 를 선정을 해야 하는데, 이 임계 전압은 MCU의 동작 가능한 최저 전압 Vmin보다 크고 입력 최저 전압 (Supply Voltage의 최소치)보다 작게 잡으면 된다.

<em>(원본 이미지 유실)</em>

즉 <strong>AT89C51RC2를 예</strong>로 들면
-. Vcc : 2.7V ~ 5.5V
-. 레귤레이터 출력이 3.235V ~3.365V 라고 가정을 하면,
POR의 Vt는 2.7V 보다 크고, 3.235V 보다 작은 값을 갖는 부품을 선정하면 된다.

자세한 내용은 첨부한 내용 참고.

<strong>External Brown-out Protection for C51 Microcontrollers with Active High Reset Input</strong>
cfile25.uf.206D42484DB11BB30485D8.pdf

관련된 특허도 있군요….

<strong>Method of protecting flash memory from data corruption during fast power down events</strong>

cfile7.uf.207DBA4F4DB11CE216F9BF.pdf
