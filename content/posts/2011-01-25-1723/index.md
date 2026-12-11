---
title: "STM32 Peripheral power consumption"
date: 2011-01-25T07:01:00Z
lastmod: 2013-06-07T14:03:51Z
slug: "1723"
categories: ["Infomation", "Development"]
tags: ["STM32", "power consumption", "전류소비"]
wp_id: 1723
orig_link: "http://openmicrolab.com/stm32-peripheral-power-consumption/"
missing_images: 1
---

<em>(원본 이미지 유실)</em>위 표에서 볼 수 있듯이 APB1은 HCLK을 2분주해서 사용을 하고 APB2는 HCLK를 그대로 사용을 합니다.
따라서 APB2에 연결된 페리페럴이 더 빠르게 동작하며 전류 소비도 더 큽니다.
ADC는 역시 아날로그 파트라 전류 소비가 크군요.
