---
title: "삼성 Artik Edge-to-cloud Security"
date: 2017-11-14T09:22:28Z
lastmod: 2017-11-14T09:42:30Z
slug: "4118"
categories: ["IoT", "Wireless"]
tags: ["IOT", "ARTIK", "보안", "Edge-to-cloud Security", "삼성 아틱", "아틱", "security"]
wp_id: 4118
orig_link: "http://openmicrolab.com/%ec%82%bc%ec%84%b1-artik-edge-cloud-security/"
missing_images: 2
---

삼성 아틱의 보안은 Edge-to-cloud Security라고 설명을 한다. 즉 칩레벨에서 부터 클라우드까지 보안요소가 있다는 얘기.

### Device Protection and Trusted Code Execution

Hardware의 경우 Device protection과 trusted code execution이 가장 중심이 되는 요소임.

<em>(다른 사이트 이미지라 옮기지 않음: <a href="http://artik.io/wp-content/uploads/2017/10/device-protection-2-1024x469.png">원래 주소</a>)</em>

- <strong>Secure Boot</strong>
  타겟 디바이스에서 동작하는 코드의 신뢰성을 보장이 필요
  소프트웨어는 타겟장치에서 코드 실행을 허용하기 위해 소프트웨어 공급자가 서명해야함.
- <strong>KMS infrastructure for code signing</strong>
  코드 서명을 쉽게하기위한 Key Management Service (KMS), ARTIK CodeSigner service, FIPS-certified hardware security modules (HSM)를 제공
- <strong>Secure Element</strong>
  각 디바이스에 SmartThings cloud에 등록된 private/public key쌍이 저장이 되어서 출시됨.
- <strong>Secure JTAG access</strong>
  JTAG을 사용시 패스워드 필요

### Protected Communications

디바이스와 클라우드 사이의 통신 보안

<em>(원본 이미지 유실)</em>

- <strong>Encryption</strong>
  [Transport Layer Security (TLS)](https://lesstif.gitbooks.io/web-service-hardening/content/ssl-tls-https.html) 또는 datagram transport layer security (DTLS)사용
  ARTIK modules also provide hardware acceleration (Crypto Engine) for AES and RSA encryption and decryption. Additionally, the ARTIK platform uses Elliptic Curve Diffie–Hellman (ECDH) for session encryption key generation, which provides a high level of protection with low power consumption.
- <strong>Authentication</strong>
  Public Key Infrastructure (PKI) 사용
- <strong>Easy secure onboarding</strong>
  Secure Device Registration (SDR): Mutual authentication between a gateway device and the cloud registration servers

### Edge-to-cloud Security

<em>(원본 이미지 유실)</em>
이 한장의 그림으로 지금까지 설명된 내용이 나와있음.

<strong>참고</strong>

- [https://www.artik.io/overview/samsung-artik-iot-security/device-protection/](https://www.artik.io/overview/samsung-artik-iot-security/device-protection/)
- [https://www.artik.io/overview/samsung-artik-iot-security/protected-communications/](https://www.artik.io/overview/samsung-artik-iot-security/protected-communications/)
- [https://www.artik.io/overview/samsung-artik-iot-security/edge-to-cloud-security/](https://www.artik.io/overview/samsung-artik-iot-security/edge-to-cloud-security/)
