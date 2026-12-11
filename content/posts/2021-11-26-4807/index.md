---
title: "ST-LINK가 STM32CubeIDE에서의 오류"
date: 2021-11-26T01:42:32Z
lastmod: 2021-11-26T01:42:32Z
slug: "4807"
categories: ["ARM", "Infomation", "Development"]
tags: ["STM32", "ST-LINK", "stm32cubeIDE"]
wp_id: 4807
orig_link: "http://openmicrolab.com/st-link%ea%b0%80-stm32cubeide%ec%97%90%ec%84%9c%ec%9d%98-%ec%98%a4%eb%a5%98/"
missing_images: 0
---

기존에 사용하던 ST-LINK가 있었고, 새로 구매한 ST-LINK를 연결해서 테스트를 하려고 했는데, 다음과 같은 에러 메시지가 보인다. ST-LINK의 펌웨어도 업데이트를 해보았으나 동일한 메시지가 계속 발생.

[![](st-link1.png)](st-link1.png)

디버그 설정에서 보니 ST-LINK S/N 에서 Scan을 하면 자동으로 리스트가 업데이트가 되는 것이 아니라, <strong>리스트 중에 하나를 수동으로 선택 해야하는 것.</strong>

[![](stm32cubeIDE.png)](stm32cubeIDE.png)
