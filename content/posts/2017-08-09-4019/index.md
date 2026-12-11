---
title: "맥 OS X에서 Mail 초기화"
date: 2017-08-09T05:14:02Z
lastmod: 2017-08-09T05:14:02Z
slug: "4019"
categories: ["Infomation", "Development"]
tags: ["맥 OS X", "Mail"]
wp_id: 4019
orig_link: "http://openmicrolab.com/%eb%a7%a5-os-x%ec%97%90%ec%84%9c-mail-%ec%b4%88%ea%b8%b0%ed%99%94/"
missing_images: 0
---

<strong>맥 OS X에서 Mail 초기화 –</strong> Mail 이 시작하자마자 다운되는 경우 필요하다.

- 시스템환경설정 \> 인터넷 계정에서 사용하는 이메일을 잠시 비활성화
- (CMD + SHIFT + G) ~/Library/Mail 폴더를 삭제
- ~/Library/Preferences/com.apple.mail-shared.plist 삭제
- ~/Library/Containers/com.apple.mail 폴더 삭제
- 터미널에서 프로퍼티리스트 캐시를 초기화

  > killall -SIGTERM cfprefsd
- Mail을 재시동 후 계정 활성화
