# 프로젝트 개요

PropSight는 상업용 부동산 임장 지도 앱이다. 이 폴더의 현재 코드는 React/Vite 프런트엔드, FastAPI 백엔드, PostgreSQL/PostGIS 구성을 포함한다.

## 실제 작업 파일

- `frontend/`, `backend/`: 앱 코드.
- `README.md`, `ARCHITECTURE.md`, `DEPLOYMENT.md`: 실행·구조·배포 설명.
- `DESIGN_PREVIEW.md`: 현재 UI 시안 실행법. `design-preview-desktop.png`, `design-preview-mobile.png`는 2026-10-23의 이전 시안 이미지다.
- `design-references/ui-bowl/`: 사용자가 제공한 디스코 UI Bowl 화면 151장, 원본 URL 목록, 적용 코드 보관.
- `design-backups/2026-10-23-original-ui/`: 변경 전 UI 백업.
- `design-backups/2026-10-26-live-before-ui-bowl/`: UI Bowl 적용 직전 Render 실제 운영본(`a7e28ca`)의 앱 코드 백업.
- `design-backups/2026-10-26-production-before-ui-bowl/`: 배포 작업 직전 GitHub `main`(`6127e13`)의 앱 코드 백업.

## 작업 규칙

UI 시안의 샘플 지도와 실제 앱의 카카오맵을 구분한다. 저장 노트·현장 메모·필터·패널 접기 기능은 현재 화면에서 확인한다. `README.md`의 `/Users/ju/Documents/PropSight` 경로는 이 컴퓨터에 현재 없으므로, 명령을 실행할 때 이 폴더 경로를 기준으로 확인한다. 이 폴더에는 Git 저장소가 없다.

핀 찍기와 구역 그리기는 핵심 기능이다. UI 변경 시 `RecordSidebar` → `Dashboard.startDrawing` → `useKakaoMap`의 `drawend` → `useRecords.createRecord` 경로를 유지한다.
