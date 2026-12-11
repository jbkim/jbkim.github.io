---
title: "STM32 이클립스 환경에서 디버깅시 에러"
date: 2018-05-16T09:15:28Z
lastmod: 2018-05-16T09:15:28Z
slug: "4299"
categories: ["ARM", "Infomation", "Development"]
tags: ["STM32", "이클립스", "Eclipse"]
wp_id: 4299
orig_link: "http://openmicrolab.com/stm32-%ec%9d%b4%ed%81%b4%eb%a6%bd%ec%8a%a4-%ed%99%98%ea%b2%bd%ec%97%90%ec%84%9c-%eb%94%94%eb%b2%84%ea%b9%85%ec%8b%9c-%ec%97%90%eb%9f%ac/"
missing_images: 0
---

Stm32Cube와 Eclipse의 조합으로 개발을 할때 연결된 보드를 디버깅시 다음과 같은 에러 메시지가 뜰 경우가 있다.

![](Eclipse_error_ffqlxo.png)

이럴때는 프로젝트의 설정의 Run/Debug Setings의 Startup 탭에서 다음 그림에 보이는 2가지 항목의 설정을 해제하면 된다.

![](Eclipse_debug_uu8snd.png)
