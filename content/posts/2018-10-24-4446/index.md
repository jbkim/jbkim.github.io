---
title: "Azure IoThub에서 수신된 데이터 확인하기"
date: 2018-10-24T09:41:51Z
lastmod: 2019-05-02T09:59:21Z
slug: "4446"
categories: ["IoT", "Wireless", "Wi-Fi"]
tags: ["IOT", "Azure", "Azure IoThub"]
wp_id: 4446
orig_link: "http://openmicrolab.com/azure-iothub%ec%97%90%ec%84%9c-%ec%88%98%ec%8b%a0%eb%90%9c-%eb%8d%b0%ec%9d%b4%ed%84%b0-%ed%99%95%ec%9d%b8%ed%95%98%ea%b8%b0/"
missing_images: 0
---

Azure IoThub에 디바이스를 연결하고 MQTT 프로토콜을 이용해서 데이터를 보내면 이 내용을 Monitoring \> Metric 에서 설정하는 대로 그래프로 표시된다. 하지만 메시지 포멧과 데이터의 값을 보려면 콘솔을 열고 다음과 같은 명령을 입력해야 한다.

> az iot hub monitor-events –hub-name {IotHub Name} –output table

여기서 IotHub Name는 생성한 IoTHub의 이름이다.

![](azure_Iothub_pwlwda.png)

위 내용은 작년(2018)에 테스트를 하던 건데 오늘(2019.5.2) 다시 테스트를 하려고 보니 안된다. 구글링 해보니 CLI 명령어가 바뀜. 이 [링크](https://docs.microsoft.com/en-us/cli/azure/ext/azure-cli-iot-ext/iot/hub?view=azure-cli-latest#ext-azure-cli-iot-ext-az-iot-hub-monitor-events) 를 확인.

> az iot hub monitor-events -n {iothub\_name}
