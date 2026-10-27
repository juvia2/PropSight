# UI Bowl 적용 전 GitHub main

- 원본: `https://github.com/juvia2/Propsight`의 `main`
- 기준 커밋: `6127e1337da82fbdb1eb5dac94b36b40cdac1974`
- 저장 날짜: 2026-10-26, Codex
- 내용: 당시 `frontend/`, `backend/`, `Dockerfile`, `render.yaml`의 소스 사본

이 폴더는 배포 작업 직전 GitHub `main`을 별도로 보관한다. 당시 Render의 실제 `Live` 화면은 이보다 이전인 `a7e28ca`였으며, 정확한 운영 화면은 `../2026-10-26-live-before-ui-bowl/`에 저장했다. 비밀 환경 변수와 데이터베이스 내용은 포함하지 않는다. UI Bowl 적용은 프런트엔드 변경이며 백엔드 소스와 DB 스키마는 변경하지 않는다.

## 롤백

GitHub `main`의 배포 전 상태로 돌아가려면 기준 커밋 `6127e1337da82fbdb1eb5dac94b36b40cdac1974` 또는 `pre-ui-bowl-20261026` 태그를 Render에서 배포한다. **실제 기존 운영 화면**으로 돌아가려면 `../2026-10-26-live-before-ui-bowl/`의 안내대로 `a7e28ca`를 롤백한다.

복원 후 `/health`와 실제 화면의 로그인·카카오맵·기록 조회를 확인한다. 이 백업은 앱 코드만 담으므로 데이터베이스 복원이 필요한 상황에는 별도 DB 백업이 필요하다.
