---
title: "IAR 컴파일러에서 J-LINK 사용하기 2 – EWARM5.41"
date: 2011-02-18T02:32:21Z
lastmod: 2013-06-07T14:07:45Z
slug: "1771"
categories: ["Development", "Tool"]
tags: ["iar", "J-LINK", "EWARM5.41", "디버깅"]
wp_id: 1771
orig_link: "http://openmicrolab.com/iar-%ec%bb%b4%ed%8c%8c%ec%9d%bc%eb%9f%ac%ec%97%90%ec%84%9c-j-link-%ec%82%ac%ec%9a%a9%ed%95%98%ea%b8%b0-2-ewarm541/"
missing_images: 0
---

이전 포스트 “[IAR 컴파일러에서 J-LINK 사용하기](http://liketheocean.tistory.com/62)” 는 EWARM4.xx 버전에서 동작하는 것이였습니다.
컴파일러 버젼을 5.41로 바꿨는데, 이전 버젼에서 사용하던 메뉴들이 없어졌네요.
이전 버젼과 호환성을 유지를 해줘야 하는데… -\_-;;
J-link와 연결은 되는데, “Programming flash memory” 창이 떠서 멈줘있는 현상이 있어서 다시 확인을 하니 몇가지 주의해야 할 설정이 있습니다.
컴파일러 옵션 설정에서

- Output Converter =\> intel extended
- Linker/ Config =\> icf 파일 을 제대로 설정
- Debugger / Download =\> board 파일을 제대로 설정
