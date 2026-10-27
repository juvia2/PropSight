# 기존 UI 백업

2026-10-23 UI 변경 전의 화면 구성 파일입니다. 이 폴더의 파일은 수정하지 마세요.

기존 디자인으로 되돌리려면 프로젝트 루트에서 다음 명령을 실행하세요.

```sh
cp design-backups/2026-10-23-original-ui/Dashboard.jsx frontend/src/Dashboard.jsx
cp design-backups/2026-10-23-original-ui/App.css frontend/src/App.css
cp design-backups/2026-10-23-original-ui/App.jsx frontend/src/App.jsx
cp design-backups/2026-10-23-original-ui/components/RecordSidebar.jsx frontend/src/components/RecordSidebar.jsx
cp design-backups/2026-10-23-original-ui/components/MapPanel.jsx frontend/src/components/MapPanel.jsx
cp design-backups/2026-10-23-original-ui/components/DashboardControls.jsx frontend/src/components/DashboardControls.jsx
```

새로 추가된 `Workspace.css`, `SavedNotes.jsx`, 시안 페이지 파일은 기존 디자인에서 사용하지 않으므로 남아 있어도 화면에 영향을 주지 않습니다.
