---
title: "코인셀 배터리 사용시 시스템 설계"
date: 2019-11-05T08:46:30Z
lastmod: 2019-11-05T08:46:30Z
slug: "4656"
categories: ["Wireless", "Infomation", "Development"]
tags: ["BLE", "Battery"]
wp_id: 4656
orig_link: "http://openmicrolab.com/%ec%bd%94%ec%9d%b8%ec%85%80-%eb%b0%b0%ed%84%b0%eb%a6%ac-%ec%82%ac%ec%9a%a9%ec%8b%9c-%ec%8b%9c%ec%8a%a4%ed%85%9c-%ec%84%a4%ea%b3%84/"
missing_images: 0
---

코인셀 배터리의 경우 용량도 중요하지만 한번에 땡겨서 쓸 수 있는 전류도 중요하다. 하지만 이 값은 일반적으로 충분히 크지 않다.

따라서 코인셀 배터리의 용량만큼 잘 쓰려면

- 코인셀에 병렬로 cap을 달아라. 47~100uF, 슈퍼캡?
- 전류소모가 낮은 부품으로 구성 (당연한 얘기)
- FEP(Functional End Point) 마진 확보 : 즉 구동 전압이 낮은 칩 사용
- 테스트 결과를 보면 전류를 갑자기 땡기는 구간이 짧아야하고, 휴지기간이 길어야 한다.
- 시스템을 설계할때 동시에 구동되는 부품을 줄이도록 설계: 즉 RF칩이 TX를 할때 모터를 구동하지 않는 다거나… (LCD, 모터, RF칩, LED) \<= 이게 중요할 듯

<strong>참고문헌</strong>

- [Nordic 문서](https://www.dmcinfo.com/Portals/0/Blog%20Files/High%20pulse%20drain%20impact%20on%20CR2032%20coin%20cell%20battery%20capacity.pdf)
- [https://e2echina.ti.com/cfs-file/\_\_key/communityserver-discussions-components-files/104/7510.swra349-Coin-cells-and-peak-current-draw.pdf](https://e2echina.ti.com/cfs-file/__key/communityserver-discussions-components-files/104/7510.swra349-Coin-cells-and-peak-current-draw.pdf)
