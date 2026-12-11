---
title: "TMC2100 모터드라이버"
date: 2017-12-20T03:02:30Z
lastmod: 2017-12-20T03:04:50Z
slug: "4168"
categories: ["3D Printer", "Infomation", "Development"]
tags: ["3d printer", "SilentstepStick", "TMC2100", "stepper motor driver"]
wp_id: 4168
orig_link: "http://openmicrolab.com/tmc2100-%eb%aa%a8%ed%84%b0%eb%93%9c%eb%9d%bc%ec%9d%b4%eb%b2%84/"
missing_images: 0
---

TMC2100 스텝 모터드라이버는 다음과 같은 특징이 있다. 특히 stealthChop이라는 기능으로 모터의 소음을 줄여준다.

<strong>FEATURES AND BENEFITS</strong>

- 2-phase stepper motors up to 2.0A coil current (2.5A peak) Standalone Driver
- Step/Dir Interface with microstep interpolation microPlyerTM
- Voltage Range 4.75… 46V DC
- Highest Resolution 256 microsteps per full step
- stealthChopTM for extremely quiet operation and smooth motion
- spreadCycleTM highly dynamic motor control chopper Integrated Current Sense Option
- Standstill Current Reduction
- Full Protection & Diagnostics (two outputs)
- Small Size 5x6mm2 QFN36 package or TQFP48 package

### <strong>모터의 전류제한을 위한 설정</strong>

<strong>Formulas for calculating the values:</strong>

I<sub>rms</sub> = (V<sub>ref</sub> \* 1.77A) / 2.5V

I<sub>rms</sub> = V<sub>ref</sub> \* 0.71

I<sub>max</sub> = 1.41 \* I<sub>rms</sub>

V<sub>ref</sub> = (I<sub>rms</sub> \* 2.5V) / 1.77A

V<sub>ref</sub> = I<sub>rms</sub> \* 1.41

V<sub>ref</sub> = I<sub>max</sub>

<strong>Example:</strong> A voltage of 1.0V at the VREF pin sets the motor current to 0,71A I<sub>rms</sub> / 1A I<sub>max</sub>.

V<sub>ref</sub> = (I<sub>rms</sub> \* 2.5V) / 1.77A

1V = (0,71A \* 2.5V) / 1.77A

### 주의사항

모듈의 경우 제조사마다 연결이 조금씩 다를 수있으니 제조사의 가이드를 확인해야 함

![](motor_driver_2_pwy0vu.jpg)

![](motor_driver_1_yqjjq7.jpg)

### 관련자료

- [http://reprap.org/wiki/TMC2100](http://reprap.org/wiki/TMC2100)
- 모듈 [SilentstepStick](https://github.com/watterott/SilentStepStick)
