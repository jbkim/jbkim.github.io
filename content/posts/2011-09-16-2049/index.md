---
title: "임베디드보드에서 트위터하기 2 – 아두이노를 이용한 트위터"
date: 2011-09-16T06:35:43Z
lastmod: 2011-09-16T06:35:43Z
slug: "2049"
categories: ["Open Source Hardware"]
tags: ["트위터", "Arduino", "아두이노", "Twitter", "twitter library for arduino"]
wp_id: 2049
orig_link: "http://openmicrolab.com/%ec%9e%84%eb%b2%a0%eb%94%94%eb%93%9c%eb%b3%b4%eb%93%9c%ec%97%90%ec%84%9c-%ed%8a%b8%ec%9c%84%ed%84%b0%ed%95%98%ea%b8%b0-2-%ec%95%84%eb%91%90%ec%9d%b4%eb%85%b8%eb%a5%bc-%ec%9d%b4%ec%9a%a9%ed%95%9c/"
missing_images: 2
---

이전에 올린 [임베디드보드에서 트위터하기의 2번째 버젼으로 아두이노를 이용해서 트위터하는 방법에 대한 분석자료입니다.
관련 자료: http://www.arduino.cc/playground/Code/TwitterLibrary
역시 proxy 사용해서 구현을 하고있는데 이전의 Supertweet.net 보다는 간단한 것 같지만, 테스트를 해보니 단점은 같은 내용의 메시지를 연속해서 보내면 에러가 난다. 아마도 스팸성 트윗을 걸러내기 위한 조치 같네요.](http://liketheocean.tistory.com/150)

[<em>(원본 이미지 유실)</em>](http://arduino-tweet.appspot.com/)

먼저 [http://arduino-tweet.appspot.com/](http://arduino-tweet.appspot.com/) 에 접속을 해서 사용하는 트위터 아이디의 토큰을 받는다.
이 토큰은 아래 소스에서 사용이 된다.

트위터 라이브러리 소스

#define LIB\_DOMAIN “arduino-tweet.appspot.com”

bool Twitter::post(const char \*msg)
{
DNSError err = EthernetDNS.resolveHostName(LIB\_DOMAIN, server);
if (err != DNSSuccess) {
return false;
}
parseStatus = 0;
statusCode = 0;
if (client.connect()) {
client.println(“POST http://” LIB\_DOMAIN “/update HTTP/1.0”);
client.print(“Content-Length: “);
client.println(strlen(msg)+strlen(token)+14);
client.println();
client.print(“token=”);
client.print(token);
client.print(“&status=”);
client.println(msg);
} else {
return false;
}
return true;
}

위 소스에서 보듯이 먼저 arduino-tweet.appspot.com에 80 port로 접속을 한후 메시지를 보내는 형태인데, 실제 보내지게 되는 메시지는 다음과 같다. (\* 아래 토큰은 남용을 방지하기 위해 임의로 바꿈)

POST [http://arduino-tweet.appspot.com/update](http://arduino-tweet.appspot.com/update) HTTP/1.0
Content-Length: 79

token=3737638B3-rfAUaR3oPmUZdhVXwpK3xSqBON6BBMVNWgsoqUaD&status=Hello, World 1!

Content-Length는 token의 길이 + 메시지의 길이 + 나머지 문자 14 바이트의 문자(token=과 &status=)이며, 실제 메시지는 &status=이후에 들어간다. 여기서는 Hello, World 1!

<em>(원본 이미지 유실)</em>

문제는 이런 트윗의 내용이 암호화가 되지 않고 전송이 되므로 Wireshark같은 스니퍼로 패킷을 잡으면 내용이 그대로 노출이 된다. 아무튼 임베디드 보드에서도 간단히 트위터를 사용이 가능하다.
