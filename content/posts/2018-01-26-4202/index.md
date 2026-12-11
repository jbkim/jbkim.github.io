---
title: "Eagle CAD 실크 폰트를 한꺼번에 변경하기"
date: 2018-01-26T02:50:14Z
lastmod: 2018-01-26T03:03:05Z
slug: "4202"
categories: ["PCB"]
tags: ["Eagle CAD", "silk", "vector font", "smash"]
wp_id: 4202
orig_link: "http://openmicrolab.com/eagle-cad-%ec%8b%a4%ed%81%ac-%ed%8f%b0%ed%8a%b8%eb%a5%bc-%ed%95%9c%ea%ba%bc%eb%b2%88%ec%97%90-%eb%b3%80%ea%b2%bd%ed%95%98%ea%b8%b0/"
missing_images: 0
---

PCB실크를 하나 하나 수정하기는 귀찮은 작업이다. 따라서 다음과 같이 커맨드로 한번에 수정이 가능하다.

1\. Smash all parts.

> display none tOrigin bOrigin;
> group all;
> smash (\>0 0);
> display last;

2\. 폰트 변경하기 – 사이즈는 1.27mm, 벡터 폰트, ratio 10%

> display none tNames bNames;
> group all;
> change size 1.27 (\>0 0);
> change font vector (\>0 0);
> change ratio 10 (\>0 0);
> display last;

여기서 “(\>0 0)” 는 origin에서 Control-LeftClick 수행한다.
