# UI Bowl 적용 전 실제 운영 화면

- Render 서비스: `propsight` (`https://propsight-zmrz.onrender.com/`)
- 기존 Live 배포 커밋: `a7e28cad2bd6cc500b15c35179e682a6130e46ba`
- 저장 날짜·도구: 2026-10-26 · Codex
- 내용: 해당 커밋의 `frontend/`, `backend/`, `Dockerfile`, `render.yaml`

Render 화면에서 배포 직전 `Live`로 표시된 커밋을 기준으로 저장했다. 앱 소스만 보관하며 데이터베이스와 비밀 환경 변수는 포함하지 않는다.

롤백하려면 Render의 이전 배포 `a7e28ca`를 선택해 **Rollback** 한다. Git 커밋 또는 `pre-ui-bowl-live-20261026` 태그로 다시 배포해도 된다. 복원 후 `/health`, 로그인, 카카오맵, 기록 조회를 확인한다.
