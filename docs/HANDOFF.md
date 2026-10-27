# 작업 핸드오프

- 마지막 작업자: Codex, 2026-10-26
- 단계: UI Bowl 화면·로그인·지도 마커와 Wakefield 색상 적용 후 운영 배포 완료

## 현재 상태

- 지도 중심 화면을 디스코 참조의 흰색 기록 목록 레일, 파란색 강조색, 왼쪽 상세 패널·탭 구조로 정리했다.
- 상세 탭은 기존 기록 수정, 공공자료 조회, 첨부파일, 메모 변경 이력을 기존 API와 연결한다. 백엔드 데이터 모델과 API는 변경하지 않았다.
- 핀 찍기와 구역 그리기 버튼, Kakao DrawingManager `drawend`, 핀/구역 저장 분기, 취소·재시도 흐름은 유지했다.
- 상세 화면 전환 시 현장 메모·저장 노트와 각 탭의 컴포넌트를 마운트 상태로 유지해 입력값과 패널 상태가 초기화되지 않도록 했다.
- `design-references/ui-bowl/`에 사용자가 제공한 151장 전체와 URL·해시 목록, 적용 코드를 저장했다. 개인 라이브러리 항목은 `/Users/ju/Documents/Codex/ui-library/components/20261026-ui-bowl-disco-map-and-listing-detail/`이다.
- GitHub `juvia2/PropSight`의 `main`에 UI 커밋 `94c0ec1`과 지도 시작 위치 보존 커밋 `87fe6ca`를 푸시했다. Render `propsight`에서 `87fe6ca`를 수동 배포했고 상태는 `Deploy succeeded | Live`다.
- 이후 로그인 화면과 원형 지도 마커 `acd8882`, 상세 이력·자료 스타일 `328364e`, Wakefield 색상(남색·빨강·회색·흰색) `51575f9`를 푸시했다. 최종 Render `Live`는 `51575f9`다.
- 배포 전 실제 Render 운영본 `a7e28ca`는 `design-backups/2026-10-26-live-before-ui-bowl/`과 Git 태그 `pre-ui-bowl-live-20261026`로 보관했다. 배포 전 GitHub `main`인 `6127e13`도 `design-backups/2026-10-26-production-before-ui-bowl/`과 태그 `pre-ui-bowl-20261026`에 보관했다.

## 검증 결과

- `frontend`의 `npm run build` 통과. `npm run lint`는 기존 `useRecords.js`의 effect 경고 2건만 출력했다.
- `design-preview.html`에서 목록 펼치기, 기록 선택, 상세 탭 전환 및 데스크톱·모바일 배치를 확인했다.
- 필터의 팀·작성자·내 팀·내 기록 옵션을 화면에서 확인했고, 저장 노트 검색과 패널 접기 상태가 상세 화면 왕복 후 유지됨을 확인했다. 상세 수정 입력도 탭 왕복 후 유지됨을 확인했다.
- 현재 폴더에는 `frontend/.env.local`이 없어 실제 카카오맵과 서버 저장을 끝까지 실행하지 못했다. 샘플 지도 시안과 실제 지도를 구분해야 한다.
- 151개 이미지 파일의 PNG 형식을 확인해 다운로드했으며 `index.json`에 SHA-256을 기록했다.
- Render 빌드 로그에서 프런트엔드·컨테이너 빌드 성공, `87fe6ca`의 `Live` 전환을 확인했다. 운영 `/health`는 `{"status":"ok","database":"PostGIS"}`를 반환했다.
- 캐시를 우회한 운영 HTML이 이번 배포의 `/assets/index-WMyHyNPO.js`, `/assets/index-m-DS-uVI.css`를 제공하는 것을 확인했다.
- 실제 기존 `Live` 커밋 `a7e28ca`와 배포 커밋 `87fe6ca`를 비교하면 변경 파일은 프런트엔드 UI에만 있고 `backend/`, `Dockerfile`, `render.yaml`, `useKakaoMap.js`는 동일하다.
- 사용자 로그인 후 운영 앱에서 카카오맵 로딩과 기존 기록 조회를 확인했다. 기존 기록의 `기록`, `건물·토지`, `첨부`, `변경 이력` 탭이 열리고 오류 표시가 없었다.
- 핀 찍기와 구역 그리기를 각각 실제 지도에서 시작하고 `그리기 취소`로 종료했다. 지도에 도형을 놓거나 기록을 저장하지 않았고 임시 입력을 지웠다. 팀·작성자 필터와 지적도·자료 조회·내 팀·내 기록·전체 옵션, 위치 검색의 열기·닫기도 확인했다.
- 최종 버전에서 `npm run build` 통과, `npm run lint`는 기존 effect 경고 2건만 출력했다. 로그인·지도·상세 이력의 색상 시안을 확인했고 운영 앱에서 새 CSS, 빨간 버튼, 카테고리 색, 이력 탭 선택선과 수정 강조색을 확인했다.

## 다음 작업

1. 실제 신규 핀·구역 저장과 실패 재시도, 기록 수정·첨부 업로드처럼 데이터가 바뀌는 경로가 필요해지면 테스트 기록과 계정 권한을 정해 검증한다.
2. 배포 뒤 실제 사용에서 문제 제보가 있으면 먼저 `51575f9`의 변경을 확인하고, 필요한 경우 Render의 이전 배포 `a7e28ca`로 롤백한다.
3. 오래된 `README.md`의 실행 경로를 현재 폴더 기준으로 정리한다.

## 막힌 점

- 기존 데이터를 바꾸지 않기 위해 운영 DB에 신규 핀·구역을 실제로 저장하거나 수정·삭제·첨부 업로드는 실행하지 않았다. 따라서 저장 API의 종단 간 결과는 이번 검증 범위 밖이다.
- 이 공유 로컬 폴더에는 Git 저장소가 없다. 커밋과 푸시는 별도 복제본 `/private/tmp/propsight-deploy-20261026`에서 진행했다.
