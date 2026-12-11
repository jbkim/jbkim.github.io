---
title: "Eagle CAD로 작업한 PCB에 이미지 파일 넣기"
date: 2012-06-18T11:12:14Z
lastmod: 2012-06-18T11:12:14Z
slug: "2302"
categories: ["Open Source Hardware"]
tags: ["EagleCAD", "Eagle CAD ulp", "eagle cad logo"]
wp_id: 2302
orig_link: "http://openmicrolab.com/eagle-cad%eb%a1%9c-%ec%9e%91%ec%97%85%ed%95%9c-pcb%ec%97%90-%ec%9d%b4%eb%af%b8%ec%a7%80-%ed%8c%8c%ec%9d%bc-%eb%84%a3%ea%b8%b0/"
missing_images: 3
---

Eagle CAD로 PCB작업을 하다보면 회사 로고 같은 이미지를 PCB에 넣을 때가 있다.

방법은 다음과 같다.

1\. 원하는 그림을 그림판에서 불러와서 단색 BMP로 저장을 한다.

2\. 새로 프로젝트를 만들고, 보드 파일을 연후에 , File \> Run \> “import-bmp.ulp”을 실행한다.

3\. 윈도우가 하나 뜨면 OK버튼을 누르고, BMP 파일을 불러온다.

4\. 단색 BMP로 저장을 했기 때문에 다음과 같이 사용할 색깔이 2가지 색으로 나온다.

검적색으로 된 부분만 필요하므로 검정색만 선택을 한다.

<em>(원본 이미지 유실)</em>

5\. 이미지 파일에 대해 지정하는 옵션이다. 사이즈를 조정하는 것과, 레이어를 선택하는 옵션이다. 아무 선택도 하지 않으며면 200번째 레이어에 1:1로 이미지가 들어간다.

<em>(원본 이미지 유실)</em>

6\. Run script를 클릭한다.

이 스크립트가 실행이 되면 다음과 같이 보드파일에 BMP 파일이 레이어 200에 표시가 된다.

<em>(원본 이미지 유실)</em>

7\. 나중에도 이것을 사용하기 위해 라이브러리도 만들어 놓으면 편하다.

이 로고 파일을 Group으로 선택을 한후 Copy한다.

8\. Control Panel에서 라이브러리를 하나 만들고 Package에서 새로운 Package를 만든다.

여기서 Edit \> Paste를 하면 된다.

이 라이브러리의 symbol은 박스 하나 정도로 간단히 만들면 다른 프로젝트에서도 계속해서 사용이 가능하다.
