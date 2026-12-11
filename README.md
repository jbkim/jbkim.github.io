# OpenMicroLab

2010–2022년 openmicrolab.com(WordPress) 글을 옮겨 온 Hugo 블로그.

- 글: `content/posts/<날짜>-<WP id>/index.md` (이미지는 같은 폴더)
- 로컬 미리보기: `hugo server` → http://localhost:1313
- 배포: `master` 에 push 하면 GitHub Actions(`.github/workflows/pages.yml`)가 비밀정보 검사 → 빌드 → Pages 배포
- 커밋 전 비밀정보 검사: `ln -sf ../../scripts/pre-commit .git/hooks/pre-commit`

변환 스크립트와 원본 백업은 이 저장소에 두지 않음(비공개 작업 폴더에서 관리).
