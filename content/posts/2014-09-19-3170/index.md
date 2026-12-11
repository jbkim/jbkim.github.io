---
title: "3D 프린터 관련 용어 정리"
date: 2014-09-19T04:06:28Z
lastmod: 2016-10-07T07:11:47Z
slug: "3170"
categories: ["3D Printer"]
tags: ["3D 프린터 관련 용어", "raft", "skirt", "brim", "infill", "support"]
wp_id: 3170
orig_link: "http://openmicrolab.com/3d-%ed%94%84%eb%a6%b0%ed%84%b0-%ea%b4%80%eb%a0%a8-%ec%9a%a9%ec%96%b4-%ec%a0%95%eb%a6%ac/"
missing_images: 0
---

3D 프린팅에서 사용되는 용어중 “[과학과 교육 및 지속가능한 발전을 위한 저비용 3D프린팅](https://play.google.com/store/books/details?id=PVX_AAAAQBAJ)“과 Cura 프로그램의 help에서 발췌하여 [한글 번역](https://github.com/jbkim/Cura)을 한 것임.

### Infill

이것은 출력된 부품의 안쪽부분을 말한다. 이것은 매우 다양한 패턴으로 만들어질 수 있어서, 그냥 꽉 채우는 것보다는 필라멘트를 절약할 수 있게 된다.

### Skirt

skirt란 처음에 프린팅을 시작할 때, 노즐이 완전히 비어있으므로, 실제로 프린팅을 하기 전에 미리 조금 압출하는 플라스틱의 양을 말한다.

Cura – Skirt는 첫 번째 계층에서 오브젝트 주위에 그려진 라인입니다. 이것은 압출기에게 준비를 시키는데 도움을 줍니다. 그리고 오브젝트가 플랫폼에 맞는지 확인합니다.

![](Skirt.png)

### Brim

brim은 물체가 제작판 (bed)에 좀 더 잘 붙도록 하기 위해서 첫 번째 층을 약간 두껍게 하는데 이 추가적인 두께를 말한다.

Cura – Brim은 출력후 쉽게 떼어내기 위해 오브젝트 주위에 두꺼운 평면 한층을 추가하는 것입니다.

![](Support_Raft.png)

### Raft

모양이 틀어지는 것을 막기 위한 기술. 프린트되는 부품들이 제작판 (build surface) 위에 바로 만들어지는 것이 아니라, ‘raft’라고 불리는 물질 위에 만들어지는데, 이 raft만 나중에 쉽게 떼어내어 버릴 수 있다. Raft는 부품들보다 커야하며, 그러므로 더 큰 접착력을 가지고 있다. Heated build surface에서는 거의 사용되지 않는다. raft란 물체가 제작판 (bed)에 더 잘 붙어 있도록 하기 위한 방법으로, 플라스틱 필라멘트를 추가로 사용해서 한 개나 두 개의 층을 더 만드는 것을 말한다.

Cura – Raft는 출력물 아래에 두꺼운 레스터를 추가하고 이것과 오브젝트 사이에 얇은 인터페이스를 추가합니다. Raft를 활성화 하면 skirt가 비활성화된다.

### Support

support는 물체의 일부분을 지지하기 위해서 아래쪽에 만들어 주는, 플라스틱의 특별한 스폰지 형태의 구조인데, 매달려 있는 형태와 같이 달리 처리할 방법이 없는 경우에 사용된다.
