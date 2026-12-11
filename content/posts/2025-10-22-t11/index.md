---
title: "ESP32 OTA(Over-the-Air) 업데이트 완전 가이드"
date: 2025-10-22T07:12:04Z
lastmod: 2025-10-22T07:12:04Z
slug: "t11"
categories: ["Development", "임베디드"]
tags: ["A/B부팅", "ESP32", "OTA", "PlatformIO", "롤백", "무선업데이트", "아두이노", "펌웨어업데이트"]
tistory_id: 11
orig_link: "https://jbkimdev.tistory.com/11"
missing_images: 0
---

IoT 제품에서 OTA는 “현장에 가지 않고” 기능 추가·버그 수정·보안 패치가 가능한 핵심 역량임. 이 글은 <strong>ESP32(PlatformIO, framework=arduino 기준)</strong> 에서 OTA를 구현·운영하는 방법을 한 번에 정리한 가이드임.

---

## 목차

1. OTA 개요와 선택 기준
2. 방법별 개요·장단점·언제 쓰나
3. 권장 아키텍처(운영용 표준 패턴)
4. 파티션 테이블 설계
5. PlatformIO 설정
6. 최소 구현 스니펫(HTTPS OTA)
7. 버전 메타데이터(JSON)와 메뉴 UX
8. 보안(HTTPS/TLS, 인증서, 핀닝, Secure Boot/Flash Encryption)
9. 롤백/헬스체크/복구 전략
10. 배포 파이프라인(CI/CD, CDN)
11. 디버깅·트러블슈팅 체크리스트
12. 부록: BLE/웹UI/로컬(SD/USB) OTA 간단 레시피

---

## 1) OTA 개요와 선택 기준

OTA는 크게 <strong>Pull</strong>(기기가 서버에서 직접 다운로드)과 <strong>Push</strong>(IDE/사람이 밀어넣기)로 나뉨.

- <strong>개발 단계</strong>: Push(ArduinoOTA/PIO OTA) → 빠름, 보안 단순, 현장 운영엔 부적합
- <strong>운영 단계</strong>: Pull(HTTPS OTA) → 표준. 롤백/버전·보안·자동화에 유리

<strong>선택 기준</strong>: 운영 규모, 보안 수준, 네트워크 여건(Wi-Fi/모바일만), 현장 인력 개입 가능성.

---

## 2) 방법별 개요

<table>
<tbody>
<tr>
<td><b>방법</b></td>
<td><b>개요</b></td>
<td><b>장점</b></td>
<td><b>단점</b></td>
<td><b>언제 쓰나</b></td>
</tr>
<tr>
<td>HTTPS OTA <br>(esp_https_ota)</td>
<td>기기가 HTTPS로 서버에서 .bin 다운(A/B 파티션)</td>
<td>공식·안정, TLS 검증, 롤백 내장</td>
<td>서버/인증서 관리, 듀얼 파티션 공간 필요</td>
<td>운영 표준</td>
</tr>
<tr>
<td>ArduinoOTA / PIO OTA</td>
<td>IDE/로컬망에서 무선 업로드</td>
<td>설정 간단, 속도 빠름</td>
<td>보안 단순, 대규모/외부망 부적합</td>
<td>개발 단계</td>
</tr>
<tr>
<td>웹 UI 업로드</td>
<td>기기 웹서버에 접속해 .bin 업로드</td>
<td>서버 불필요, 직관</td>
<td>수동, 보안구현 필요</td>
<td>현장/AS 수동 갱신</td>
</tr>
<tr>
<td>MQTT + HTTPS</td>
<td>MQTT로 “새 버전” 통지, 실제 다운로드는 HTTPS</td>
<td>점진 배포/텔레메트리</td>
<td>브로커/권한 설계 필요</td>
<td>대규모 플릿</td>
</tr>
<tr>
<td>클라우드 OTA(AWS IoT Jobs 등)</td>
<td>관리형 캠페인·상태 추적</td>
<td>운영 편리</td>
<td>비용·벤더 종속</td>
<td>관리형 선호 시</td>
</tr>
<tr>
<td>BLE OTA(앱 전송)</td>
<td>앱이 .bin 받아 BLE로 전송</td>
<td>Wi-Fi 없이 가능</td>
<td>속도/재전송/보안 직접 설계</td>
<td>모바일·오프라인 환경</td>
</tr>
<tr>
<td>로컬(SD/USB/FS)</td>
<td>미디어/파일시스템에서 .bin 적용</td>
<td>완전 오프라인</td>
<td>물리 접근 필수</td>
<td>공장/AS 센터</td>
</tr>
</tbody>
</table>

## 3) 권장 아키텍처(운영용 표준 패턴)

<strong>핵심 조합</strong>:

- 기기: <strong>HTTPS OTA (esp\_https\_ota)</strong>
- 서버: 정적 파일(펌웨어 .bin) + <strong>메타데이터(JSON)</strong> 배포(S3/CloudFront 또는 Nginx)
- (선택) 플릿 제어: <strong>MQTT</strong>로 “카나리아 → 단계 확대” 알림

<strong>장점</strong>: 표준 API, 롤백/헬스체크, TLS 검증, 자동화 용이.

---

## 4) 파티션 테이블 설계

듀얼(A/B) 파티션 필수. 바이너리 최대 크기보다 <strong>여유</strong> 있게 잡기.

펌웨어가 현재 ~1.3MB 수준이면 OTA 슬롯 1.5MB면 충분. 필요 시 2MB로 확장.

```bash
# partitions_ota.csv
# Name,   Type, SubType, Offset,   Size,   Flags
nvs,      data, nvs,     0x9000,   0x5000,
otadata,  data, ota,     0xE000,   0x2000,
phy_init, data, phy,     0x10000,  0x1000,
factory,  app,  factory, 0x20000,  1.5M,
ota_0,    app,  ota_0,   0x1B0000, 1.5M,
spiffs,   data, spiffs,  0x360000, 640K,
```

## 5) PlatformIO 설정

```bash
[env:esp32s3]
platform = espressif32
board = esp32s3dev
framework = arduino
monitor_speed = 115200
board_build.partitions = partitions_ota.csv
build_flags =
  -D OTA_META_URL="\"https://cdn.example.com/fw/latest.json\""  ; 메타(JSON)
  -D OTA_BIN_URL="\"https://cdn.example.com/fw/app_v1.2.3.bin\"" ; 직접 지정도 가능
```

## 6) 최소 구현 스니펫(HTTPS OTA, Arduino에서 IDF API 사용)

Arduino 코어는 ESP-IDF를 포함하므로 esp\_https\_ota()를 바로 사용 가능함.

```bash
#include <Arduino.h>
#include <WiFi.h>

extern "C" {
  #include "esp_https_ota.h"
  #include "esp_crt_bundle.h"   // 공인 인증서 검증에 루트 번들 사용
}

#ifndef OTA_BIN_URL
#define OTA_BIN_URL "https://cdn.example.com/fw/app.bin"
#endif

static esp_err_t do_https_ota(const char* url) {
  esp_https_ota_config_t cfg = {
    .http_config = &(esp_http_client_config_t){
      .url = url,
      .crt_bundle_attach = esp_crt_bundle_attach,  // 공인 CA 검증
      .timeout_ms = 20000,
      .keep_alive_enable = true,
    },
  };
  return esp_https_ota(&cfg);
}

void setup() {
  Serial.begin(115200);
  WiFi.begin("SSID","PASS");
  while (WiFi.status() != WL_CONNECTED) { delay(200); Serial.print("."); }
  Serial.println("\nWiFi OK");

  // 실제에선 latest.json을 먼저 조회 후 버전/URL 결정을 권장
  esp_err_t ret = do_https_ota(OTA_BIN_URL);
  if (ret == ESP_OK) {
    Serial.println("[OTA] OK → reboot");
    ESP.restart();
  } else {
    Serial.printf("[OTA] FAIL: %s\n", esp_err_to_name(ret));
  }
}

void loop() {}
```

## 7) 버전 메타데이터(JSON) & 메뉴 UX

<strong>메타(JSON) 예시</strong> (latest.json):

```bash
{
  "version": "1.2.3",
  "min_required": "1.1.0",
  "board": "esp32s3",
  "bin_url": "https://cdn.example.com/fw/app_v1.2.3.bin",
  "sha256": "7b9f...c2",
  "notes_ko": "ECG 필터 개선, BLE 안정화"
}
```

<strong>흐름</strong>

1. 메뉴: “업데이트 확인” → latest.json GET
2. 현재 버전 \< min\_required → <strong>강제 업데이트 안내</strong>
3. sha256로 무결성 검증(선택) 후 다운로드/설치
4. 재부팅

<strong>UX 문구</strong>

- “새 버전 v1.2.3 발견 → 다운로드 → 설치 후 재부팅”
- “업데이트 중 전원 차단 금지”
- 실패시 자동 원복

## 8) 보안

### 8-1) 전송 보안(WSS/HTTPS)

- 개발: ws:///http:// 일시 사용
- 운영: <strong>wss:///https://</strong> + <strong>서버 신원 검증</strong> 필수

  - <strong>CA 검증(권장)</strong>: 루트 번들(esp\_crt\_bundle\_attach) 사용, 공인 인증서 자동 갱신(예: Let’s Encrypt)
  - <strong>핀닝(선택)</strong>: 인증서/공개키 지문을 펌웨어에 고정(교체 계획 필수)

### 8-2) 이미지 보안(SoC 레벨)

- <strong>Secure Boot v2</strong>: 서명된 펌웨어만 부팅
- <strong>Flash Encryption</strong>: 외부 플래시 평문 노출 방지
- <strong>Anti-rollback</strong>: 낮은 버전으로 다운그레이드 차단

> 출하 공정에서 활성화. 개발용 빌드와 분리 운용 권장.

## 9) 롤백/헬스체크/복구 전략

- 부트 후 <strong>핵심 태스크/Watchdog/자체 진단</strong> 통과 시에만 “새 슬롯 확정”
- 실패/부팅 루프 감지 시 <strong>자동 원래 슬롯 복귀</strong>
- 스트리밍 등 장시간 태스크가 있는 제품은 <strong>“헬스체크 완료 신호”</strong> 를 명시적으로 기록 후 확정

## 10) 배포 파이프라인

- <strong>CI</strong>(GitHub Actions 등):

  1. 빌드 → 2) version.h/체크섬 산출 → 3) .bin/latest.json 생성 → 4) S3 업로드 + 캐시 무효화
- <strong>CDN</strong>: CloudFront/Cloudflare로 전세계 레이턴시↓
- <strong>카나리아 배포</strong>: 1% → 10% → 50% → 100%, 실패율 임계치 초과 시 자동 중단
- (선택) <strong>MQTT</strong>: 디바이스 그룹별로 “업데이트 허용” 플래그 배포
