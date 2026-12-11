---
title: "ESP32 + PlatformIO에서 <WiFi.h>를 찾지 못하는 문제의 근본 원인 분석"
date: 2025-10-15T07:08:30Z
lastmod: 2025-10-15T07:08:30Z
slug: "t10"
categories: ["Development", "임베디드"]
tags: ["ESP32", "ldf", "PlatformIO", "websocket", "Wifi.h"]
tistory_id: 10
orig_link: "https://jbkimdev.tistory.com/10"
missing_images: 0
---

ESP32 기반 프로젝트에서 `WebSockets` 라이브러리를 컴파일하던 중, 다음과 같은 에러가 나옴

```
fatal error: WiFi.h: No such file or directory
 #include <WiFi.h>
          ^~~~~~~~
compilation terminated.
```

처음엔 단순히 경로 문제로 생각했지만, 분석해보니 PlatformIO의 <strong>LDF (Library Dependency Finder)</strong> 동작 방식과 라이브러리 구조의 근본적인 설계 이슈가 맞물려 있었음.

---

### 문제의 근본 원인 - 2가지 원인

#### LDF (Library Dependency Finder) 동작 방식

PlatformIO는 빌드 시 <strong>의존성 자동 탐색기</strong>인 LDF를 통해 필요한 라이브러리를 찾는다.

1. 소스 코드에서 `#include`를 스캔
2. 라이브러리 간 의존성 트리 구성
3. 필요한 include path를 컴파일러에 전달

<strong>문제는, LDF가 모든 의존성을 정확히 감지하지 못한다는 점</strong>

---

#### WebSockets 라이브러리의 구조적 한계

`WebSockets` 라이브러리는 ESP8266, ESP32, RP2040 등 여러 플랫폼을 지원합니다. 소스 내부를 보면 다음과 같은 조건부 include가 있습니다:

```
#if defined(ESP8266)
  #include <ESP8266WiFi.h>
#elif defined(ESP32)
  #include <WiFi.h>
  #include <WiFiClientSecure.h>
#endif
```

즉, `ESP32`가 정의되어 있을 때만 `WiFi.h`를 include합니다. 이런 “조건부 include”는 LDF가 정적으로 분석할 때 인식하지 못합니다.

---

#### 실제 library.json 문제

WebSockets의 `library.json` 파일에는 `WiFi` 의존성이 명시되어 있지 않았습니다.

```
{
    "name": "WebSockets",
    "version": "2.7.1",
    "frameworks": "arduino",
    "platforms": "*"
    // ❌ dependencies 항목이 없음
}
```

결과적으로, PlatformIO는 WiFi를 필요 라이브러리로 인식하지 못했고, WiFi의 include path가 빌드 경로에 추가되지 않음.

---

### 컴파일러는 실제로 이렇게 동작

```
xtensa-esp32s3-elf-g++ ... \
  -I.pio/libdeps/WebSockets/src \
  # WiFi 라이브러리 경로 없음!
```

즉, `include path`에 WiFi가 없기 때문에 <strong>“No such file or directory”</strong> 에러가 발생한 것입니다.

---

### 해결 방법

#### `library.json` 수정

WebSockets의 `library.json` 파일을 아래와 같이 수정함

```
{
    "name": "WebSockets",
    "description": "WebSocket Server and Client for Arduino based on RFC6455",
    "dependencies": {
        "WiFi": "*",
        "WiFiClientSecure": "*"
    },
    "frameworks": "arduino",
    "platforms": "*",
    "version": "2.7.1"
}
```

이렇게 하면 LDF가 WiFi 의존성을 인식하고, 컴파일 시 WiFi의 경로를 자동으로 추가된다.

---

#### `platformio.ini` 정리

```
# ✅ 수정 전
lib_deps =
    Wire
    SPI
    WiFi
    WebSockets

# ✅ 수정 후
lib_deps =
    WebSockets
    BioAlgos
    adafruit/Adafruit MAX1704X @ ^1.0.3
```

<strong>Wire, SPI, WiFi 등은 ESP32 Arduino 프레임워크에 내장되어 있으므로 `lib_deps`에서 제거하는 것이 좋음</strong>

---

#### LDF 모드 수정

```
lib_ldf_mode = deep+
```

기본값 `chain+`에서 `deep+`로 변경하면 조건부 include도 감지할 확률이 높아짐

---

### 근본 원인: 라이브러리 설계와 LDF의 한계

- <strong>WebSockets의 설계상 제약</strong> – 여러 플랫폼을 하나의 코드로 지원하려다 의존성 명시 누락
- <strong>PlatformIO의 한계</strong> – #ifdef 기반 조건부 컴파일은 정적 분석으로 정확히 예측 불가

### 8️⃣ 최종 정리

<table>
<thead>
<tr>
<th>질문</th>
<th>답변</th>
</tr>
</thead>
<tbody>
<tr>
<td>누가 <code>library.json</code>을 만드는가?</td>
<td>라이브러리 제작자</td>
</tr>
<tr>
<td>우리가 수정한 건?</td>
<td>로컬 복사본 (임시 해결)</td>
</tr>
<tr>
<td>왜 제작자가 누락했나?</td>
<td>멀티플랫폼 복잡성 + Arduino IDE 관행</td>
</tr>
<tr>
<td>근본 해결책은?</td>
<td>PR 또는 patches 관리</td>
</tr>
<tr>
<td>현재 해결책의 유효성?</td>
<td>프로젝트 내에서는 완벽히 동작</td>
</tr>
</tbody>
</table>

---

### 결론

- 라이브러리 의존성은 반드시 <strong>명시적으로 선언</strong>해야 한다.
- 조건부 컴파일은 LDF 탐색을 어렵게 만든다.
- 프레임워크 내장 라이브러리는 `lib_deps`에 넣지 않는 것이 좋다.
- LDF 모드는 빌드 성공 여부에 큰 영향을 준다.
