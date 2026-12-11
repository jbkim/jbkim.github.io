---
title: "Jlink를 사용한 nRF51 flashing"
date: 2017-02-15T03:21:29Z
lastmod: 2017-02-15T03:21:29Z
slug: "3898"
categories: ["Bluetooth"]
tags: ["nordic", "Jlink", "nRF51", "bluetoorh"]
wp_id: 3898
orig_link: "http://openmicrolab.com/jlink%eb%a5%bc-%ec%82%ac%ec%9a%a9%ed%95%9c-nrf51-flashing/"
missing_images: 0
---

지난번 [nRF51개발 환경 포스팅](/2017/01/3845/)에 빠진 부분인 flashing 부분

<strong>nrfjprog – Programming Tool</strong>

nrfjprog는 nRF5x-Command-Line-Tools의 번들 프로그램으로 SWD를 이용해 펌웨어 이미지를 로딩한다.

<strong>nrfjprog:</strong>

```
/* Optional: erase target if not already blank */
nrfjprog --family <nRF51/52> -e 
/* Load FW image to target */
nrfjprog --family <nRF51/52> --program _build/<name>.hex
/* Reset and run */    
nrfjprog --family <nRF51/52> -r
```

<strong>JlinkExe:</strong>

```
/* Open Jlink Commander from terminal in _build directory */ 
JLinkExe -device <nRF51/nRF52>
> erase // Optional: erase target if not already blank
> loadfile <name>.hex // loads FW
> r // Reset and halt
> g // Run
> q // Exit
```

> JlinkExe -device nrf51822\_xxaa -if swd -speed 4000
