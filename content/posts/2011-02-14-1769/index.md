---
title: "J-Link 에러 메시지"
date: 2011-02-14T11:05:03Z
lastmod: 2013-06-07T14:07:45Z
slug: "1769"
categories: ["Development", "Tool"]
tags: ["EWARM4.42", "J-link 에러메시지"]
wp_id: 1769
orig_link: "http://openmicrolab.com/j-link-%ec%97%90%eb%9f%ac-%eb%a9%94%ec%8b%9c%ec%a7%80/"
missing_images: 0
---

IAR의 컴파일러인 [EWARM과 J-link 디버거를 사용시](http://liketheocean.tistory.com/62) 다음과 같은 에러가 났을때 해결 방법

<strong>Could net write CPU register MSP : Written: 0xFFFFFFFF, Read 0xFFFFFFFC</strong>

이와 같은 에러는 EWARM 4.42 버젼에서 사용하는 디바이스가 추가되지 않아서 생기는 에러로, 첨부된 파일들을 해당 폴더에 카피하면 디바이스가 추가된다.

관련 내용은 이전 포스트 참고: [EWARM4.42에 STM32 디바이스 추가하기](http://liketheocean.tistory.com/63)
