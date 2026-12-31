# OpenMicroLab

https://openmicrolab.dev 의 Hugo 소스. 2010–2022년 openmicrolab.com(WordPress)과 jbkimdev.tistory.com 글을 옮겨 왔고, 새 글도 여기서 씀.

- 글: `content/posts/<날짜>-<이름>/index.md` (이미지는 같은 폴더)
- 배포: `master` 에 push 하면 GitHub Actions(`.github/workflows/pages.yml`)가 비밀정보 검사 → 빌드 → Pages 배포
- 커밋 전 비밀정보 검사: `ln -sf ../../scripts/pre-commit .git/hooks/pre-commit`

변환 스크립트와 원본 백업은 이 저장소에 두지 않음(비공개 작업 폴더에서 관리).

## 화면에서 쓰기

https://openmicrolab.dev/admin/ 에서 글과 이미지를 넣고 **저장**을 누르면 `master`에 commit되고, 1~2분 뒤 사이트에 나옴.

- 첫 로그인: GitHub에서 fine-grained token을 만들어(저장소는 `jbkim.github.io` 하나만, 권한은 Contents: Read and write) "토큰으로 로그인"에 넣음. 토큰은 그 브라우저에 저장되므로 공용 PC에서는 쓰지 않음
- 이미지: 본문에 붙여넣거나 끌어다 놓음. 1600px 이하 WebP로 자동 변환돼 글 폴더에 저장됨
- 바로 공개하지 않으려면 "비공개(초안)로 저장"을 켬. 단, 저장소가 공개라 GitHub에서는 초안도 보임
- 비밀정보 검사는 commit 뒤 배포 단계에서만 돎. 걸리면 배포는 막히지만 내용은 이미 공개 저장소에 올라간 상태이므로, 저장 전에 직접 확인함
- 옛 글(2010~2022년에서 옮긴 글)은 본문이 HTML이라 목록에 나오지 않음. 파일을 직접 고침
- 설정: `static/admin/config.yml`

## 새 글 쓰기

### 1. 글 폴더 만들기

```sh
cd ~/github/jbkim.github.io
hugo new content posts/2026-12-16-esp32-ble-scan/index.md
```

- 폴더 이름 : `YYYY-MM-DD-영문-주소`. 날짜 뒤 부분이 글 주소가 됨 → `https://openmicrolab.dev/2026/12/esp32-ble-scan/`
- 주소 부분은 영문 소문자, 숫자, `-` 만 씀(한글 주소는 링크로 옮길 때 깨져 보임)
- 새 글은 `draft: true` 로 시작함. 이 상태로 push 해도 사이트에 나오지 않음

### 2. 내용 쓰기

`index.md` 앞부분(front matter)

| 항목 | 내용 |
|---|---|
| `title` | 글 제목 |
| `date` | 작성 시각. 미래 시각이면 그 시각 전까지 사이트에 안 나옴 |
| `slug` | 글 주소. 폴더 이름에서 자동으로 채워짐 |
| `draft` | `true` 면 비공개, 게시할 때 `false` 로 바꿈 |
| `categories` | 기존 분류를 우선 씀. 예: `["IoT"]`, `["Development", "Tool"]`, `["HealthCare"]`, `["AI"]`, `["Thought"]` |
| `tags` | 자유 키워드. 예: `["ESP32", "BLE"]` |

본문은 Markdown

- 소제목 `## `, 목록 `- `, 코드 블록은 ```` ```c ```` 처럼 언어 이름을 붙임
- 이미지 : 파일을 글 폴더에 넣고 `![회로 연결](wiring.jpg)`. 사진은 가로 1600px 이하로 줄여서 넣음
- 링크 : `[표시 글자](https://주소)`
- 첫 문단이 목록 화면의 요약으로 쓰임

### 3. 미리 보기

```sh
hugo server -D
```

http://localhost:1313 에서 초안(draft)까지 보임. 파일을 저장하면 화면이 바로 바뀜. 끝나면 Ctrl+C.

### 4. 게시

```sh
# draft: true → false 로 바꾼 뒤
git add content/posts/2026-12-16-esp32-ble-scan
git commit -m "글 추가: ESP32 BLE 스캔"
git push
```

push 후 1~2분 뒤 사이트에 반영됨. 진행 상황은 GitHub 저장소의 Actions 탭에서 확인함.

### 고치기, 내리기

- 고치기 : `index.md` 수정 → commit → push
- 잠시 내리기 : `draft: true` 로 바꿔 push
- 지우기 : 글 폴더 삭제(`git rm -r content/posts/<폴더>`) → commit → push

### Claude Code로 쓰기

Claude Code에서 `/blog-post` 뒤에 초안이나 방향을 적으면 글 작성 → 미리 보기 → (승인 후) 게시까지 진행함.

```
/blog-post nRF52840에서 MAX30003 SPI 연결하다 막힌 점 정리. 클럭 극성 설정이 원인이었음
/blog-post ~/Desktop/메모.md 를 다듬어서 게시
```
