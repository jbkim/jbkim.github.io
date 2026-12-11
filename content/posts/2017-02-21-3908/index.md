---
title: "USB 하드웨어 디자인 가이드"
date: 2017-02-21T03:18:18Z
lastmod: 2017-02-21T03:18:18Z
slug: "3908"
categories: ["PCB", "Development"]
tags: ["USB", "ESD", "USB 디자인 가이드", "EMC", "EMI"]
wp_id: 3908
orig_link: "http://openmicrolab.com/usb-%ed%95%98%eb%93%9c%ec%9b%a8%ec%96%b4-%eb%94%94%ec%9e%90%ec%9d%b8-%ea%b0%80%ec%9d%b4%eb%93%9c/"
missing_images: 0
---

### USB 하드웨어 디자인 가이드

- GND, 샤시에 FB
- 15 Ohm Termination resistor
- ESD 인증에 문제가 있을 경우 protection device – NXP IP4220CE6
- Common mode choke – Murata plw3216s900sq2t1
- ![](usb_design_guide_1_ldrfss.png)
- 2개의 USB 신호쌍은 parallel 하게하며, 간극은 최대 150 mil을 넘지 않도록
- 신호선의 최대 길이는 18인치를 넘지 않도록
- ![](usb_design_guide_2_u8or7u.png)

![](usb_design_guide3_uwrxtc.png)

#### 참고자료

- [EMI Design Guidelines for USB Components](http://res.cloudinary.com/openmicrolab/raw/upload/v1487645772/emitest_yanugw.pdf)
- [High Speed USB Platform Design Guidelines](http://res.cloudinary.com/openmicrolab/raw/upload/v1487645777/hs_usb_pdg_r1_0_zjnjtx.pdf)
- [USB Hardware Design Guide](http://res.cloudinary.com/openmicrolab/raw/upload/v1487645780/AN0046_mcwsw4.pdf)
