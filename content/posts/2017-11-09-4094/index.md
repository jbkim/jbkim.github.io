---
title: "스텝모터 – Stepper Motor"
date: 2017-11-09T05:10:43Z
lastmod: 2021-03-04T16:11:29Z
slug: "4094"
categories: ["3D Printer"]
tags: ["3d printer", "A4988", "스텝모터", "Stepper Motor", "TMC2130"]
wp_id: 4094
orig_link: "http://openmicrolab.com/%ec%8a%a4%ed%85%9d%eb%aa%a8%ed%84%b0-stepper-motor/"
missing_images: 0
---

#### 스텝모터

스텝 모터는 일반적으로 스텝 사이즈 규격 (예 : 1.8 ° 또는 200 회전당)을 가진다. 즉 360도, 한바퀴 회전시 2000 스텝이 필요하니, 한 스텝당 1.8 °가 움직인다.

#### 마이트로 스텝핑

스텝모터 드라이버의 기능중 마이트로 스텝핑기능은 이 스텝을 분주를 해서 더 정밀하게 모터를 회전시킨다. 예를 들면 [A4988 드라이버](https://www.pololu.com/file/download/a4988_DMOS_microstepping_driver_with_translator.pdf?file_id=0J450)의 경우 다음과 같이 1/16까지 가능하니, 한 스텝당 0.1125 °(1.8 °/16)까지 제어가 가능하다. 반면 [TMC2130드라이버](https://www.trinamic.com/fileadmin/assets/Products/ICs_Documents/TMC2130_datasheet.pdf)의 경우 1/256까지 가능하므로 1스텝당 0.007°(1.8°/256)까지 가능하다.

![](TMC21xxx_axvwen-1.png)

#### 참고

- [github 자료](https://github.com/watterott/SilentStepStick)
- [hackaday 기사](https://hackaday.com/2016/09/30/3d-printering-trinamic-tmc2130-stepper-motor-drivers-shifting-the-gears/)
- [Reprap 위키자료](http://reprap.org/wiki/StepStick)
