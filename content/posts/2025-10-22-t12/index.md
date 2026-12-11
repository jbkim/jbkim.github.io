---
title: "ESP32에서 Wi-Fi 프로비저닝 구현하기"
date: 2025-10-22T07:22:56Z
lastmod: 2025-10-22T07:22:56Z
slug: "t12"
categories: ["Development", "임베디드"]
tags: ["BLE 프로비저닝", "ESP32", "ESP32 BLE", "ESP32 SoftAP", "iot 디바이스", "SmartConfig", "wifi 설정", "WiFi 프로비저닝", "WiFiManager", "스마트홈"]
tistory_id: 12
orig_link: "https://jbkimdev.tistory.com/12"
missing_images: 0
---

## 1. Wi-Fi 프로비저닝이란?

ESP32와 같은 IoT 기기는 Wi-Fi 연결이 필수지만, 매번 펌웨어에 SSID/PW를 하드코딩하면 배포나 유지보수가 매우 번거롭다.
<strong>Wi-Fi 프로비저닝</strong>은 펌웨어 수정 없이도 사용자가 직접 네트워크 정보를 입력하고 저장할 수 있게 해주는 기능이다.

활용 예:

- 제품 설치 현장마다 다른 Wi-Fi에 연결해야 하는 경우
- 현장 방문 없이 설정 변경이 필요한 경우
- 사용자 편의성을 높이고 제품 신뢰성을 확보하려는 경우

---

## 2. ESP32에서 가능한 프로비저닝 방식

### A. SoftAP + 웹 설정 페이지 (Captive Portal)

- 기기가 자체적으로 Wi-Fi 액세스포인트(AP) 생성
- 스마트폰이 해당 AP에 접속 → 브라우저로 설정 페이지 열기
- SSID/PW 입력 → 저장 후 자동 재시도

주요 라이브러리: [WiFiManager](https://github.com/tzapu/WiFiManager)

🔗 [GitHub - tzapu/WiFiManager: ESP8266 WiFi Connection manager with web captive portal](https://github.com/tzapu/WiFiManager) — github.com

장점: 앱 필요 없음, UX 직관적
단점: 초기 구현 시 HTML 및 이벤트 처리 필요

### B. SmartConfig 방식

- 스마트폰 앱에서 SSID/PW를 브로드캐스트 방식으로 전송
- ESP32는 해당 신호 수신 후 자동 연결

사용 가능한 앱: <strong>EspTouch</strong>, <strong>Tuya Smart</strong>, 커스텀 앱 등
장점: 화면이나 버튼 없는 기기에도 적용 가능
단점: iOS에서 불안정, 앱 설치 필수

### C. BLE 프로비저닝

- ESP32가 BLE 서비스 오픈 → 스마트폰 앱에서 접속
- 앱에서 SSID/PW 전송 → 저장 후 연결

참고: [ESP32 BLE Provisioning 예제 (Arduino)](https://randomnerdtutorials.com/esp32-wi-fi-provisioning-ble-arduino/?utm_source=chatgpt.com)

🔗 [ESP32 Wi-Fi Provisioning via BLE (Arduino IDE) \| Random Nerd Tutorials](https://randomnerdtutorials.com/esp32-wi-fi-provisioning-ble-arduino/) — randomnerdtutorials.com

## 3. 방식별 비교

<table>
<tbody>
<tr>
<td><b>항목</b></td>
<td><b>SoftAP + 웹페이지</b></td>
<td><b>SmartConfig</b></td>
<td><b>BLE</b></td>
</tr>
<tr>
<td>앱 필요 여부</td>
<td>❌ (웹 브라우저만 필요)</td>
<td>✅ (앱 필수)</td>
<td>✅ (앱 필수)</td>
</tr>
<tr>
<td>UX</td>
<td>직관적, 사용자 친화적</td>
<td>일부 기기에서 설정 어려움</td>
<td>앱 커스터마이징 가능</td>
</tr>
<tr>
<td>설정 변경 방법</td>
<td>버튼 등으로 포탈 재진입</td>
<td>버튼 등으로 SmartConfig 재실행</td>
<td>앱 재실행으로 재설정</td>
</tr>
<tr>
<td>보안 측면</td>
<td>HTTPS 미적용 시 평문 위험</td>
<td>암호화 안하면 위험</td>
<td>BLE Pairing, 암호화 가능</td>
</tr>
<tr>
<td>추천 대상</td>
<td>일반 소비자 대상 기기</td>
<td>최소 UI, 전구류</td>
<td>앱이 있는 고급 제품</td>
</tr>
</tbody>
</table>

## 4. 설정 변경은 어떻게?

한 번 설정한 Wi-Fi를 변경하려면 <strong>재설정 모드 진입 트리거</strong>를 준비해야 한다.

### 일반적인 방식:

- <strong>버튼 길게 누르기 (예: 5초)</strong>
- <strong>연결 실패가 반복되면 자동 설정 모드 진입</strong>
- <strong>공장 초기화(EEPROM/NVS 삭제) 후 설정 재진입</strong>

```bash
if (digitalRead(RESET_BTN) == LOW) {
  delay(3000);
  if (digitalRead(RESET_BTN) == LOW) {
    // 저장된 정보 삭제 후 설정 모드 진입
    prefs.begin("wifi", false);
    prefs.clear();
    prefs.end();
    ESP.restart();
  }
}
```

### 5. 예제 코드 (SoftAP 방식)

```bash
#include <WiFi.h>
#include <WebServer.h>
#include <Preferences.h>

Preferences prefs;
WebServer server(80);
const char* ap_ssid = "ESP32_Setup";

void handleRoot() {
  server.send(200, "text/html",
    "<form action='/save' method='POST'>"
    "SSID:<input name='ssid'><br>"
    "Password:<input name='pass'><br>"
    "<input type='submit'></form>");
}

void handleSave() {
  prefs.begin("wifi", false);
  prefs.putString("ssid", server.arg("ssid"));
  prefs.putString("pass", server.arg("pass"));
  prefs.end();
  server.send(200, "text/html", "Saved. Rebooting...");
  delay(1000); ESP.restart();
}

void startConfigPortal() {
  WiFi.mode(WIFI_AP);
  WiFi.softAP(ap_ssid);
  server.on("/", handleRoot);
  server.on("/save", HTTP_POST, handleSave);
  server.begin();
  while (true) server.handleClient();
}

void connectWiFi() {
  prefs.begin("wifi", true);
  String ssid = prefs.getString("ssid", "");
  String pass = prefs.getString("pass", "");
  prefs.end();
  if (ssid == "") startConfigPortal();

  WiFi.begin(ssid.c_str(), pass.c_str());
  unsigned long start = millis();
  while (WiFi.status() != WL_CONNECTED && millis() - start < 10000)
    delay(500);

  if (WiFi.status() != WL_CONNECTED) startConfigPortal();
}

void setup() {
  Serial.begin(115200);
  connectWiFi();
}

void loop() {}
```

## 6. 마무리

Wi-Fi 프로비저닝은 <strong>사용자 편의성</strong>, <strong>펌웨어 유지보수 효율성</strong>, <strong>제품 품질</strong> 측면에서 반드시 고려해야 할 기능이다.
ESP32는 다양한 프로비저닝 방식을 지원하며, 목적에 맞는 방식을 선택해 구현하면 된다.
