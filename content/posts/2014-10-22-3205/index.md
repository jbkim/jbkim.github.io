---
title: "이글 캐드 팁 – Trace의 길이 정보 확인하는 법"
date: 2014-10-22T11:49:05Z
lastmod: 2014-10-22T12:12:52Z
slug: "3205"
categories: ["Infomation", "Development"]
tags: ["Eagle CAD", "이글 캐드", "Trace", "length"]
wp_id: 3205
orig_link: "http://openmicrolab.com/%ec%9d%b4%ea%b8%80-%ec%ba%90%eb%93%9c-%ed%8c%81-trace%ec%9d%98-%ea%b8%b8%ec%9d%b4-%ec%a0%95%eb%b3%b4-%ed%99%95%ec%9d%b8%ed%95%98%eb%8a%94-%eb%b2%95/"
missing_images: 0
---

고속의 메모리 신호들은 trace의 길이를 맞춰주는데 이때 trace의 길이를 확인할 필요가 있다. 그리고 Trace만으로 저항 성분을 만들때도 Trace의 길이 정보가 필요하다. Trace길이에 따른 저항값은 이전 포스팅\[[PCB Trace 저항값 계산기](/2014/08/3092/)\] 참고

이글 캐드에서 trace의 길이를 확인하려면 다음과 같이 ulp를 사용하면 된다.

> <strong>“run length-freq-ri”</strong>

![](Eagle_Trace_Length.png)
