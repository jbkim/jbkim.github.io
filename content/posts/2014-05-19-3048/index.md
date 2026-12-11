---
title: "Eagle CAD로 거버만들때 주의사항"
date: 2014-05-19T01:38:25Z
lastmod: 2018-06-07T04:21:09Z
slug: "3048"
categories: ["Development", "Tool"]
tags: ["pcb", "Eagle", "Eagle CAD", "거버"]
wp_id: 3048
orig_link: "http://openmicrolab.com/eagle-cad%eb%a1%9c-%ea%b1%b0%eb%b2%84%eb%a7%8c%eb%93%a4%eb%95%8c-%ec%a3%bc%ec%9d%98%ec%82%ac%ed%95%ad/"
missing_images: 1
---

이전에 작성한 포스팅 [Eagle CAD](/2012/03/2264/)에서 거버 만들기는 일반적으로 2층 PCB의 경우 bottom에 부품이 없을 경우를 가정한다. 만약 bottom면에 부품을 실장을 하거나, [PCB에 이미지를 넣을 경우](/2012/06/2302/)는 기본으로 설정된 레이어 이외의 레이어를 사용하므로, 거버를 만들때 추가적인 레이어가 선택이 되도록 해야 한다.

Bottom면에 부품을 실장할 경우는 Silk screen solder를 추가한다. 즉 거버파일을 만드는 단계에서 <strong>gerb274x.cam를 선택하고 작업을 할때 Silk screen SOL을 만들고 파일 확장자는 \*.pls로 해서 작업을 하면 된다.</strong>

<em>(원본 이미지 유실)</em>

<strong>이렇게 할 경우 최종 거버파일은 10개가 된다.</strong>

- Component side – \*.cmp
- Solder side – \*.sol
- Silk screen CMP – \*.plc
- <strong>Silk screen SOL – \*.pls \<= 추가된 거버 데이터</strong>
- Solder stop mask CMP – \*.stc
- Soler stop mask SOL – \*.sts
- Drill rack data – \*.drl
- Excellon drill description – \*.drd
- Excellon drill took description – \*.dri
- Gerber photoplotter information data – \*.gpi

그리고 만들어진 거버데이터는 반드시 확인하기~~

Eagle CAD 8.6 이후부터는 거버파일 만들기가 더 쉬워짐: 이 [내용](https://www.autodesk.com/products/eagle/blog/autodesk-eagle-8-6-release-announcement/) 참고
