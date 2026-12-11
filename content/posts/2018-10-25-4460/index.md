---
title: "IFTTT의 Webhook 사용하기"
date: 2018-10-25T10:12:42Z
lastmod: 2018-10-25T10:12:42Z
slug: "4460"
categories: ["IoT"]
tags: ["IOT", "IFTTT", "Webhook"]
wp_id: 4460
orig_link: "http://openmicrolab.com/ifttt%ec%9d%98-webhook-%ec%82%ac%ec%9a%a9%ed%95%98%ea%b8%b0/"
missing_images: 0
---

IFTTT에서 Webhook 서비스를 만들고 이 서비스의 endpoint 를 찾을 수가 없었는데, 이것은 [https://ifttt.com/services/maker\_webhooks/settings](https://ifttt.com/services/maker_webhooks/settings) 에서 찾을 수 있다.

이 페이지에서 나온 URL을 브라우저에 입력을 하면 키값과 POST GET을 할 수 있는 URL 정보를 얻을 수 있다. 여기서 {event}의 값은 생성한 서비스의 event 이름이다.

> https://maker.ifttt.com/trigger/{event}}/with/key/{key 값}

![](ifttt_kgy2ad.png)

IF + Webhook + Notification 으로 만들면 IFTTT앱에서 알림을 받을 수 있다.

<strong>참고</strong>

[https://help.ifttt.com/hc/en-us/articles/115010230347-The-Webhooks-Service](https://help.ifttt.com/hc/en-us/articles/115010230347-The-Webhooks-Service)

> [Connect Arduino to IFTTT for IoT Projects](https://www.learnrobotics.org/blog/connect-arduino-to-ifttt-for-iot-projects/)

<iframe src="https://www.learnrobotics.org/blog/connect-arduino-to-ifttt-for-iot-projects/embed/#?secret=Rf5yuLTtD7" width="500" height="282" frameborder="0" allowfullscreen loading="lazy"></iframe>
