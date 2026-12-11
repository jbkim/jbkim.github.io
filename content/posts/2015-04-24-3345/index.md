---
title: "CAM350에서 Eagle CAD NC drill 데이터를 제대로 불러오기"
date: 2015-04-24T09:54:17Z
lastmod: 2015-06-02T03:38:05Z
slug: "3345"
categories: ["Open Source Hardware", "Infomation", "Development"]
tags: ["Eagle CAD", "CAM350", "gerber", "PCB Panelization"]
wp_id: 3345
orig_link: "http://openmicrolab.com/cam350%ec%97%90%ec%84%9c-eagle-cad-nc-drill-%eb%8d%b0%ec%9d%b4%ed%84%b0%eb%a5%bc-%ec%a0%9c%eb%8c%80%eb%a1%9c-%eb%b6%88%eb%9f%ac%ec%98%a4%ea%b8%b0/"
missing_images: 2
---

<em>(원본 이미지 유실)</em>

위 그림은 CAM350에서 Eagle CAD로 만든 거버데이터를 Auto import로 불러온 것이다. drill data의 좌표가 맞지 않아서 우측 상단에 표시된 것 을 볼 수 있다. 이렇게 된 이유는 Eagle CAD에서 NC 데이터를 출력하는 포맷은 2.5인데 CAM350의 기본 설정은 2.4이다. 따라서 다음과 같이 CAM350의 Auto import 포맷에서 Digits항목을 2, 5로 수정하면 된다.

<em>(원본 이미지 유실)</em>

단순히 거버 데이터를 보는 수준이면 상관이 없는데 샘플 PCB가격을 아끼기 위해 [2개 이상의 거버데이터를 합기기](/2014/05/3051/)(영어로 PCB Penalization)위해서는 중요한 이슈이다.
