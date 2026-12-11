---
title: "DC 모터의 돌입전류를 제한하는 방법"
date: 2018-07-30T08:29:41Z
lastmod: 2018-07-30T08:29:41Z
slug: "4357"
categories: ["3D Printer", "Infomation", "Development"]
tags: ["DC motor", "Inrush current", "돌입전류"]
wp_id: 4357
orig_link: "http://openmicrolab.com/dc-%eb%aa%a8%ed%84%b0%ec%9d%98-%eb%8f%8c%ec%9e%85%ec%a0%84%eb%a5%98%eb%a5%bc-%ec%a0%9c%ed%95%9c%ed%95%98%eb%8a%94-%eb%b0%a9%eb%b2%95/"
missing_images: 0
---

NCT 써미스터를 사용하며, 용량은 다음과 같이 계산한다.

- Inrush Current – 전류의 3-4배 (ex: 0.25A 일 경우, 1A)
- NTC써미스터가 흡수해야할 에너지계산(E = V x I x Time) – 24V x 1A x 0.2 sec = 4.8 Jouls
- Rmin 계산 (입력전압/원하는 최대 전류) – 24V/0.5A = 48 ohm \<= 48ohm 보다 큰 값의 [부품](https://kr.mouser.com/ProductDetail/Ametherm/SL08-12101?qs=sGAEpiMZZMuqZeNK75brDxRgT1KUh2F4l%252bS8njnnfYk%3d)을 찾는다.

이렇게 해서 [전체 리스트](https://www.ametherm.com/inrush-current/inrush-current-limiters-full-line)에서 부품을 찾는다.

참고: [https://www.ametherm.com/blog/inrush-current/dc-motor-inrush-current](https://www.ametherm.com/blog/inrush-current/dc-motor-inrush-current)
