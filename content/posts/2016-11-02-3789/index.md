---
title: "Meshlab 빌드"
date: 2016-11-02T06:46:53Z
lastmod: 2016-11-02T06:46:53Z
slug: "3789"
categories: ["3D Printer", "Development"]
tags: ["Cura", "3D Printing", "Meshlab", "Meshlab 빌드"]
wp_id: 3789
orig_link: "http://openmicrolab.com/meshlab-%eb%b9%8c%eb%93%9c/"
missing_images: 0
---

[Meshlab](http://meshlab.sourceforge.net/)은 3D프린팅에 필요한 파일의 메쉬를 수정할 수 있는 툴로 오픈소스이며, 3가지 OS를 지원한다. 그리고 [웹에서 구현](http://www.meshlabjs.net/)한 버전도 있다.

![](eye_cropped_x9neij.png)

이 소스를 빌드하려면 다음과 같은 3가지 소스가 필요하다.
<strong>\* 필요한 소스들 3가지</strong>

- [MeshLab 소스 코드](https://sourceforge.net/projects/meshlab/files/meshlab/MeshLab%20v1.3.3/)
- [VCG 라이브러리](http://vcg.isti.cnr.it/vcglib/)
  위 2개의 코드를 [https://sourceforge.net/projects/meshlab/files/meshlab/MeshLab%20v1.3.3/](https://sourceforge.net/projects/meshlab/files/meshlab/MeshLab%20v1.3.3/)
  에서 받을 수 있다.
- [Qt](https://www.qt.io/) : [Qt의 아카이브](http://download.qt.io/archive/qt/)에서 호스트에 따른 버전을 다운로드한다.

<strong>\* VS(Visual Studio)로 컴파일하기</strong>
<strong>1. QT 컴파일</strong>
(1) QT소스의 압축을 풀고, VS(Visual Studio) Command prompt를 실행하여 해서 다음과 같이 설정을 한다.
(2) 만약 VS가 여러 버전이 설치되어 있다면,

> set QMAKESPEC=win32-msvc2008

를 입력하여 컴파일러 버전을 설정해야 함. 만약 VS가 2008만 설치되어 있다면 이 과정은 생략해도 됨
(3) 다음과 같은 절차로 QT를 컴파일

> configure -debug-and-release
> qmake 컴파일 및 실행. \<= VS에 대한 makefile을 생성하는 과정
> nmake

를 입력하여 QT 전체를 다시 컴파일

<strong>2. MeshLab 컴파일</strong>
(1) VS prompt 상에서 다음과 같이 입력하여 환경변수를 잡아 줌

> set QTDIR=C:\\Qt\\4.6.3
> set PATH=C:\\Qt\\4.6.3\\bin
> set VCPATH=C:\\Program Files\\Microsoft Visual Studio 9.0\\VC\\bin
> set PATH=%PATH%;%VCPATH%;%SystemRoot%\\System32
> set QMAKESPEC=win32-msvc2008

(2) VCG라이브러리의 경로 설정
VCG Library의 경로를 meshlab 소스와 같은 레벨에 둔다.
(3) meshLab의 external 부분 컴파일
meshLab의 src\\external 로 이동하여 다음과 같이 입력하여 솔루션 파일을 만든다.

> qmake -tp vc -recursive external.pro

external.sln 파일이 생성된다. 이 파일을 VS로 열어서 솔루션을 다시 빌드한다.

(4) meshLab 소스 컴파일
meshlab의 src 로 이동하여 다음과 같이 입력하여 솔루션 파일 생성

> qmake -tp vc -recursive meshlabv12.pro

meshlabv12.sln 파일이 생성됨.

이것을 VS로 열어서 빌드한다. (솔루션 속성에서 시작 프로젝트를 meshlab프로젝트로 설정한다.)
\* io\_3ds가 link 에러가 발생하면 제거.
(5) meshLab의 src\\distrib로 이동하면 빌드된 파일 meshlab.exe을 확인한다.
이 파일을 실행시 에러가 나면 QT\\Bin 에서 dll 파일을 동일 폴더에 복사해서 실행한다.

<strong>\* 트러블 슈팅</strong>
아래와 같은 에러가 나면 바이러스 체크프로그램을 끄고 다시 작업.
general error c101008d: Failed to write the updated manifest to the resource of file… Access is denied.

참고: [http://blog.csdn.net/zyjiang0571/article/details/7340650](http://blog.csdn.net/zyjiang0571/article/details/7340650)
