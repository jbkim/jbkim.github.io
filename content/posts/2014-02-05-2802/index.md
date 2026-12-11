---
title: "구글 검색 결과 숫자는 믿을 만한가?"
date: 2014-02-05T07:03:00Z
lastmod: 2014-02-05T07:33:19Z
slug: "2802"
categories: ["Tip"]
tags: ["구글 검색 결과 숫자", "Google search result count"]
wp_id: 2802
orig_link: "http://openmicrolab.com/%ea%b5%ac%ea%b8%80-%ea%b2%80%ec%83%89-%ea%b2%b0%ea%b3%bc-%ec%88%ab%ec%9e%90%eb%8a%94-%eb%af%bf%ec%9d%84-%eb%a7%8c%ed%95%9c%ea%b0%80/"
missing_images: 2
---

구글 검색을 하다보면 내가 검색한 검색어의 결과 숫자 및 시간이 다음과 같이 나온다.

> 검색결과 약 565,000개 (0.28초)

그리고 한 페이지당 10개씩 결과가 나오며 아래 그림과 같은 페이지가 표시된다.

<em>(원본 이미지 유실)</em>

검색 결과가 약 565,000이니 56,500개의 페이지가 나와야 한다. 하지만 페이지를 클릭해서 계속 가다보면 다음과 같은 메세지를 만난다.

> <em>관련성이 가장 높은 결과를 표시하기 위해 이미 표시된 226개와 매우 유사한 일부 항목을 생략했습니다.
> 원하시면 [생략된 결과를 포함하여 다시 검색](https://www.google.com/search?q=%EA%B5%AC%EA%B8%80+%EA%B2%80%EC%83%89+%EA%B2%B0%EA%B3%BC+%EC%88%AB%EC%9E%90&newwindow=1&safe=off&espv=210&es_sm=119&biw=1440&bih=735&filter=0)하실 수 있습니다.</em>

생략된 결과를 포함하여 다시 검색을 하면 페이지가 늘어난다. 하지만 56,500페이지까지 가지 않고, 90페이지에서 더이상 다음 페이지를 얻을 수 없다.

<em>(원본 이미지 유실)</em>

이렇게 나오는 원인을 찾아보니 구글에서 다음과 같은 설명이 나온다.

> ### Google search result count
>
> When you perform a search, the results are often displayed with the information: <strong>About XXXX results (X seconds).</strong>
>
> Google’s calculation of the total number of search results is an estimate. We understand that a ballpark figure is valuable, and by providing an estimate rather than an exact account, we can return quality search results faster.
>
> In addition, when you click on the next page of search results, the total number of search results can change. Google’s search index is constantly changing, and your second search results page may come from a slightly different version of the index than the first page.
>
> 출처 [https://support.google.com/webmasters/answer/70920?hl=en](https://support.google.com/webmasters/answer/70920?hl=en)

즉 검색 결과 숫자는 정확한 숫자가 아니라 추정된 숫자일뿐이다.
