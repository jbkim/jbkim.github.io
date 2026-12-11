---
title: "Bluetooth 보안 문제 – SweynTooth"
date: 2020-03-09T01:16:17Z
lastmod: 2020-03-09T01:20:28Z
slug: "4662"
categories: ["Bluetooth"]
tags: ["bluetooth", "security"]
wp_id: 4662
orig_link: "http://openmicrolab.com/bluetooth-%eb%b3%b4%ec%95%88-%eb%ac%b8%ec%a0%9c-sweyntooth/"
missing_images: 0
---

블루투스 소프트웨어 스텍에서 발견된 문제들. 다수의 칩 벤더들의 SDK에 문제(deadlocks, crashes and buffer overflows or completely bypass security)가 있어서 패치가 제공되었다.

Table 1: Vulnerabilities type and affected vendors

<table>
<colgroup>
<col></colgroup>
<colgroup>
<col></colgroup>
<colgroup>
<col></colgroup>
<colgroup>
<col></colgroup>
<tbody>
<tr>
<td>

</td>
<td>

</td>
<td>

</td>
<td>

</td>
</tr>
<tr>
<td>Type</td>
<td>
Vulnerability Name
</td>
<td>
Affected Vendors
</td>
<td>CVE</td>
</tr>
<tr>
<td>

</td>
<td>

</td>
<td>

</td>
<td>

</td>
</tr>
<tr>
<td>
Crash
</td>
<td>

Link Layer Length Overflow

</td>
<td>
Cypress
</td>
<td><a href="https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2019-16336">CVE-2019-16336</a> (<a href="https://asset-group.github.io/disclosures/sweyntooth/disclosure.html#x1-110006.1">6.1</a>)</td>
</tr>
<tr>
<td></td>
<td></td>
<td>
NXP
</td>
<td><a href="https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2019-17519">CVE-2019-17519</a> (<a href="https://asset-group.github.io/disclosures/sweyntooth/disclosure.html#x1-110006.1">6.1</a>)</td>
</tr>
<tr>
<td></td>
</tr>
<tr>
<td></td>
<td>

</td>
<td>

</td>
<td>

</td>
</tr>
<tr>
<td></td>
<td>Truncated L2CAP</td>
<td>Dialog Semiconductors</td>
<td><a href="https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2019-17517">CVE-2019-17517</a> (<a href="https://asset-group.github.io/disclosures/sweyntooth/disclosure.html#x1-130006.3">6.3</a>)</td>
</tr>
<tr>
<td></td>
</tr>
<tr>
<td></td>
<td>

</td>
<td>

</td>
<td>

</td>
</tr>
<tr>
<td></td>
<td>Silent Length Overflow</td>
<td>Dialog Semiconductors</td>
<td><a href="https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2019-17518">CVE-2019-17518</a> (<a href="https://asset-group.github.io/disclosures/sweyntooth/disclosure.html#x1-140006.4">6.4</a>)</td>
</tr>
<tr>
<td></td>
</tr>
<tr>
<td></td>
<td>

</td>
<td>

</td>
<td>

</td>
</tr>
<tr>
<td></td>
<td>Public Key Crash</td>
<td>Texas Instruments</td>
<td><a href="https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2019-17520">CVE-2019-17520</a> (<a href="https://asset-group.github.io/disclosures/sweyntooth/disclosure.html#x1-160006.6">6.6</a>)</td>
</tr>
<tr>
<td></td>
</tr>
<tr>
<td></td>
<td>

</td>
<td>

</td>
<td>

</td>
</tr>
<tr>
<td></td>
<td>Invalid L2CAP Fragment</td>
<td>Microchip</td>
<td><a href="https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2019-19195">CVE-2019-19195</a> (<a href="https://asset-group.github.io/disclosures/sweyntooth/disclosure.html#x1-180006.8">6.8</a>)</td>
</tr>
<tr>
<td></td>
</tr>
<tr>
<td></td>
<td>

</td>
<td>

</td>
<td>

</td>
</tr>
<tr>
<td></td>
<td>Key Size Overflow</td>
<td>Telink Semiconductor</td>
<td><a href="https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2019-19196">CVE-2019-19196</a> (<a href="https://asset-group.github.io/disclosures/sweyntooth/disclosure.html#x1-190006.9">6.9</a>)</td>
</tr>
<tr>
<td>

</td>
<td>

</td>
<td>

</td>
<td>

</td>
</tr>
<tr>
<td>
Deadlock
</td>
<td>
LLID Deadlock
</td>
<td>
Cypress
</td>
<td><a href="https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2019-17061">CVE-2019-17061</a> (<a href="https://asset-group.github.io/disclosures/sweyntooth/disclosure.html#x1-120006.2">6.2</a>)</td>
</tr>
<tr>
<td></td>
<td></td>
<td>
NXP
</td>
<td><a href="https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2019-17060">CVE-2019-17060</a> (<a href="https://asset-group.github.io/disclosures/sweyntooth/disclosure.html#x1-120006.2">6.2</a>)</td>
</tr>
<tr>
<td></td>
</tr>
<tr>
<td></td>
<td>

</td>
<td>

</td>
<td>

</td>
</tr>
<tr>
<td></td>
<td>Sequential ATT Deadlock</td>
<td>STMicroelectronics</td>
<td><a href="https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2019-19192">CVE-2019-19192</a> (<a href="https://asset-group.github.io/disclosures/sweyntooth/disclosure.html#x1-170006.7">6.7</a>)</td>
</tr>
<tr>
<td></td>
</tr>
<tr>
<td></td>
<td>

</td>
<td>

</td>
<td>

</td>
</tr>
<tr>
<td></td>
<td>Invalid Connection Request</td>
<td>Texas Instruments</td>
<td><a href="https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2019-19193">CVE-2019-19193</a> (<a href="https://asset-group.github.io/disclosures/sweyntooth/disclosure.html#x1-150006.5">6.5</a>)</td>
</tr>
<tr>
<td>

</td>
<td>

</td>
<td>

</td>
<td>

</td>
</tr>
<tr>
<td>Security Bypass</td>
<td>Zero LTK Installation</td>
<td>Telink Semiconductor</td>
<td><a href="https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2019-19194">CVE-2019-19194</a> (<a href="https://asset-group.github.io/disclosures/sweyntooth/disclosure.html#x1-200006.10">6.10</a>)</td>
</tr>
<tr>
<td>

</td>
<td>

</td>
<td>

</td>
</tr>
</tbody>
</table>

Table 2: Vulnerabilities and SDK versions of the affected SoCs.\* indicates extra affected SoCs reported by the vendor not tracked by our team.

<table>
<colgroup>
<col>
<col>
<col>
<col>
<col></colgroup>
<tbody>
<tr>
<td>

</td>
<td>

</td>
<td>

</td>
<td>

</td>
<td>

</td>
</tr>
<tr>
<td>
Vuln.
</td>
<td>
SoC Vendor
</td>
<td>
SoC Model
</td>
<td>SDK Ver.</td>
<td>
Qualification ID(s)
</td>
</tr>
<tr>
<td>

</td>
<td>

</td>
<td>

</td>
<td>

</td>
<td>

</td>
</tr>
<tr>
<td></td>
<td>BLE Version 5.0/5.1</td>
<td></td>
<td>

</td>
<td></td>
</tr>
<tr>
<td><a href="https://asset-group.github.io/disclosures/sweyntooth/disclosure.html#x1-110006.1">6.1</a>,<a href="https://asset-group.github.io/disclosures/sweyntooth/disclosure.html#x1-120006.2">6.2</a></td>
<td>Cypress (PSoC 6)</td>
<td>CYBLE-416045</td>
<td>2.10</td>
<td>99158</td>
</tr>
<tr>
<td><a href="https://asset-group.github.io/disclosures/sweyntooth/disclosure.html#x1-150006.5">6.5</a>,<a href="https://asset-group.github.io/disclosures/sweyntooth/disclosure.html#x1-160006.6">6.6</a></td>
<td>Texas Instruments</td>
<td>CC2640R2</td>
<td>3.30.00.20</td>
<td>94079</td>
</tr>
<tr>
<td><a href="https://asset-group.github.io/disclosures/sweyntooth/disclosure.html#x1-190006.9">6.9</a>,<a href="https://asset-group.github.io/disclosures/sweyntooth/disclosure.html#x1-200006.10">6.10</a></td>
<td>Telink</td>
<td>TLSR8258</td>
<td>3.4.0</td>
<td>92269, 136037</td>
</tr>
<tr>
<td><a href="https://asset-group.github.io/disclosures/sweyntooth/disclosure.html#x1-170006.7">6.7</a></td>
<td>STMicroelectronics</td>
<td>WB55</td>
<td>1.3.0</td>
<td>111668</td>
</tr>
<tr>
<td><a href="https://asset-group.github.io/disclosures/sweyntooth/disclosure.html#x1-170006.7">6.7</a></td>
<td>STMicroelectroncis</td>
<td>BlueNRG-2</td>
<td>3.1.0</td>
<td>87428, 106700, 94075</td>
</tr>
<tr>
<td><a href="https://asset-group.github.io/disclosures/sweyntooth/disclosure.html#x1-140006.4">6.4</a></td>
<td>Dialog</td>
<td>DA1469X*</td>
<td>10.0.6</td>
<td>100899</td>
</tr>
<tr>
<td><a href="https://asset-group.github.io/disclosures/sweyntooth/disclosure.html#x1-130006.3">6.3</a></td>
<td>Dialog</td>
<td>DA14585/6*</td>
<td>6.0.12.1020</td>
<td>91436</td>
</tr>
<tr>
<td>

</td>
<td>

</td>
<td>

</td>
<td>

</td>
<td>

</td>
</tr>
<tr>
<td></td>
<td>BLE Version 4.2</td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td><a href="https://asset-group.github.io/disclosures/sweyntooth/disclosure.html#x1-110006.1">6.1</a>,<a href="https://asset-group.github.io/disclosures/sweyntooth/disclosure.html#x1-120006.2">6.2</a></td>
<td>Cypress (PSoC 4)</td>
<td>CYBL11573</td>
<td>3.60</td>
<td>62243, 136808, 79697, 82951, 79480</td>
</tr>
<tr>
<td><a href="https://asset-group.github.io/disclosures/sweyntooth/disclosure.html#x1-110006.1">6.1</a>,<a href="https://asset-group.github.io/disclosures/sweyntooth/disclosure.html#x1-120006.2">6.2</a></td>
<td>NXP</td>
<td>KW41Z</td>
<td>2.2.1</td>
<td>84040</td>
</tr>
<tr>
<td><a href="https://asset-group.github.io/disclosures/sweyntooth/disclosure.html#x1-140006.4">6.4</a></td>
<td>Dialog</td>
<td>DA14680</td>
<td>1.0.14.X</td>
<td>87407, 84084, 71309, 75255</td>
</tr>
<tr>
<td>

</td>
<td>

</td>
<td>

</td>
<td>

</td>
<td>

</td>
</tr>
<tr>
<td></td>
<td>BLE Version 4.1</td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td><a href="https://asset-group.github.io/disclosures/sweyntooth/disclosure.html#x1-150006.5">6.5</a></td>
<td>Texas Instruments</td>
<td>CC2540</td>
<td>1.5.0</td>
<td>23454, 127418</td>
</tr>
<tr>
<td><a href="https://asset-group.github.io/disclosures/sweyntooth/disclosure.html#x1-130006.3">6.3</a></td>
<td>Dialog</td>
<td>DA14580</td>
<td>5.0.4</td>
<td>83573</td>
</tr>
<tr>
<td><a href="https://asset-group.github.io/disclosures/sweyntooth/disclosure.html#x1-180006.8">6.8</a></td>
<td>Microchip</td>
<td>ATSAMB11</td>
<td>6.2</td>
<td>73346</td>
</tr>
<tr>
<td>

</td>
<td>

</td>
<td>

</td>
<td>

</td>
<td>

</td>
</tr>
<tr>
<td></td>
</tr>
</tbody>
</table>

#### 2.1 Attacks on IoT

Table 3: Products verified to be vulnerable

<table>
<colgroup>
<col>
<col>
<col>
<col>
<col></colgroup>
<tbody>
<tr>
<td>

</td>
<td>

</td>
<td>

</td>
<td>

</td>
<td>

</td>
</tr>
<tr>
<td>
Product
</td>
<td>Category</td>
<td>
BLE SoC
</td>
<td>
Vulnerability
</td>
<td>Impact</td>
</tr>
<tr>
<td>

</td>
<td>

</td>
<td>

</td>
<td>

</td>
<td>

</td>
</tr>
<tr>
<td>Eve Energy</td>
<td>Smart Home</td>
<td>
DA14680
</td>
<td>

(<a href="https://asset-group.github.io/disclosures/sweyntooth/disclosure.html#x1-140006.4">6.4</a>) Silent Length Overflow

</td>
<td>
Crash
</td>
</tr>
<tr>
<td>August Smart Lock</td>
<td>Smart Home</td>
<td>
DA14680
</td>
<td>

(<a href="https://asset-group.github.io/disclosures/sweyntooth/disclosure.html#x1-140006.4">6.4</a>) Silent Length Overflow

</td>
<td>
Crash
</td>
</tr>
<tr>
<td>

</td>
<td>

</td>
<td>

</td>
<td>

</td>
<td>

</td>
</tr>
<tr>
<td>
Fitbit Inspire
</td>
<td>
Wearables
</td>
<td>
CY8C68237
</td>
<td>
(<a href="https://asset-group.github.io/disclosures/sweyntooth/disclosure.html#x1-110006.1">6.1</a>) LL Length Overflow
</td>
<td>
Crash
</td>
</tr>
<tr>
<td></td>
<td></td>
<td></td>
<td>
(<a href="https://asset-group.github.io/disclosures/sweyntooth/disclosure.html#x1-120006.2">6.2</a>) LLID Deadlock
</td>
<td>
Crash
</td>
</tr>
<tr>
<td>

</td>
<td>

</td>
<td>

</td>
<td>

</td>
<td>

</td>
</tr>
<tr>
<td>CubiTag</td>
<td>Gadget Tracking</td>
<td>CC2640R2</td>
<td>
(<a href="https://asset-group.github.io/disclosures/sweyntooth/disclosure.html#x1-160006.6">6.6</a>) Public Key Crash
</td>
<td>Deadlock</td>
</tr>
<tr>
<td>

</td>
<td>

</td>
<td>

</td>
<td>

</td>
<td>

</td>
</tr>
<tr>
<td>eGeeTouch TSA Lock</td>
<td>Security</td>
<td>CC2540</td>
<td>
(<a href="https://asset-group.github.io/disclosures/sweyntooth/disclosure.html#x1-150006.5">6.5</a>) Invalid Connection Request
</td>
<td>Deadlock</td>
</tr>
<tr>
<td>

</td>
<td>

</td>
<td>

</td>
<td>

</td>
<td>

</td>
</tr>
<tr>
<td></td>
</tr>
</tbody>
</table>

문제가 있는 제품들

![](https://asset-group.github.io/disclosures/sweyntooth/Tables/prods_affected.png)

출처: [https://asset-group.github.io/disclosures/sweyntooth/](https://asset-group.github.io/disclosures/sweyntooth/)
