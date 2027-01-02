# AI_GUIDE.md — 두란노교회 공식 홈페이지 인수인계 문서

> **이 문서를 먼저 끝까지 읽으세요.** 이 저장소는 사람이 손으로 고치는 홈페이지가 아니라, **AI가 주보·사진·소식을 매주 반영하고 바로 배포하는 것을 전제로 만든 단일 파일 사이트**입니다.
> 읽고 나면 바로 수정 → 커밋 → 배포 → 확인까지 할 수 있도록 필요한 위치와 규칙을 모두 적어 두었습니다.

| 항목 | 내용 |
| --- | --- |
| 사이트 | **https://durannochurch.com** (한글 주소 `https://두란노교회.com` → 같은 곳으로 리다이렉트) |
| 저장소 | `duranno-church/duranno-church.github.io` (**Public**) |
| 배포 브랜치 | `gh-pages` (GitHub Pages 소스) / `main` (기본 브랜치, 같은 내용 유지) |
| 기술 | HTML + Tailwind CSS(CDN) + Vanilla JavaScript **단일 파일** (`index.html`) |
| 빌드 | **없음.** 파일을 그대로 올리면 그대로 서비스됩니다. |
| 서버 비용 | **0원** (GitHub Pages 무료 + Google Sheets/Apps Script 무료) |
| 최종 확인 | **2027-01-03** 기준 `index.html` 1,099,621 bytes(약 1.05MB) · **주일 설교 제목 오른쪽에 본문 참조 배치(큰 파란 「주일 성경 본문」 상자 제거)** · **2027-01-03 주보(No. 1643) 반영 · 협동전도사 유영빈 추가 · 성경 본문 텍스트 전체 제거(장·절 참조만 표기)** · **2027 두란노 성경읽기 탭 · 매일 '오늘의 묵상 말씀' 팝업**(`#dailyBibleModal`, 2027-01-01~12-31 KST, 예배 라이브 팝업을 닫은 뒤 이어서, `localStorage.durannoDailyBibleHideDate`, 통독표 이미지 4장·모바일 좌우 단 크롭 8장) · 2026~2027 **송구영신예배 탭·메인 안내 팝업**(2027-01-01 02:00 KST 자동 만료 `SONGGU_EXPIRE_AT`) · **사진 크게 보기 확대·이동**(휠·핀치 줌 1.0x~4.0x, 확대 후 드래그 이동, −/+/초기화, 더블클릭 1x↔2x) · 2027년 1월 오.작.밤 **연합 포스터 1장 통합**(방화·운양 5일 내내 연합, 홈 가로 썸네일 + 큼직한 연합·금식 강조 배너, 포스터 탭 와이드 대표 카드, 모달 연합 배너) · 푸터 헌금 계좌 2곳(운양 수협 1130-0051-7532 · 예금주 두란노교회 / 방화 수협 1010-0549-8379, 각각 복사 버튼) · 담임목사·섬기는 분들 2탭 분리(2026-12-30: `switchPastorTab`, 탭 1 `담임목사` / 탭 2 `섬기는 분들`, 드롭다운·모바일 메뉴 `navGo(..., {pastorTab})`, 앵커 `pastor-main`·`pastor-tv`·`pastor-staff`) · 교역자 명단 정리(2026-12-30: 유영빈 전도사 표기 3곳 제거, 이옥자 전도사를 협동전도사로 이동) · 2026-12-27 주보 반영(설교 「가는 세월 그 누구가 잡을 수 있나요」·목장 나눔지·교회 소식 11건·다음 주 봉사자·1월 릴레이 기도표·주보 모달·예배별 본문말씀보기 개역개정 갱신) · 성탄 행사 앨범 4개(성탄 감사예배·주일학교 성탄 발표회·청소년·청년부 성탄 발표회·헌아식 및 세례식)·18장 추가 · 행사 앨범 10개(59장) 사진별 caption 제거(앨범 제목·날짜·배지·설명은 유지) · 사진 라이트박스 모바일 좌우 스와이프 · 상단 헤더 스크롤 숨김·로고 투명 PNG 누끼·라이트 모드 고정 · 우측 하단 빠른 이동 메뉴 애니메이션 · 행사 앨범 10개·사진 59장 · 설교 영상 `&t=2560s`(42:40 설교 시작) · 교역자 명단 정리(유영빈 제거·이옥자 협동전도사) · Pages `built` · HTTPS 적용 |

---

## 0. 30초 요약

1. 모든 화면은 **`index.html` 한 파일**에 있고, 주보·소식처럼 매주 바뀌는 내용은 파일 위쪽 **`WEEKLY_DATA`** 객체 하나에 모여 있습니다.
2. 사진은 **`assets/`** 폴더에 넣고, 행사 사진은 **`EVENT_PHOTOS_DATA`** 배열 맨 앞에 앨범 한 덩어리만 추가하면 카드·썸네일·크게 보기가 자동 생성됩니다.
3. 커밋한 뒤 **`gh-pages`와 `main` 두 브랜치에 같은 커밋을 푸시**하면 1~2분 뒤 사이트에 반영됩니다.
4. **개인 휴대전화 번호(`010-`), 개인 이메일, 게시판 마스터키는 절대 넣지 않습니다.** (공개 저장소입니다)
5. **게시판 연동(Google Sheets / Apps Script / `BOARD_API_URL`)은 읽기만 하고 건드리지 않습니다.**

---

## 1. 프로젝트 개요

- **무엇**: 예수교대한성결교회 **두란노교회**의 공식 홈페이지. 서울방화예배당(서울 강서구 금낭화로 52)과 김포운양예배당(김포시 모담공원로 62) 두 곳을 함께 안내합니다.
- **누가 쓰는가**: 교회 성도와 처음 방문하는 사람. 주일 설교·주보·예배 시간·교회 소식·행사 사진·새가족 등록·기도 요청을 한 화면에서 확인합니다.
- **왜 이 구조인가**: 교회가 서버·호스팅 비용을 **한 푼도 내지 않으면서**, 매주 바뀌는 주보를 사람이 HTML을 몰라도(또는 AI가 대신) 반영할 수 있게 하려고 만들었습니다. 그래서 프레임워크·빌드 도구·데이터베이스를 쓰지 않고, 정적 HTML + 무료 Google 인프라만 사용합니다.
- **변경 금지선**: "비용 0원"과 "서버 없음"은 이 프로젝트의 전제입니다. 유료 호스팅, 유료 폼 서비스, 외부 DB, 결제·구독이 필요한 서비스를 추가하지 마세요.

### 1-1. 주소 구조

| 주소 | 역할 | 관리 위치 |
| --- | --- | --- |
| `https://durannochurch.com` | **대표 주소.** 이 저장소의 `gh-pages`를 GitHub Pages가 서빙 | 이 저장소 (`CNAME` 파일) |
| `https://www.durannochurch.com` | 같은 사이트 (`www` 포함 인증서 발급됨) | GitHub Pages 설정 |
| `https://두란노교회.com` | 한글 주소. 별도 저장소 **`duranno-church/duranno-redirect`** 가 리다이렉트 + 공유 썸네일 담당 | 다른 저장소 — **이 저장소에서 건드리지 않음** |
| `https://duranno-church.github.io` | GitHub 기본 주소 (같은 내용) | 자동 |

- `CNAME` 파일 내용은 `durannochurch.com` 한 줄입니다. **지우면 커스텀 도메인이 풀립니다.**
- HTTPS는 GitHub Pages의 Let's Encrypt 인증서로 자동 갱신됩니다. 인증서 파일을 저장소에 넣지 마세요.

### 1-2. 2027-01-03 현재 상태 (1/3 주보 반영·유영빈 협동전도사 추가·성경 본문 텍스트 제거 후 · 교역자 명단 정리 · 담임목사·섬기는 분들 2탭 분리 · 푸터 헌금 계좌 2곳 · 담임목사 사진 슬라이드쇼·인사말·친필 서명 · 2027년 1월 오.작.밤 연합 포스터 1장 통합·홈 가로 썸네일 · 송구영신예배 탭·안내 팝업(02:00 KST 자동 만료) · 사진 라이트박스 확대·이동 · **2027 두란노 성경읽기 탭·매일 '오늘의 묵상 말씀' 팝업(2027-01-01~12-31)** · 주일 설교 본문 참조를 제목 오른쪽 아래 정렬로(파란 상자 제거))

| 항목 | 현재 값 |
| --- | --- |
| `index.html` | 1,099,621 bytes · **9,398줄** (단일 파일, 빌드 없음) |
| 최신 주보 | **2027-01-03 주보(No. 1643)** 반영 — 주일 설교 「존귀한 자는 (2)」(사도행전 2:42~47, 이상문 담임목사), 목장 나눔지(찬 212장·질문 6개·기도제목), 방화·운양 예배별 말씀 카드 10개(참조·제목·설교자만, 운양 주일저녁은 제직헌신예배 「다른 레위 사람들의 직임」 대상 26:29~32), 교회 소식 11건, 다음 주 봉사자, 1월 릴레이 기도표, 온라인 주보 모달, 오.작.밤·목요초교파 시간 저녁 7시 50분 통일, 협동전도사 `서송자, 김영자, 김내숙, 조민현, 이옥자, 유영빈` 추가 · **성경 본문 텍스트(구 `scriptureText`·`본문말씀보기`)는 2027-01-03 윤준님 지시로 전부 제거** — 장·절 참조만 표기. 주일 설교 영역의 큰 파란 「✦ 1/3 주일 성경 본문」 상자는 없애고 본문 참조를 설교 제목 오른쪽 아래 정렬로 작게 표시 |
| 설교 영상 | `WEEKLY_DATA.sermon.youtubeUrl` = `https://www.youtube.com/watch?v=YGo2zA85lpo&t=2560s` (12/27 송년주일 3부 `[두란노교회-두목TV] 26-12-27-주일-송년주일 3부`, `&t=2560s` = 42:40 설교 시작, 2026-12-27 반영) — 매주 주일 15:00 예약 작업이 새 영상으로 교체하고 설교 시작 시각을 `&t={초}s`로 붙임 |
| 행사 사진 | 앨범 **10개 · 사진 59장** (`assets/events/` 폴더 10개) — 2026-12-25 성탄 앨범 4개·18장 추가, 같은 날 기존 6개 앨범 41장을 포함한 전 앨범의 사진별 `caption` 제거(앨범 `title`·`date`·`campusLabel`·`host`·`place`·`desc`는 유지) |
| 가족 사업장 | 39곳 표 (검색 UI는 2026-12-06 제거, `693174a`) |
| 모달 | 14종 (2026-12-11 예배 라이브 팝업 · 2026-12-31 송구영신예배 안내 팝업 `#songguWelcomeModal` · 2027-01-02 매일 성경일독 팝업 `#dailyBibleModal` 추가) |
| 온라인 헌금 계좌 | 푸터 `온라인 헌금 안내`에 두 줄: **운양 `수협 1130-0051-7532 (운양)` · 예금주: 두란노교회** / **방화 `수협 1010-0549-8379 (방화)`**(방화 계좌는 예금주 표기 없음 — 확인 전 임의 표기 금지). 줄마다 `복사` 버튼(`copyText('1130-0051-7532'…)` / `copyText('1010-0549-8379'…)`). 온라인 헌금 QR 모달 문구에도 두 계좌 병기(QR 이미지는 1130-0051-7532 계좌용 포스터) |
| 오.작.밤 포스터 | **2027년 1월 오.작.밤 (방화·운양 5일 내내 연합 — 포스터 1장 통합)** — 세로 포스터 `assets/ojakbam-2027-poster.jpg`(1447×2048, 430,019 bytes)를 `POSTERS_DATA`의 단일 항목(`otnight-2027-01-union`, `campus: "union"`, `union: true`)으로 표시. 예배당 필터(전체/서울방화/김포운양) 어느 쪽에서도 이 1장이 보임. 홈 '다음 집회'는 가로 썸네일 `assets/ojakbam-2027-thumb.jpg`(2048×1152, 370,063 bytes) 폭 전체 배너 + 큼직한 연합·금식 강조 배너(`buildPosterNoticeHtml`: 파란 줄 📢 5일 내내 서울방화 · 김포운양 연합 집회 / 빨간 줄 🔥 전교인 5일 금식 (한 끼 & 하루 금식)). 포스터 탭은 가운데 정렬 와이드 대표 카드(`buildPosterFeatureCardHtml`), 상세 모달은 예배당 전환 탭 대신 큰 '방화 · 운양 5일 내내 연합' 배너(`#posterModalUnionBanner`) |
| 송구영신예배 | **2026~2027 송구영신예배 탭 · 메인 안내 팝업** (2026-12-31 추가 · **2027-01-01 02:00 KST 자동 만료** `SONGGU_EXPIRE_AT`) — `#page-posters` 집회 구분에 `송구영신예배` 추가(순서 `전체`·`송구영신예배`·`오.작.밤`, 만료 후 `전체`·`오.작.밤`). `SONGGU_WORSHIP` 데이터에 방화 1부(21:00)·운양 2부(23:00) 1~5부 전체 순서·교회 소식 5건, 16:9 썸네일 `assets/songgu-2027-thumb.jpg`(2048×1152, 460,935 bytes, 클릭 → 라이트박스), 1부/2부 전환 탭(예배당 필터 서울방화↔1부·김포운양↔2부 연동), `전체` 보기에서는 송구영신예배 대표 카드 + 오.작.밤 대표 카드. 홈 최초 접속 팝업 `#songguWelcomeModal`(썸네일·CTA 클릭 → 팝업 닫고 송구영신예배 탭 이동, `오늘 하루 보지 않기` → `localStorage.durannoSongguWelcomeHideUntil`에 만료 시각 저장, 예배 라이브 팝업과 충돌 방지). **02:00 KST 이후에는 팝업·필터 탭·대표 카드·순서가 모두 자동으로 사라지고 오.작.밤 포스터만 남음** (수동 열기·URL 해시 `#songgu`도 `전체`로 폴백) |
| 사진 크게 보기 확대·이동 | 공용 라이트박스 `#photoLightboxModal`(2026-12-31 추가) — 마우스 휠·두 손가락 핀치로 **1.0x~4.0x** 확대(커서·가운데 지점 기준), 확대 상태(`scale > 1.01`)에서 마우스·한 손가락 드래그로 이동, `#lightboxZoomBar`(`−` / 배율 `100%` / `+` / `초기화`), 더블클릭 1x↔2x, 닫기·사진 전환 시 자동 리셋. 1.0x 모바일 좌우 스와이프(이전/다음)는 그대로 |
| 2027 두란노 성경읽기 | **소식·나눔 7번째 탭 `#hubPanel-bible`(2027-01-02 추가) + 매일 팝업 `#dailyBibleModal`** — 연대기 1년 통독표(2027-01-01~12-31, 총 365일·1,189장)를 `BIBLE_READING_2027`(365개)·`BIBLE_READING_SECTIONS`(12구간)에 담았습니다. 탭 상단 오늘 진행 카드(`renderBibleReadingTodayCard`: N일차/365일·구간·오늘의 말씀·진행률 바)와 통독표 이미지 4장(`assets/bible-reading-2027-1.jpg`~`-4.jpg`, 모바일은 좌·우 단 크롭 `-1-col1.jpg`~`-4-col2.jpg`를 세로로 이어 표시, 누르면 공용 `#photoLightboxModal` 휠·핀치 줌). 매일 1회 '오늘의 묵상 말씀' 팝업(오늘 날짜·N일차/365일 중·구간·오늘의 말씀·진행률, `통독표 전체 보기 →`·`오늘 하루 보지 않기`·`확인`). 2027-01-01~12-31(KST) 밖이면 자동 숨김 |
| 배포 상태 | `gh-pages`·`main` 같은 커밋 · Pages `built` · `https_enforced: true` |

#### 2026-12-05 ~ 2027-01-03 최근 반영 이력 (최신순)

| 커밋 | 내용 |
| --- | --- |
| (2027-01-02 저녁) | **주일 설교 본문 파란 상자 제거 · 본문 참조를 제목 오른쪽 아래 정렬로**: 윤준님 지시("본문에서 저 파란 상자 없애고 본문 제목 오른쪽에 아래 정렬로 작게 추가하는게 깔끔하겠다")로 예배·설교 탭 주일 설교 영역의 큰 파란 상자(`✦ 1/3 주일 성경 본문` + `사도행전 2:42~47` 알약, `bg-gradient-to-br from-duranno-800 to-duranno-600 text-white rounded-2xl p-5 sm:p-6`)를 HTML째 제거했습니다(관련 CSS·JS 없음). 설교 제목 `h2[data-bind="sermon.title"]`과 본문 참조 `span[data-bind="sermon.scripture"]`를 `flex flex-wrap items-baseline gap-x-3 gap-y-1` 한 줄에 두어 제목 오른쪽 아래 정렬·작게(`text-sm sm:text-base font-extrabold text-star-orange whitespace-nowrap`) 표시하고, 제목 위 메타 줄에서는 중복이던 본문 참조를 빼 `[1월 3일 주일예배 말씀] 이상문 담임목사`만 남겼습니다. 두 값 모두 `WEEKLY_DATA.sermon`의 `data-bind`라 다음 주보 교체 때도 자동으로 붙습니다. 긴 제목은 flex-wrap으로 참조가 제목 아래 줄로 내려가며 390px·768px·1440px에서 넘침·겹침 0. AI_GUIDE 갱신 |
| (2027-01-03) | **2027-01-03 주보(No. 1643) 반영 + 협동전도사 유영빈 추가 + 성경 본문 텍스트 전부 제거**: 설교 「존귀한 자는 (2)」(사도행전 2:42~47·이상문 담임목사)·3대 대지·결론, 목장 나눔지(찬 212장·질문 6개·기도제목 3), 방화·운양 예배별 말씀 10개(사 43:14~21·행 2:42~47·엡 2:20~22·행 1:8, 8:1·마 4:1~11·행 2:46~47·대상 26:29~32 — 참조·제목·설교자만), 교회 소식 11건(1/3자), 다음 주 봉사자(방화·운양), 1월 릴레이 기도표 유지, 온라인 주보 모달 갱신. `섬기는 분들` 협동전도사 명단에 `유영빈` 추가(`서송자, 김영자, 김내숙, 조민현, 이옥자, 유영빈`). 오.작.밤·목요초교파 시간을 **저녁 7시 50분**으로 통일(약어 해설·예배 시간표·라이브 팝업 감시 `19:50`·온라인 주보 모달·교회 소식·송구영신 순서지 기록). **성경 본문 텍스트 전면 제거**: `WEEKLY_DATA.sermon.scriptureText`(주일 본문·예배별 10개)·`mokjang.scriptureText`·`SONGGU_WORSHIP.scriptureText`·`item.verses`(2곳)·`POSTERS_DATA.scripture` 인용(→`단 9:19`)·송구영신 안내 팝업 하드코딩 인용·교회 소개 5대 생활지침 인용 5개·약어 해설(백영관대학 잠 16:31) 인용 제거, `renderScriptureVersesHtml`·`toggleServiceScripture`·`#sundayScriptureBody` 삭제. `#dailyBibleModal`의 대한성서공회 개역개정 `오늘의 말씀 보러가기 ↗` 링크와 `2027 두란노 성경읽기` 탭은 유지. |
| (2027-01-02) | **2027 두란노 성경읽기 탭 + 매일 '오늘의 묵상 말씀' 팝업**: 통독표 이미지 4장(1448×2048)을 `assets/bible-reading-2027-1.jpg`~`-4.jpg`로 원본 그대로 저장하고, 모바일 가독용 좌·우 단 크롭 8장(`-1-col1.jpg`~`-4-col2.jpg`, 645px 폭)을 더했습니다. 4장에서 옮긴 365일 데이터(`BIBLE_READING_2027`: date·day·section·reading)는 총 365일·날짜 연속·총 1,189장·66권 1장~끝장이 빠짐없이 한 번씩 들어 있는지 파이썬으로 교차 검증했습니다. 소식·나눔에 `#hubTab-bible`·`#hubPanel-bible`(오늘 진행 카드 + 통독표 이미지 4장 → `openBibleReadingLightbox(i)`로 공용 `#photoLightboxModal`), 드롭다운·모바일 메뉴에 `navGo('news','hubPanel-bible',{hub:'bible'})` 추가. `#dailyBibleModal`은 2027-01-01~12-31(KST) 하루 1회 뜨고, 예배 라이브 팝업(`#worshipLiveModal`)이 먼저 뜨면 그것을 닫은 뒤에 이어서 뜹니다(`showWorshipLive`→`markDailyBiblePendingAfterLive`, `closeModal('worshipLiveModal')`→`onWorshipLiveModalClosed`). 60초 감시로 라이브가 나중에 뜨면 열려 있던 성경일독 팝업을 잠시 닫고(`handleDailyBibleBeforeWorshipLive`) 라이브 팝업을 닫으면 다시 띄웁니다. `오늘 하루 보지 않기`는 KST 날짜별 `localStorage.durannoDailyBibleHideDate`, 자정이 지나면 새 날짜로 갱신·만료 시 자동 닫힘(`checkDailyBibleDayChange`). AI_GUIDE 갱신 |
| (2026-12-31 송구영신) | **2026~2027 송구영신예배 탭·메인 안내 팝업 + 2027-01-01 02:00 KST 자동 만료**: 원본 순서지 `(방화)송구영신순서지2025-2026 (1).hwp`·`(운양)송구영신순서지2026-2027 (2).hwp`와 썸네일 `attachments/2026-12-31/photo-a6e1469a…jpg`(2048×1152)에서 `assets/songgu-2027-thumb.jpg` 원본 그대로 추가(460,935 bytes, md5 `5c92cf205108bab2795420f2225f6655`). `SONGGU_EXPIRE_AT = Date.parse('2027-01-01T02:00:00+09:00')` 한 곳에서 만료 관리. `SONGGU_WORSHIP` — 방화 1부(서울방화예배당 21:00~22:10, 안수기도 22:10~22:40)·운양 2부(김포운양예배당 22:50~00:30, 안수기도 2027-01-01 00:20~01:00), 1부 경배와 찬양 ~ 5부 신년 축복 안수기도 전 순서(교독·성경봉독 이사야 32장 5~8절 본문·특별찬송·말씀 「존귀한 자는?」 이상문 목사·새벽의 말씀 대상 26:1~19)·교회 소식 및 안내 5건. 오탈자 교정(`각 부서에[서`→`각 부서에서`, `뒷쪽`→`뒤쪽`, `됩니다..`→`됩니다.`, `돋음같이`→`돋음 같이`, `목초파성회`→`목요초교파성회`, `22시 40분까지 입니다`→`22시 40분까지입니다`, `한번씩`→`한 번씩`)과 방화 4부 `찬양=담임목사·축도=다 같이` → `찬양=다 같이·축도=이상문 목사`(운양 순서지 대조 교정). `#page-posters`에 `#songguWorshipSection` 추가, `renderPosters()`가 집회 구분 `송구영신예배`에서 `buildSongguWorshipSectionHtml()`(16:9 썸네일→라이트박스, 요약 바, 1부/2부 탭 `#songguTab-banghwa`·`#songguTab-unyang`, `setSongguCampus`·`setPosterCampus` 연동, `buildSongguSectionCardHtml`·`buildSongguItemHtml`·`buildSongguReadoutHtml`·`buildSongguStepsHtml`), `전체` 보기에서 `buildSongguTeaserCardHtml()` 대표 카드 + 오.작.밤 포스터. 홈 팝업 `#songguWelcomeModal`(MODAL_IDS 등록, `maybeShowSongguWelcome`·`openSongguWorshipFromPopup`·`dismissSongguWelcomeToday`·`closeSongguWelcomeModal`, `openSongguTab`이 송구영신예배 탭으로 이동·상단 스크롤, `showWorshipLive`가 라이브 팝업 열 때 송구영신 팝업 닫음, `startSongguExpiryWatch` 30초 감시로 02:00 KST에 열린 팝업·탭 즉시 내림). URL 해시 `#songgu` 딥링크(만료 후 `전체` 폴백). 만료 후 `송구영신예배` 필터 버튼·대표 카드·순서·팝업 0건, 오.작.밤 포스터·기존 기능 그대로 |
| (2026-12-31 줌) | **사진 크게 보기 확대·이동(줌/팬)**: 공용 라이트박스 `#photoLightboxModal`의 무대에 id `lightboxStage`, 이미지에 `draggable="false"`·`transform-origin: center`, 하단 `#lightboxZoomBar`(`#lightboxZoomOut` − / `#lightboxZoomLabel` 배율 / `#lightboxZoomIn` + / `#lightboxZoomReset` 초기화)와 안내 `#lightboxZoomHint`. `lightboxZoomState`·`zoomLightboxAt`(커서 기준, 1.0x~4.0x)·`adjustLightboxZoom`(±0.25)·`resetLightboxZoom`·`clampLightboxPan`(무대 밖 이탈 방지)·`applyLightboxZoom`(라벨 %·`dataset.zoom`·`.lb-zoomed`), `window.getLightboxZoom()` 상태 조회. 데스크톱 `wheel`(`passive:false`, `preventDefault`)·`dblclick` 1x↔2x·확대 후 `mousedown/mousemove` 드래그 이동, 모바일 `touchstart/touchmove/touchend` 핀치(두 손가락 거리 비율)·확대 후 한 손가락 이동(1.0x에서는 기존 좌우 스와이프 넘김 유지). `openLightbox`·`updateLightboxView`(사진 전환)·`closeModal('photoLightboxModal')`에서 자동 리셋 |
| (2026-12-31 통합) | **오.작.밤 포스터 1장 통합 + 연합·금식 강조 확대**: "포스터 그냥 하나로 통일하는게 낫겠다 대신 연합이라고 좀 더 크게 강조하자" 요청으로 방화·운양 두 카드(`otnight-2027-01-banghwa` / `-unyang`)를 `otnight-2027-01-union`(`campus: "union"`, `campusLabel: "방화·운양 연합"`) 1장으로 통합. `posterMatchesCampus`가 `union`·`all` 포스터를 모든 예배당 필터(전체·서울방화·김포운양)에 표시. **홈 '다음 집회'**(`buildHomePosterPreviewHtml`): 가로 썸네일 배너 + 강조 배너만 두고, 같은 세로 포스터를 두 번 보여 주던 예배당 카드 2장 제거(자식 1개, `sm:col-span-2`). **`buildPosterNoticeHtml`**: amber 한 줄 공지 → 파란 줄 「📢 5일 내내 서울방화 · 김포운양 연합 집회」(홈 26px / 모달 18px / 카드 20px) + 「이번 집회는 5일 내내 방화·운양 연합으로 진행됩니다」, 빨간 줄 「🔥 전교인 5일 금식 (한 끼 & 하루 금식)」 두 줄 강조 배너(`variant` `banner`/`modal`/`card`). `notice` 필드 `{ unionLead, union, unionSub, fastLead, fastParen, fastSub }`. **포스터 탭**(`renderPosters`): 1장이면 `buildPosterFeatureCardHtml`(가운데 정렬 `max-w-4xl` 와이드 대표 카드 — 왼쪽 세로 포스터·오른쪽 강조 배너와 정보), 2장 이상이면 `buildPosterGridCardHtml`. 예배당 안내 문구 「방화·운양 연합 집회 포스터는 예배당 선택과 관계없이 함께 표시됩니다.」 **상세 모달**: `posterModalCampusBar`·`posterModalCampusSwitch`·`posterModalCampusNote` 제거, 그 자리에 `#posterModalUnionBanner` 「📢 방화 · 운양 5일 내내 연합」(파란 바·금색 구분선), 포스터 아래 `#posterModalNotice`는 `'modal'` 크기. 라이트박스·YouTube 버튼·닫기·말씀 인도 줄 조건부는 그대로 |
| (2026-12-31) | **2027년 1월 오.작.밤 포스터·홈 가로 썸네일 + 5일 연합·금식 공지**: 첨부 원본 그대로 `assets/ojakbam-2027-poster.jpg`(세로 1447×2048) · `assets/ojakbam-2027-thumb.jpg`(가로 2048×1152) 추가. `POSTERS_DATA` 두 카드(서울방화·김포운양)에 **같은 세로 포스터** 연결·`posterPending` 제거, `union: true`·`notice`·`imageAlt` 필드 추가. 제목 「5일간의 작정 밤기도회 2027년 승리를 위한 오작밤」·주제 「주님이면 우린 충분합니다」·구절 「주여! 들으소서 주여! 용서하소서 주여! 행하소서」(단 9:19)·일시 2027년 1월 4일(월)~8일(금) 매일 저녁 7시 50분·장소 2층 그레이스홀. **홈 '다음 집회' 미리보기**(`buildHomePosterPreviewHtml`): 가로 썸네일(`HOME_OJAKBAM_BANNER`)을 `sm:col-span-2` 폭 전체 16:9 배너로 크게, 바로 아래 공지 한 줄(`buildPosterNoticeHtml(featured, 'banner')`, `data-poster-notice`), 이어서 방화·운양 카드 2장(같은 포스터 썸네일 + 날짜·시간·장소). **포스터 탭 카드**(`renderPosters`)와 **상세 모달**(`#posterModalNotice`, 포스터 아래)·홈 배너에 공지 한 줄: 「📢 5일 내내 연합 — 방화·운양 연합으로 진행됩니다 · 🔥 전교인 5일 금식 — 한 끼 & 하루 금식으로 동참합니다」(amber 박스 + 파랑/빨강 칩). 모달은 연합 표시(제목·시간 `· 방화·운양 연합`, `#posterModalCampusNote` 「이번 집회는 5일 내내 방화·운양 연합으로 진행되어 두 예배당 포스터가 같습니다」), 말씀 인도 줄(`#posterModalSpeakerRow`)은 `speaker` 값이 있을 때만 표시(이번 포스터에 없어 숨김 — 기존 「이상문 담임목사」 삭제). `openPosterZoom` 라이트박스 제목도 연합 표기. 포스터 탭 안내문의 「5일간 말씀 순서」 문구 정리 |
| (2026-12-30) | **담임목사 사진 확대·자동 슬라이드쇼**: 탭 1 상단 2열을 좌 `lg:col-span-5`(사진) / 우 `lg:col-span-7`(학력·TV)로 넓히고 메인 사진을 `aspect-[4/4.5]`(모바일·태블릿은 가운데 정렬 `max-w-md sm:max-w-lg`)로 키움. 사진은 두 레이어(`#pastorMainImg`·`#pastorMainImgNext`, `.pastor-slide`) 교차 페이드(opacity `.7s ease-in-out`) + 은은한 스케일(`1.0 → 1.03`, 4.4s)로 **4초마다** 4장이 자동 순환(`PASTOR_SLIDE_INTERVAL = 4000`, `selectPastorPhoto`·`syncPastorSlideshow`·`initPastorSlideshow`). 썸네일·하단 도트(`#pastorSlideDots`) 클릭 시 즉시 전환 후 4초 리셋, 캡션(`#pastorPhotoTitle`·`#pastorPhotoCaption`)·썸네일 테두리·도트 동기화. 호버(`pointerenter/leave`)·키보드 포커스(`:focus-visible`)·라이트박스 열림·`섬기는 분들` 탭/다른 페이지·브라우저 백그라운드·`prefers-reduced-motion`에서는 자동 전환 정지. 전환이 끝나면 보이는 레이어가 늘 `#pastorMainImg`가 되도록 id를 맞바꾸고 `#pastorSlideStage.dataset.slideIndex` 갱신. 학력 목록은 우측 열이 좁아져 2단 → 1단(`space-y-1.5`)으로 정돈 |
| (2026-12-30) | **담임목사 인사말 · 목회 비전 + 친필 서명**: 탭 1의 상단 2열 **바로 아래 전체 폭**에 `#pastor-greeting` 섹션(카드 `bg-duranno-50`, `#pastorGreetingTitle`) 추가 — 부제 `할렐루야! …환영합니다.`, 본문 2문단, 인용 박스 2개(`border-l-4 border-star-orange`), `우리 두란노교회가 꿈꾸는 비전` 3항목(`md:grid-cols-3` 번호 카드), 맺음말, 서명 줄(`두란노교회 담임목사 이상문`) 오른쪽에 친필 서명 이미지 `assets/pastor-signature.png`(526×209 투명 PNG, 먹색 `#2C2428` 단색 + 알파, `h-12 sm:h-14`). 서명은 2027년 축복의 말씀 카드 사진(`attachments/2026-12-30/photo-77fd7f4134374ad485f2bf9b7ee9f3f0.jpg`) 오른쪽 아래 `이상문` 손글씨만 꺼낸 것(앞의 손글씨 `담임목사` 제외) |
| (2026-12-30) | **푸터 헌금 계좌 2곳(운양·방화)**: `온라인 헌금 안내` 계좌 카드를 두 줄로 나눠 ① 기존 `수협 · 예금주: 두란노교회` / `1130-0051-7532`에 **`(운양)`** 추가 ② **`수협` / `1010-0549-8379 (방화)`** 추가(예금주 미표기 — 확인되지 않아 비움). 기존 큰 `계좌번호 복사` 버튼을 계좌 줄마다 `복사` 버튼(`min-h-[44px]`, `aria-label`에 캠퍼스·번호 포함)으로 바꿔 각각 `copyText('1130-0051-7532', '운양 수협 헌금 계좌번호가 복사되었습니다.')` / `copyText('1010-0549-8379', '방화 수협 헌금 계좌번호가 복사되었습니다.')`를 실행. `#offeringQrModal` 문구도 `수협 1130-0051-7532 (운양 · 예금주: 두란노교회)` / `수협 1010-0549-8379 (방화)`로 갱신(QR 이미지 파일은 변경 없음) |
| (2026-12-30) | **담임목사 · 섬기는 분들 2탭 분리**: `#page-pastor` 맨 위에 2탭 전환 바를 넣고(탭 버튼 `#pastorTab-senior` `담임목사` / `#pastorTab-staff` `섬기는 분들`, `switchPastorTab('senior'|'staff')`, 활성 표시는 `aria-selected="true"` + `.pastor-tab` CSS), 탭 1 `#pastorPanel-senior`에 담임 이상문 목사(사진 4열·학력 2단 8열·TV 설교 방송 카드, 앵커 `#pastor-main`·`#pastor-tv`), 탭 2 `#pastorPanel-staff`에 부목사(임동훈·남기호)·전도사(김혜정·안기표·윤 준)·장로·협동전도사·사무간사·사역자 명단의 섹션 카드(앵커 `#pastor-staff`)를 분리. 상단 드롭다운 `navDrop-pastor`·모바일 `mobPanel-pastor`에 탭 그룹 라벨(`✦ 담임목사 탭` / `✦ 섬기는 분들 탭`)을 넣고 `navGo('pastor', anchorId, {pastorTab:'senior'|'staff'})`로 해당 탭을 연 뒤 앵커로 스크롤. 첫 진입은 `DOMContentLoaded`에서 `switchPastorTab('senior')`로 담임목사 탭이며, 다른 화면에서 돌아오면 마지막으로 본 탭이 유지됨. 문구 통일: `교회를 섬기는 분들`·드롭다운 `교역자·섬기는 분들` → `섬기는 분들`. `유영빈` 0건·협동전도사 `서송자, 김영자, 김내숙, 조민현, 이옥자` 유지 |
| (2026-12-30) | **교역자 명단 정리(유영빈 전도사 제거·이옥자 협동전도사)**: `섬기는 사람들` 전도사 줄(2181행)에서 `유영빈(유,초,소년부)`와 `방화/이옥자(초등부)`를 제거하고 `협동전도사:` 줄(2186행) 끝에 `이옥자`를 추가(서송자, 김영자, 김내숙, 조민현, 이옥자). 다음세대 부서 안내의 유년부 담당 `유영빈 전도사` 줄(2441행)은 삭제(빈 담당 줄 없음), 초등부 담당(2448행)은 `이옥자 전도사(방화) · 유영빈 전도사(운양)` → `이옥자 전도사(방화)`로 정리. 새가족반 담당·초등부 담당의 이옥자 전도사 표기는 유지. `유영빈` 잔여 0건 |
| (2026-12-27 17:45) | **설교 바로보기 설교 시작 시각(42:40) 추가**: `WEEKLY_DATA.sermon.youtubeUrl`(122행)과 `data-bind-href="sermon.youtubeUrl"` 기본 href 2곳(1692행 홈 주일설교 카드·2230행 예배·설교 페이지)에 `&t=2560s`(42:40 설교 시작, 성가대 찬양이 끝나고 「오늘의 말씀」 타이틀 슬라이드가 뜨는 지점)를 추가. JS 값은 `...&t=2560s`, HTML `href` 속성은 `...&amp;t=2560s`로 이스케이프(파싱 후 `href` = `...&t=2560s`) |
| (2026-12-27) | **주일 3부 설교 영상 반영**: `WEEKLY_DATA.sermon.youtubeUrl`과 `data-bind-href="sermon.youtubeUrl"` 기본 href 2곳을 12/27 송년주일 3부 영상 `https://www.youtube.com/watch?v=YGo2zA85lpo`로 교체 (12/20 → `tpEeU26KVAY`에서 변경). 같은 날 17:45에 `&t=2560s`(42:40 설교 시작) 추가 |
| (2026-12-27) | **예배 라이브 팝업 유튜브 썸네일**: 방송 중인 카드에 라이브 영상 썸네일(`maxresdefault.jpg`) 16:9 클릭 링크를 추가(오버레이 없음, `extractYoutubeVideoId`·`handleWorshipLiveThumbError` 폴백 maxres→hq→숨김), 모달 카드 `max-h-[90vh] overflow-y-auto`로 2개 예배당 동시 방송 모바일 스크롤 대응, 카드 헤더 여백 `mb-2.5` |
| (2026-12-26) | **2026-12-27 주보 반영**: 설교 「가는 세월 그 누구가 잡을 수 있나요」(창 16:15~17:1)·요약·3대 대지·결론, 목장 나눔지(광야를 지나며·주만 바라볼지라, 질문 6개·기도제목 3), 방화·운양 예배별 말씀 10개 카드(신 8:1~3·창 16:15~17:1·엡 2:1~10·행 2:22~36·행 2:37~42·빌 3:12~14·눅 2:34~40 개역개정 `scriptureText`), 교회 소식 11건(송년주일·수요 연합·송구영신예배·신년주일 제직헌신예배·5일간 작정 밤 기도회·새가족반·확신반 50기·전도대·방송·교우·동정·환영), 다음 주 봉사자·대표기도(방화·운양), 1월 릴레이 기도표, 온라인 주보 모달, 오.작.밤 주기(`매월 첫 주간`·2월 셋째 주간 2/15~2/19) 갱신. `renderScriptureVersesHtml` 절 분리 정규식이 `17:1` 같은 장:절 번호도 한 절로 분리. 지명·문장 오타 교정(`주만 바라볼지라`, `미얀마`, `진행됩니다`, `제직헌신예배’가 있습니다`, `해야 할`). 주보에 있는 개인 휴대전화 번호는 넣지 않음 |
| (2026-12-25) | **기존 행사 앨범 6개 사진별 설명 제거**: 청년부 개화산역 성탄트리 설치(5장)·2026년 12월 동계 부흥성회(7장)·2026 김포시 성탄트리 점등 감사예배 및 문화축제(4장)·서울방화 예배당 성탄 트리 작업(2장)·2026 서울방화 예배당 사랑의 김장 나눔(7장)·서울방화 예배당 제1회 성경암송대회(16장), 모두 41장의 사진별 `caption`을 제거해 `{ file: '...' }` 형식으로 통일(앨범 `title`·`date`·`campusLabel`·`host`·`place`·`desc`는 그대로). 이로써 행사 앨범 10개·59장 모두 사진별 캡션이 없고, 라이트박스에는 사진 번호(`1 / N`)만 오른쪽에 표시됨 |
| (2026-12-25) | **성탄 앨범 사진별 설명 제거 + 모바일 사진 스와이프**: 새 성탄 앨범 4개(성탄 감사예배·주일학교 성탄 발표회·청소년·청년부 성탄 발표회·헌아식 및 세례식, 18장)의 사진별 `caption`을 제거하고 앨범 제목·날짜·예배당 배지·`host`·`place`·`desc`는 유지. `eventAlbumPhotos`는 사진 설명이 없으면 캡션을 빈 문자열로 두고, 라이트박스(`updateLightboxView`)는 캡션 줄을 숨겨 사진 번호만 오른쪽에 표시. 사진 라이트박스(`#photoLightboxModal`)에 `touchstart`/`touchend` 좌우 스와이프를 추가해 행사 앨범·게시판 첨부 사진·성전 사진 모두 왼쪽으로 밀면 다음, 오른쪽으로 밀면 이전 사진으로 이동(45px 기준, 세로·멀티터치·짧은 움직임 무시, `touch-action: pan-y`) |
| (2026-12-25) | **성탄 행사 사진 앨범 4개·18장 추가**: `EVENT_PHOTOS_DATA` 맨 앞에 ① **성탄 감사예배**(2026.12.25, 서울방화, 4장 — `2026-12-25-banghwa-christmas-worship`) ② **주일학교 성탄 발표회**(2026.12.24, 연합행사, 5장 — `2026-12-24-sunday-school-christmas`) ③ **청소년·청년부 성탄 발표회**(2026.12.20, 연합행사, 7장 — `2026-12-20-youth-christmas-presentation`) ④ **헌아식 및 세례식**(2026.12.20, 연합행사, 2장 — `2026-12-20-baptism-dedication`). 연합행사 3개는 `host: '서울방화 · 김포운양 예배당 연합'`, `place: '김포운양예배당'`(주보 12/20 운양연합 기준). 긴 변 1600px·품질 85(장당 238~405KB), `desc`·`caption` 모두 `~습니다.` 체(단, 이 4개 앨범의 `caption`은 같은 날 위 행에서 제거). 중복·흔들린 사진 4장(48471·48472·48452·48405)은 제외 |
| (2026-12-20) | **주일 3부 설교 영상 반영**: `WEEKLY_DATA.sermon.youtubeUrl`과 `data-bind-href="sermon.youtubeUrl"` 기본 href 2곳을 12/20 주일 3부 영상 `https://www.youtube.com/watch?v=tpEeU26KVAY`로 교체 (12/13 → `NSP4Krj5L_E`에서 변경) |
| (2026-12-20) | **상단 헤더 숨김·로고 누끼·라이트 모드 고정**: ① 아래로 스크롤하면 `#main-header`가 위로 부드럽게 숨고(`transform: translateY(-100%)`, `transition: transform .32s`) 위로 스크롤·최상단 부근이면 다시 나타납니다. 모바일 전체메뉴·모달(라이브 팝업 포함)이 열려 있으면 숨기지 않으며(`isHeaderHideLocked`·`setHeaderHidden`), `prefers-reduced-motion: reduce`에서는 즉시 전환. ② 헤더 좌측 로고(`#headerLogoImg`)의 흰 배경 JPEG를 흰색 제거·경계 안티앨리어싱·디프린징한 **투명 PNG(1543×448)**로 교체(원본 백업 `downloads/두란노교회_로고_헤더_원본_2026-12-20.jpeg`). ③ `<meta name="color-scheme" content="light only">`·`supported-color-schemes`·CSS `color-scheme: light only`·`prefers-color-scheme: dark` 라이트 배경 고정·`tailwind.config darkMode: 'class'`로 OS·브라우저가 다크모드여도 항상 흰 화면 유지 |
| (2026-12-20) | **우측 하단 빠른 이동(퀵 메뉴) 애니메이션**: 플로팅 버튼을 누르면 `#symbolQuickDrawer`가 버튼 위(`absolute bottom-full right-0`)에서 아래→위로 부드럽게 올라오며 열리고, 닫을 때도 아래로 내려가며 사라집니다(`#symbolQuickDrawer`·`.is-open` CSS 전환 + `visibility`/`pointer-events`·`aria-expanded`/`aria-hidden` 동기화, `prefers-reduced-motion: reduce`는 즉시 표시). 기존 `hidden` 클래스 토글 제거, `setQuickDrawerOpen()`·`closeQuickDrawer()`로 통일 |
| (2026-12-20) | **2026-12-20 주보 반영**: 설교 「주님이 오셨을 때」(마 15:1~10)·요약·3대 대지·결론, 목장 나눔지(질문 6개·기도제목), 방화·운양 예배별 말씀 10개 카드(마 1:18~25·마 15:1~10·엡 1:15~23·요 1:9~12·행 2:5~13·행 2:14~21 개역개정 `scriptureText`), 교회 소식 9건(성탄발표회·수요 연합·성탄 일정·송구영신예배·새가족반·확신반 50기·전도대·방송·교우·환영), 다음 주 봉사자·대표기도(방화·운양), 온라인 주보 모달, 차량운행 시간표(운양 수요 1부) 갱신. 지명 오타 교정(`래미안`, `파키스탄`). 주보에 있는 개인 휴대전화 번호는 넣지 않음 |
| (2026-12-16) | **주일 성경 본문 카드도 절마다 줄바꿈**: 왼쪽 파란 「주일 성경 본문」 큰 카드(`WEEKLY_DATA.sermon.scriptureText`)를 예배별 말씀 카드와 **같은 규칙·같은 함수**(`renderScriptureVersesHtml`)로 절마다 한 줄씩 표시. 절 번호는 파란 배경 위에서 `text-amber-300` 굵게 (6.9 참고) |
| (2026-12-16) | **예배별 말씀 카드에 `본문말씀보기` 토글 추가**: 방화 5개(주일 1·2·3·4부·수요 1·2부)·운양 5개(주일 1·2·3부·4부·저녁찬양·수요 1·2부) 예배 항목에 `scriptureText`(개역개정)를 넣고, 카드마다 `본문말씀보기 ▾` 버튼으로 본문을 펼치고 `접기 ▴`로 닫습니다. 절 번호는 굵게 강조(6.9 참고) |
| (2026-12-13) | **주일 3부 설교 영상 반영**: `WEEKLY_DATA.sermon.youtubeUrl`과 `data-bind-href="sermon.youtubeUrl"` 기본 href 2곳을 12/13 주일 3부 영상 `https://www.youtube.com/watch?v=NSP4Krj5L_E`로 교체 |
| (2026-12-12) | **2026-12-13 주보 반영**: 설교 「쉬.먹.마.즐을 위한 탐심」(눅 12:13~21)과 3대 대지·요약, 목장 나눔지(질문 5개·기도제목), 방화 1·2·3·4부/수요 1·2부와 운양 1~4부·주일저녁(선교헌신예배)·수요 1·2부 예배별 말씀, 교회 소식 11건(선교헌신예배·수요 연합·성탄 일정·송구영신예배·양육·자녀교육 세미나·동정·새가족), 다음 주 봉사자·대표기도(방화·운양), 온라인 주보 모달 문구를 12/13 기준으로 교체 |
| (2026-12-12) | **집회 포스터 정리 + 오.특.새 내용 전체 삭제**: 홈 미리보기 제목을 `다음 집회 · 오.작.밤`으로 바꾸고, `POSTERS_DATA`의 종료된 집회 포스터 2장(Base64)과 홈 배너 변수를 삭제. 포스터 탭 제목·퀵메뉴·푸터 문구를 `부흥회 · 집회 포스터`로 정리(오.작.밤 2장은 `준비 중` 유지). 이어서 **내년(2027년)부터 없어지는 오.특.새 관련 표기·포스터·배너·약어를 사이트에서 모두 삭제** — 약어 해설 12가지 → 11가지, 메뉴 하위 문구·약어 검색 예시·주석 정리, 미사용 홈 배너 이미지 2장 삭제. 오.작.밤·어.특.새·정규 새벽예배·주보 데이터는 그대로 |
| `ab85e3e` | **코드·보안 전체 정비**: 게시판 사진 첨부 복구, 목록 연락처 마스킹·사진 분리, 비밀번호 확인 POST 전환, 공개 글 삭제 보호·시도 제한, `LockService`·오류 JSON, 예배 라이브 60초 감시·스킵 키 세분화, Pretendard 가변 서브셋(전송량 약 4.5MB 절감), Netlify 문구 제거 |
| `8a7407c` | 행사 사진 기존 앨범 5개의 `desc`·`caption` 36장을 **`~습니다.` 체**로 통일 (문체만, 사실관계 유지) |
| `5a9170d` | 행사 사진에 **청년부 개화산역 성탄트리 설치**(2026.12.06, 서울방화·5장) 앨범 추가 |
| `c43cd3b` | 주일 3부 예배 설교 영상 반영 (12/6 → `watch?v=uNRm58owEMk`) |
| `c08bfc6` | 이 문서 `AI_GUIDE.md` 최초 작성 |
| `693174a` | 가족 사업장 탭 검색 기능 제거, 39곳 표는 유지 |
| `db8257c` | 가족 사업장 소개를 주보 5장 기준 39곳 표로 정리 |
| `19d23b8` | 행사 사진에 2026년 12월 동계 부흥성회 앨범(연합행사·7장) 추가 |
| `2e94c15` | 부흥성회 종료 정리(광고 팝업·홈 배너·포스터 카드 내림) |
| `c999dc7` · `ab05da9` · `55f5664` · `9980c4d` | 12월 6일 주보 반영(설교·소식·봉사자·주보 모달·영어주일학교·백영관대학·안내 문구) |

> 이 문서(2026-12-06 최초 작성) 이후 바뀐 것은 **12/6 설교 영상 반영**, **개화산역 성탄트리 앨범**, **행사 사진 문체 통일**, **예배별 본문 말씀 보기(6.9)**, **상단 헤더 숨김·로고 누끼·라이트 모드 고정(2026-12-20)**, **12/20 설교 영상 반영**, **성탄 행사 앨범 4개 추가(2026-12-25)**, **성탄 앨범 사진별 설명 제거·모바일 스와이프(2026-12-25)**, **기존 앨범 6개 사진별 설명 제거(2026-12-25)**, **12/27 주보 반영(2026-12-26)**, **예배 라이브 팝업 썸네일(2026-12-27)**, **12/27 설교 영상 반영**, **설교 시작 시각(`&t=2560s`) 추가(2026-12-27)**, **교역자 명단 정리(2026-12-30)**, **담임목사·섬기는 분들 2탭 분리(2026-12-30)**, **푸터 헌금 계좌 2곳(2026-12-30)**, **담임목사 사진 확대·자동 슬라이드쇼(2026-12-30)**, **담임목사 인사말·목회 비전·친필 서명(2026-12-30)**, **송구영신예배 탭·안내 팝업·02:00 KST 자동 만료(2026-12-31)**, **사진 라이트박스 확대·이동(2026-12-31)**, **2027 두란노 성경읽기 탭·매일 '오늘의 묵상 말씀' 팝업(2027-01-02)**, **주일 설교 본문 파란 상자 제거·제목 오른쪽 본문 참조(2027-01-02)** 스물두 건이며, 이 문서에 함께 반영했습니다.

---

## 2. 기술 스택과 설계 원칙

| 구분 | 사용 | 비고 |
| --- | --- | --- |
| 마크업 | 단일 `index.html` | 페이지 전환은 JS로 `section` 표시/숨김 (SPA 흉내, 실제 이동 없음) |
| 스타일 | Tailwind CSS **CDN** (`https://cdn.tailwindcss.com`) + 파일 내 `<style>` | 빌드 단계 없음. 새 유틸리티 클래스를 바로 써도 됩니다 |
| 폰트 | Pretendard(jsDelivr CDN), Noto Sans KR(Google Fonts) | |
| 스크립트 | Vanilla JS (외부 프레임워크 없음) | 모든 함수가 한 `<script>` 안에 있음 |
| 아이콘 | 인라인 SVG | 아이콘 폰트 없음 |
| 데이터 | 파일 안의 JS 객체(`WEEKLY_DATA`, `POSTERS_DATA`, `EVENT_PHOTOS_DATA`, `ACRONYMS_DATA`, `MEDIA_CONFIG`, `CAMPUS_INFO`) | 별도 JSON/API 없음 |
| 게시판 저장 | Google Sheets + Apps Script 웹 앱 | 서버 코드는 저장소에 없음(Google 쪽에 있음) |
| 방문자 수 | 같은 Apps Script의 `visit`/`stats` 액션 | 세션 단위로 1 증가 |

### 2-1. 브랜드 규칙 (디자인 일관성)

`index.html`의 `tailwind.config`에 정의된 색만 사용합니다.

- `duranno-600` `#0B5FA5` — 로고 메인 블루(주 버튼·강조)
- `duranno-800` `#074275` — 딥 블루(제목)
- `star-orange` `#D96B27`, `star-amber` `#E88F24`, `star-gold` `#F4B223` — 로고의 오렌지·별 색
- 로고 그라데이션은 `.bg-logo-gradient` 클래스
- 제목 폰트는 `font-display`, 본문은 기본 `font-sans`
- 모서리는 `rounded-xl ~ rounded-3xl`, 카드 테두리는 `border-duranno-100`, 그림자는 `shadow-sm ~ shadow-2xl`을 그대로 따릅니다.

---

## 3. 저장소·브랜치·배포 구조

```
main        ── 기본 브랜치. GitHub에서 파일을 열어 볼 때 보이는 곳 (내용은 gh-pages와 동일하게 유지)
gh-pages    ── ★ GitHub Pages가 실제로 서비스하는 브랜치 (Settings → Pages → Source)
```

- **중요**: Pages 소스가 `gh-pages`이므로 **`main`에만 푸시하면 사이트는 바뀌지 않습니다.** 반대로 `gh-pages`에만 푸시하면 GitHub 화면의 `main`이 옛 내용으로 남습니다. **항상 두 브랜치를 같은 커밋으로 맞춥니다.**
- 빌드 파이프라인(GitHub Actions 워크플로)은 없습니다. `gh-pages`에 파일이 올라가면 GitHub가 자동으로 "legacy build"를 돌립니다.
- 배포 소요: 보통 **1~2분**. Pages 상태는 저장소 `Settings → Pages` 또는 아래 API로 확인합니다.

```bash
# Pages 설정·상태 확인 (gh CLI)
gh api repos/duranno-church/duranno-church.github.io/pages \
  --jq '{status,build_type,source,cname,https_enforced}'
# 최근 빌드 상태
gh api repos/duranno-church/duranno-church.github.io/pages/builds/latest \
  --jq '{status,created_at,commit}'
```

정상 예시: `status: "built"`, `build_type: "legacy"`, `source.branch: "gh-pages"`, `https_enforced: true`.

---

## 4. 파일 구조

```
/  (저장소 루트 = 그대로 웹 루트)
├── index.html            ★ 사이트 전체 (HTML + CSS + JS + 기본 데이터)
├── CNAME                 커스텀 도메인 (durannochurch.com) — 삭제 금지
├── robots.txt            크롤링 허용 + sitemap 위치
├── sitemap.xml           사이트맵 (lastmod 갱신 권장)
├── favicon.ico           루트 파비콘(일부 브라우저·검색엔진용)
└── assets/
    ├── og-logo.png                공유 썸네일 1200×630 (og:image)
    ├── favicon-32.png / favicon-192.png / favicon-512.png / apple-touch-icon.png
    ├── emblem-ksd.jpg             교단(예수교대한성결교회) 마크
    ├── banghwa-01-exterior.jpg    방화예배당 성전 사진 (01 외관, 02·03 본당)
    ├── unyang-01-front.jpg ...    운양예배당 성전 사진 (01 정면 ~ 06 본당)
    ├── pastor-01-main.jpg ...     담임목사님 사진 4종
    ├── pastor-signature.png       담임목사님 친필 서명 `이상문` (526×209 투명 PNG, 분홍 꽃배경 제거)
    ├── youtube-dumok-banner.jpg   유튜브 두목TV 배너
    ├── songgu-2027-thumb.jpg      2026~2027 송구영신예배 16:9 썸네일 (2048×1152, 460,935 bytes · 2027-01-01 02:00 KST 자동 만료되는 탭·팝업에만 사용)
    ├── bible-reading-2027-1.jpg ~ -4.jpg       2027 두란노 성경통독표 통독표 4장 (1448×2048, 1/4~4/4, 원본 첨부 그대로)
    ├── bible-reading-2027-1-col1.jpg ~ -4-col2.jpg  같은 통독표의 모바일용 좌·우 단 크롭 8장 (645px 폭, `md:hidden`에서만 표시)
    ├── qr-youtube.jpg / qr-bulletin.jpg / qr-offering.jpg   QR 이미지 3종
    └── events/                    ★ 행사 사진 앨범 (2026-12-25 기준 10개 폴더 · 59장)
        ├── 2026-12-25-banghwa-christmas-worship/01.jpg ~ 04.jpg     성탄 감사예배 (서울방화)
        ├── 2026-12-24-sunday-school-christmas/01.jpg ~ 05.jpg        주일학교 성탄 발표회 (연합행사)
        ├── 2026-12-20-youth-christmas-presentation/01.jpg ~ 07.jpg   청소년·청년부 성탄 발표회 (연합행사)
        ├── 2026-12-20-baptism-dedication/01.jpg ~ 02.jpg             헌아식 및 세례식 (연합행사)
        ├── 2026-12-06-banghwa-gaehwasan-tree/01.jpg ~ 05.jpg   청년부 개화산역 성탄트리 설치 (서울방화)
        ├── 2026-12-03-revival/01.jpg ~ 07.jpg                   2026년 12월 동계 부흥성회 (연합행사)
        ├── 2026-11-29-banghwa-bible-recitation/01.jpg ~ 16.jpg   제1회 성경암송대회 (서울방화)
        ├── 2026-11-banghwa-kimjang/01.jpg ~ 07.jpg               사랑의 김장 나눔 (서울방화)
        ├── 2026-11-24-gimpo-tree-lighting/01.jpg ~ 04.jpg        김포시 성탄트리 점등 (연합행사)
        └── 2026-12-banghwa-christmas-tree/01.jpg ~ 02.jpg        성탄 트리 작업 (서울방화)
```

### 4-1. `assets/` 이름 규칙

| 종류 | 규칙 | 예 |
| --- | --- | --- |
| 성전 사진 | `{예배당}-{번호}-{내용}.jpg` | `unyang-05-sanctuary-a.jpg` |
| 담임목사님 사진 | `pastor-{번호}-{내용}.jpg` | `pastor-01-main.jpg` |
| 담임목사님 친필 서명 | `pastor-signature.png` (투명 PNG) | `pastor-signature.png` |
| 행사 앨범 폴더 | `{YYYY-MM-DD}-{행사-영문}.jpg` 폴더 안에 `01.jpg`부터 연번 | `2026-12-03-revival/01.jpg` |
| 배너·QR | 소문자-하이픈, 날짜가 있으면 앞에 | `youtube-dumok-banner.jpg` |

- 파일명에 **한글·공백·대소문자 혼용을 피하세요.** URL에 그대로 들어가고, 서버(GitHub Pages)는 대소문자를 구분합니다.
- 기존 파일을 **덮어쓰기**로 교체하면 HTML 수정 없이 사진만 바뀝니다(같은 이름 유지). 새 사진은 새 이름을 쓰고 HTML에서 경로를 지정하세요.

### 4-2. 이미지 규격 권장값

| 용도 | 규격 | 용량 |
| --- | --- | --- |
| 행사 사진 | 긴 변 **1600px** (세로 사진은 1200×1600) | 장당 300~400KB, 500KB 이하 |
| 성전·목사님 사진 | 긴 변 1100~1600px | 200KB 이하 |
| 홈 배너 | 1600×900 | 250KB 이하 |
| 공유 썸네일 `og-logo.png` | 1200×630 PNG | 150KB 이하 |

- 휴대폰 원본(수 MB)을 그대로 올리지 마세요. 업로드 전에 리사이즈·JPEG 품질 80 정도로 줄입니다.
- **새 이미지는 `assets/`에 파일로 넣는 것을 원칙**으로 합니다. (포스터처럼 파일이 없을 때만 Base64 Data URI 사용 — 아래 6.4 참고)

---

## 5. `index.html` 내부 지도

줄 번호는 수정할 때마다 밀리므로, **아래 "찾기 문자열"로 검색**해 위치를 잡으세요.

| 순서 | 구역 | 찾기 문자열 | 내용 |
| --- | --- | --- | --- |
| 1 | 문서 머리 | `<head>` | 문자셋, 뷰포트, robots, 네이버 소유확인, canonical, JSON-LD, description, 파비콘, og/twitter, `<title>` |
| 2 | ★ 매주 수정 구역 시작 | `★ [매주 수정 구역]` | `WEEKLY_DATA` (주보 데이터 전체) |
| 3 | 약어 데이터 | `ACRONYMS_DATA` | 두란노 약어 해설 11가지 |
| 4 | 포스터 데이터 | `POSTERS_DATA` | 집회 포스터 (2026-12-31 현재 오.작.밤 1장 — 방화·운양 연합 통합 포스터) |
| 5 | 사진 경로 설정 | `MEDIA_CONFIG` | 담임목사님 사진 4종, 예배당별 성전 사진 |
| 6 | 행사 사진 데이터 | `EVENT_PHOTOS_DATA` | 행사 앨범 배열 |
| 7 | ★ 매주 수정 구역 끝 | `★ [매주 수정 구역 끝]` | 여기까지가 "데이터 구역" |
| 8 | 스타일 | `<script src="https://cdn.tailwindcss.com">`, `tailwind.config` | 테마 색·폰트, 라이트 모드 고정(`color-scheme: light only`), 헤더 스크롤 숨김 전환(`#main-header.header-hidden`), 히어로·모달 애니메이션 |
| 9 | 헤더 | `id="main-header"` | 로고(누끼 투명 PNG `#headerLogoImg`), 데스크톱 드롭다운 9개, 모바일 메뉴, 방문자 수 · 스크롤 방향에 따라 숨김/복귀(`initHeaderScrollHide`) |
| 10 | 페이지 섹션 | `id="page-home"` … `id="page-location"` | 10개 페이지 본문 |
| 11 | 푸터 | `교회 공식 채널 바로가기` | 유튜브·인스타·카카오톡 버튼, 주소 |
| 12 | 모달 | `id="...Modal"` 13종 | 목장 나눔지, 온라인 주보, 포스터 상세, 목사님 사진, 주보 QR, 헌금 QR, 라이트박스, 예배 라이브 팝업, 송구영신예배 안내 팝업(`#songguWelcomeModal`, 2027-01-01 02:00 KST 자동 만료), 게시판 4종 |
| 13 | 메인 스크립트 | `const VALID_PAGES` | 라우팅(`navigateTo`), 데이터 바인딩, 렌더러, 배너 슬라이드, 게시판 API |
| 14 | 게시판 운영 안내 | `[게시판 운영 안내]` | 시트·Apps Script 구조 주석 (파일 끝) |

### 5-1. 페이지(탭) 목록

`VALID_PAGES` 순서대로이며, 각 페이지는 `<section id="page-{이름}" class="page-view">`입니다. `navigateTo('이름')`으로 전환합니다.

| 키 | 화면 제목 | 메뉴 이름 |
| --- | --- | --- |
| `home` | 홈 | 홈 |
| `about` | 교회 소개 | 교회 소개 (유래·약어 해설·5대 생활지침·성전 갤러리) |
| `pastor` | 담임목사·섬기는 분들 | 담임목사·섬기는분들 (2탭: `담임목사`=담임 소개·TV 설교 방송 / `섬기는 분들`=부목사·전도사·장로·사역자) |
| `worship` | 예배·설교 | 예배·설교 (주일 설교·예배별 말씀·시간표·다음세대) |
| `bulletin` | 주보 QR | (메뉴에서는 "두란노 주일 주보 QR") |
| `posters` | 부흥회·포스터 | 부흥회·포스터 |
| `news` | 소식·나눔 | 소식·나눔 (7개 탭) |
| `board` | 새가족·기도게시판 | 새가족·기도게시판 |
| `mission` | 선교·양육 | 선교·양육 |
| `location` | 오시는 길 | 오시는 길 |

- `news` 페이지 안의 7개 탭: 교회 소식 / 다음 주 봉사자·대표기도 / 월간 릴레이 기도 / 동아리 안내 / **가족 사업장** / **행사 사진** / **2027 두란노 성경읽기**(2027-01-02 추가, `#hubTab-bible`·`#hubPanel-bible`)
  (`switchHubTab('news'|'volunteers'|'relay'|'clubs'|'business'|'events'|'bible')`, 패널 id `hubPanel-*`)
- `pastor` 페이지 안의 2개 탭: **담임목사** / **섬기는 분들** (2026-12-30 추가)
  (`switchPastorTab('senior'|'staff')`, 탭 버튼 `#pastorTab-senior`·`#pastorTab-staff`, 패널 `#pastorPanel-senior`·`#pastorPanel-staff`, 앵커 `#pastor-main`·`#pastor-tv`(탭 1 안) / `#pastor-staff`(탭 2 안))
- `posters` 페이지의 **집회 구분** 필터: `전체` / `송구영신예배` / `오.작.밤`(2026-12-31 추가, `SONGGU_EXPIRE_AT`=2027-01-01 02:00 KST 이후에는 `송구영신예배` 버튼과 해당 영역이 사라지고 `전체`로 폴백). **예배당** 필터 `서울방화`↔1부, `김포운양`↔2부 자동 연동. URL 해시 `#songgu`는 송구영신예배 탭 딥링크(만료 후 `전체`).
- `navGo(page, anchorId, opts)`는 `opts.pastorTab`(`'senior'|'staff'`)이 있으면 `switchPastorTab(opts.pastorTab)`으로 탭을 연 뒤 `navigateTo(page, true, false)`로 이동·스크롤합니다(드롭다운 `navDrop-pastor`·모바일 `mobPanel-pastor` 항목 모두 이 방식). `navigateTo('pastor')` 등으로 페이지에 다시 들어오면 마지막으로 본 탭이 그대로 보이고, 첫 진입은 `DOMContentLoaded`의 `switchPastorTab('senior')`로 `담임목사` 탭입니다.

### 5-2. 데이터가 화면에 붙는 방식 (중요)

두 가지가 섞여 있습니다. **이 차이를 모르면 "데이터는 고쳤는데 화면이 그대로"가 됩니다.**

1. **JS 자동 바인딩** — HTML 요소에 `data-bind="sermon.title"` 처럼 경로가 적혀 있으면 `bindWeeklyData()`가 `WEEKLY_DATA` 값으로 **글자를 덮어씁니다.** `data-bind-href="sermon.youtubeUrl"`은 `href`를 바꿉니다.
2. **JS 렌더링** — 목록·카드는 빈 컨테이너만 있고 스크립트가 `innerHTML`로 채웁니다.
   `renderNewsSection()` → `#weeklyNewsList`, `renderVolunteersSection()` → `#volunteersGrid`, `renderRelayPrayerSection()` → `#relayPrayerBody`, `renderServiceSermonsByCampus()` → `#serviceSermonsList`, `renderEventPhotos()` → `#eventAlbumsGrid`, `renderPosters()` → `#postersGalleryGrid`, `renderAcronymsSection()` → `#acronymsGrid`.
3. **HTML에 그대로 박혀 있는 정적 문구** — JS가 채우지 않습니다. **주보를 반영할 때 여기도 같이 고쳐야 합니다.** (6.1-3 목록 참고)

---

## 6. 작업별 매뉴얼

### 6.1 ★ 매주 주보 반영 (가장 자주 하는 작업)

**원칙: 주보 원본(한글 `.hwp`)이 내용의 기준입니다.** 원본에 없는 이름·일정·숫자를 추측해서 넣지 마세요. 확인이 안 되는 표기는 그대로 두고 사람에게 확인을 요청합니다.

#### 6.1-1. 데이터 구역에서 고칠 곳

`WEEKLY_DATA` (찾기: `const WEEKLY_DATA = {`)

| 키 | 설명 | 주의 |
| --- | --- | --- |
| `logoImageUrl` | 로고 경로. **비워 두세요** | 비우면 HTML에 내장된 공식 로고(흰 배경을 누끼 딴 투명 PNG, 2026-12-20) 사용 |
| `youtubeChannelUrl` | 두목TV 채널 | 보통 그대로 |
| `sermon.badge` | "12월 13일 주일예배 말씀" | 날짜 포함 → 매주 수정 |
| `sermon.date` | "2026.12.13" | 매주 수정 |
| `sermon.title` / `scripture` / `preacher` | 설교 제목·본문·설교자 | |
| ~~`sermon.scriptureText`~~ | (2027-01-03 제거) 본문 텍스트 | **사용하지 않음** — 홈페이지에는 장·절 참조(`scripture`)만 표기하고 개역개정 본문은 싣지 않음 |
| `sermon.summary` | 설교 요약 | |
| `sermon.points` | **3개 권장** 3대 대지 배열 | 개수는 자유(화면에 번호 붙어 출력) |
| `sermon.conclusion` | 결론 | |
| `sermon.youtubeUrl` | 설교 영상 링크 | 6.2 참고 |
| `sermon.banghwaSermons[]` | 방화 예배별 말씀 `{service,title,scripture,preacher}` | 주일 1~4부 + 수요 1·2부. **본문 텍스트(`scriptureText`) 없음** — 참조만 (2027-01-03) |
| `sermon.unyangSermons[]` | 운양 예배별 말씀 (같은 5개 키) | 주일 1~4부 + 저녁찬양 + 수요 1·2부 |
| `mokjang.hymns` | 목장 나눔지 찬양 | |
| ~~`mokjang.scriptureText`~~ | (2027-01-03 제거) | **사용하지 않음** — 나눔지 본문 참조는 `sermon.scripture` |
| `mokjang.questions[]` | 말씀 살피기 질문 | 보통 4개(ㄱㄴㄷㄹ) |
| `mokjang.prayers[]` | 합심기도 제목 | 보통 3개 |
| `news[]` | 교회 소식 `{category,title,detail}` | **`category` 값이 그대로 필터 칩이 됩니다** (예배/양육/전도/방송/교우/목회/환영 등) |
| `nextWeekVolunteers.banghwa` / `.unyang` | 다음 주 봉사자 | 각각 `prayers[{part,name}]`, `serving[{area,team}]`, `ushers[{area,team}]`, `offering[{area,team}]` |
| `relayPrayer.monthTitle` / `guide` / `weeks[]` | 월간 릴레이 기도 | `weeks[{leader,mon,tue,fri,sat}]` |

`CAMPUS_INFO` (찾기: `const CAMPUS_INFO = {`) — **날짜가 들어 있는 부분**

| 키 | 예 | 주의 |
| --- | --- | --- |
| `banghwa.sermonTitle` | "서울방화예배당 12/6 예배별 말씀" | 매주 수정 |
| `banghwa.sermonSubtitle` | "방화예배당 주일 1~4부 · 수요 1·2부 본문 및 제목" | 필요 시 |
| `unyang.sermonTitle` / `sermonSubtitle` | "김포운양예배당 12/6 예배별 말씀" | 매주 수정 |
| `schedules[]` | 예배 시간표 | **시간 변경이 있을 때만** |

#### 6.1-2. 저장 형식 주의

- 문자열은 **큰따옴표 `"`**, 항목 구분은 **쉼표 `,`**. 마지막 항목 뒤 쉼표는 있어도 되지만 없어도 됩니다.
- 문자열 안에 `"`를 넣을 때는 `\"` 또는 `‘ ’`를 씁니다. 줄바꿈이 필요하면 `\n` (일반 텍스트에는 `<br>` 사용 금지 — `textContent`로 들어가 태그가 글자로 보입니다).
- `news[].detail`처럼 **한 줄에 길게 쓰는 필드**는 그대로 한 줄로 유지합니다(줄바꿈을 넣으면 스크립트가 깨질 수 있음).
- 항목을 추가·삭제할 때 **배열 닫는 `]`와 객체 닫는 `}`의 짝**을 확인하세요. 문법 오류가 나면 페이지 전체가 빈 화면이 됩니다.

#### 6.1-3. HTML에 박혀 있어 함께 고쳐야 하는 곳 (JS가 덮어쓰지 않음)

| 위치 | 찾기 문자열 | 고칠 내용 |
| --- | --- | --- |
| 데스크톱 드롭다운 | `· 12/6 주일 설교` | 주일 날짜 |
| 데스크톱 드롭다운 | `· 12/6 교회 소식` | 주일 날짜 |
| 모바일 메뉴 | `· 12/6 주일 설교` (모바일 쪽 두 번째 묶음) | 주일 날짜 |
| 모바일 메뉴 | `· 12/6 교회 소식` | 주일 날짜 |
| 예배·설교 페이지 제목 | `은혜의 샘 · 12월 6일` | "은혜의 샘 · 12월 13일" |
| 예배·설교 안내문 | `12/6 예배별 본문·말씀 제목` | 주일 날짜 |
| 소식 탭 주석 | `탭 1: 12/6 교회 소식` | 주석이지만 맞춰 두면 좋음 |
| **온라인 주보 모달** | `id="bulletinModal"`, `12/6 주보 핵심 알림` | **모달 본문 전체(예배 순서 요약 + 핵심 알림)를 주보에 맞춰 직접 수정** |
| 목장 나눔지 모달 제목 | `id="mokjangModal"` | 제목·본문은 `data-bind`로 자동, 고정 문구만 확인 |

> `data-bind`가 붙은 요소에도 **미리보기용 글자가 적혀 있습니다.** JS가 값을 덮어쓰므로 필수는 아니지만, 자바스크립트가 잠시 늦게 실행될 때 옛 글자가 보이지 않도록 같이 맞춰 두는 것이 좋습니다. (예: `<span data-bind="sermon.badge">12월 6일 주일예배 말씀</span>`)

#### 6.1-4. 주보 반영 체크리스트

- [ ] `sermon.*` (badge·date·title·scripture·preacher·summary·points·conclusion)
- [ ] `sermon.banghwaSermons[]` / `sermon.unyangSermons[]` (부수·시간·본문·제목·설교자 — 본문 텍스트 없이 장·절 참조만)
- [ ] `mokjang.*` (찬양·본문·질문·기도제목)
- [ ] `news[]` (카테고리·제목·상세, 빠진 소식/지난 소식 삭제)
- [ ] `nextWeekVolunteers.*` (대표기도·성전섬김·안내·헌금)
- [ ] `relayPrayer.*` (월이 바뀌면 `monthTitle`·`weeks` 전체 교체)
- [ ] `CAMPUS_INFO.*.sermonTitle` 날짜 2곳
- [ ] HTML 정적 날짜 4곳(메뉴 2 + 페이지 제목 + 본문 라벨) + 안내문 1곳
- [ ] `bulletinModal` 온라인 주보 요약·핵심 알림
- [ ] `sitemap.xml`의 `<lastmod>` (선택)
- [ ] 모바일 390px에서 메뉴·탭이 넘치지 않는지

### 6.2 주일 예배 설교 영상 반영

- 위치: **`WEEKLY_DATA.sermon.youtubeUrl`** (찾기: `youtubeUrl:`)
- 이 값은 `data-bind-href="sermon.youtubeUrl"`이 붙은 **2곳**(홈 설교 카드의 "▶ 설교 바로보기", 예배·설교 페이지)에 동시에 적용됩니다.
- 영상이 올라오기 전 기본값은 채널 라이브 목록 `https://www.youtube.com/@durannotv/streams`입니다. **개별 영상이 확인되면** `https://www.youtube.com/watch?v={영상ID}`로 바꿉니다.
- 2026-12-27 15:00 예약 작업에서 12/27 송년주일 3부 영상 `https://www.youtube.com/watch?v=YGo2zA85lpo&t=2560s`로 교체하고(2026-12-27 반영), 같은 날 17:45에 `&t=2560s`(42:40 설교 시작)를 붙였습니다. 다음 주에는 이 값을 새 영상으로 교체하고, 영상에서 「오늘의 말씀」 설교 타이틀 슬라이드가 뜨는 시각을 찾아 `&t={초}s`로 붙입니다.
- 타임스탬프 파라미터는 `&t={초}s`(42분 40초 = `&t=2560s`)입니다. `WEEKLY_DATA.sermon.youtubeUrl`과 JS 문자열에는 `&`를 그대로 쓰고, HTML의 기본 `href` 속성 2곳에는 `&amp;t={초}s`로 이스케이프합니다(브라우저가 읽은 `href`는 `&t={초}s`).
- 주일 오후에 영상이 올라오는 것이 보통이므로, 안내 문구 `※ 설교 영상은 주일 오후에 업로드됩니다.`가 홈 카드와 예배 페이지에 있습니다. 업로드 시점이 바뀌면 이 문구도 함께 수정합니다.
- `sermon.badge`·`sermon.date`도 해당 주일로 맞춰야 카드에 날짜가 어긋나지 않습니다.
- 영상 ID를 바꿀 때 `iframe`을 새로 넣지 마세요. 이 사이트는 **임베드 없이 유튜브로 이동하는 링크 방식**입니다(모바일 데이터·재생 정책·저작권 문제 회피).

### 6.3 행사 사진 앨범 추가

1. 사진을 `assets/events/{YYYY-MM-DD}-{행사영문}/` 폴더에 `01.jpg`, `02.jpg` … 로 넣습니다.
2. `EVENT_PHOTOS_DATA` (찾기: `const EVENT_PHOTOS_DATA = [`) **배열 맨 앞**에 앨범 객체 하나를 추가합니다.

```javascript
  {
    id: 'banghwa-christmas-2026-12',        // 영문·숫자·- 만. 다른 앨범과 겹치지 않게
    title: '서울방화 성탄 축하 예배',          // 앨범 제목 (화면에 그대로)
    date: '2026.12.25',                      // '2026.12.25' 또는 '2026.12.24 - 12.25'
    campus: 'banghwa',                       // 'banghwa' | 'unyang' | 'union' | 'all'
    campusLabel: '서울방화예배당',             // 카드 우측 배지 문구
    desc: '성탄을 맞아 온 성도가 함께 예배했습니다.',   // 한 줄 설명 (선택)
    photos: [
      { file: 'assets/events/2026-12-25-banghwa-christmas/01.jpg' },
      { file: 'assets/events/2026-12-25-banghwa-christmas/02.jpg' }
    ]
  },
```

- **문체**: `desc`(와 필요하면 `caption`)는 **정중한 `~습니다.` 체**(`~했습니다.` · `~입니다.` · `~나누었습니다.` 등)로 씁니다. 명사형(`~하는 모습`, `~현장`)이나 `~함`으로 끝내지 않습니다. 날짜·장소·인물 같은 사실은 바꾸지 않고 문체만 다듬습니다.
- **연합행사**는 `campus: 'union'`, `campusLabel: '연합행사'`에 더해 `host`(주최·연합 이름)와 `place`(장소)를 적으면 카드에 표시됩니다.
- 정렬은 **`date` 기준 최신순으로 자동**입니다. 배열 순서를 크게 신경 쓰지 않아도 되지만, 새 앨범은 맨 앞에 넣는 것이 관례입니다.
- 카드에는 **최대 6장 썸네일**이 보이고 나머지는 `+N` 배지로 표시됩니다. 사진이 많으면 6~12장 정도로 추려 주세요.
- 파일이 없거나 경로가 틀리면 회색 "사진 준비 중" 자리 그림이 나옵니다(깨진 이미지 아이콘 아님).
- `file` 대신 `src`도 동작하지만, 새로 추가할 때는 `file`로 통일하세요.
- **사진별 설명(`caption`)은 쓰지 않습니다.** 2026-12-25에 행사 앨범 10개·59장 모두의 `caption`을 제거해 사진은 `{ file: '...' }` 형식으로 통일했습니다(넣으면 라이트박스 캡션 줄에 표시되지만, 넣지 않으면 라이트박스 제목이 `{앨범 제목} 사진 N`이 되고 캡션 줄을 숨겨 사진 번호만 오른쪽에 표시). 인물 이름은 성도 개인정보이므로 꼭 필요한 경우가 아니면 "성도들", "찬양팀"처럼 씁니다.
- **모바일 스와이프**: 사진 라이트박스에서는 왼쪽으로 밀면 다음 사진, 오른쪽으로 밀면 이전 사진으로 넘어갑니다(화살표 버튼과 같은 `stepLightbox`, 45px 이상, 세로·멀티터치 무시). 행사 사진 앨범·게시판 첨부 사진·성전 사진 모두 같은 라이트박스(`#photoLightboxModal`)를 씁니다.

### 6.4 부흥회·테마예배 포스터

`POSTERS_DATA` (찾기: `const POSTERS_DATA = [`)

| 필드 | 설명 |
| --- | --- |
| `category` | `"오.작.밤"` — **데이터에 있는 값만 탭으로 자동 생성** (`"부흥성회"`를 추가하면 탭도 생김) |
| `campus` | `"banghwa"` / `"unyang"` / `"union"` / `"all"` (`union` = 방화·운양 연합 집회 — 예배당 필터 전체·서울방화·김포운양 어느 쪽에서도 표시) |
| `imageSrc` | 파일 경로(`assets/...`) 또는 Base64 Data URI |
| `imageAlt` | 포스터 이미지 대체 텍스트(없으면 제목+예배당명으로 자동 생성) |
| `posterPending` | `true`면 "준비 중" 안내, 이미지를 넣으면 이 줄을 삭제 |
| `union` | `true`면 예배당 연합 집회 — 상세 모달 제목·시간에 `· 방화·운양 연합`을 붙이고 모달 상단에 `#posterModalUnionBanner` 「📢 방화 · 운양 5일 내내 연합」 배너를 띄움 (예배당 전환 탭 없음) |
| `notice` | 포스터 아래 연합·금식 강조 배너 `{ unionLead, union, unionSub, fastLead, fastParen, fastSub }` — `buildPosterNoticeHtml`이 파란 줄(📢 5일 내내 / 서울방화 · 김포운양 연합 집회)과 빨간 줄(🔥 전교인 5일 금식 (한 끼 & 하루 금식)) 두 줄로 큼직하게 그립니다. 홈 배너(`variant 'banner'` — 한 줄, 26px)·포스터 카드(`'card'`)·상세 모달(`'modal'`)에 표시 |
| `schedule[]` | 상세 모달의 "5일간 말씀 순서" 표 `{day,dow,dept,text,theme}` |
| `themeStyle` | 카드 배경 테마 클래스 접미사 (`sky-blue`, `deep-navy` 등 `.poster-theme-*`) |

- **2026-12-31 현재**: **2027년 1월 오.작.밤** 연합 포스터 **1장**(`otnight-2027-01-union`, `campus: "union"`, `union: true`, `posterPending` 없음)뿐입니다. 5일 내내 방화·운양 연합으로 진행되어 포스터를 하나로 통합했습니다 — 예배당 필터(전체/서울방화/김포운양) 어느 쪽을 눌러도 이 1장이 보입니다. 홈 하단 미리보기(`HOME_OJAKBAM_BANNER` — `assets/ojakbam-2027-thumb.jpg`)는 가로 썸네일 전체 폭 배너 + 큼직한 연합·금식 강조 배너이고(예배당 카드 2장 없음), 포스터 탭은 1장일 때 가운데 정렬 와이드 대표 카드(`buildPosterFeatureCardHtml`), 상세 모달은 큰 '방화 · 운양 5일 내내 연합' 배너(`#posterModalUnionBanner`)를 띄웁니다. 정규 새벽예배 안내(`CAMPUS_INFO.schedules`)는 그대로입니다.
- **송구영신예배 (2026-12-31 추가 · 6.12 참고)**: `POSTERS_DATA`와 별도로 데이터 구역의 `SONGGU_WORSHIP`·`SONGGU_EXPIRE_AT`(2027-01-01 02:00 KST)이 `#page-posters`의 집회 구분 `송구영신예배` 탭·대표 카드·메인 팝업(`#songguWelcomeModal`)을 그립니다. 만료 후에는 이 탭·카드·팝업이 모두 자동으로 사라지고 `POSTERS_DATA`의 오.작.밤 포스터만 남습니다.
- **포스터를 새로 받으면**: 원본 이미지를 `assets/`에 그대로 복사하고 `imageSrc`만 바꿉니다. 홈 가로 배너는 `HOME_OJAKBAM_BANNER.src`(가로형이 없으면 `POSTERS_DATA[0].imageSrc`를 쓰도록 바꾸면 됨), 공지는 `notice`, 연합 집회 표시는 `union: true`로 조정합니다. 데이터가 1장이면 포스터 탭은 와이드 대표 카드(`buildPosterFeatureCardHtml`), 2장 이상이면 기본 그리드 카드(`buildPosterGridCardHtml`)로 그려집니다. 연합 집회는 `campus: "union"`으로 두면 예배당 필터 어느 쪽에서도 보입니다.

- **Base64를 넣지 않는 것을 권장합니다.** 포스터 원본이 없어 임시로 넣어 둔 것이며, 파일 하나가 수백 KB씩 `index.html`을 불립니다. 새 포스터는 `assets/`에 파일로 넣고 경로만 적으세요.
- 포스터를 내릴 때는 배열에서 해당 객체를 **삭제**하면 카드·탭·모달이 함께 사라집니다. (홈 배너를 함께 내려야 하는 경우가 많습니다 — 아래 참고)

### 6.5 두란노 가족 사업장 표

- 위치: `<div id="hubPanel-business">` → `<div id="bizTable">` (찾기: `id="bizTable"`)
- 3열(데스크톱) / 2열(태블릿) / 1열(모바일) 그리드. 셀 하나가 아래 형태입니다.

```html
<div class="biz-cell flex flex-col bg-white border-b border-r border-duranno-100"
     data-biz="상호 성도명 업종 주소 유선전화">
  <p class="px-2.5 py-1.5 bg-duranno-50 font-black text-duranno-800 leading-snug border-b border-duranno-100">상호</p>
  <div class="px-2.5 py-2 flex-1 leading-snug">
    <p class="font-bold text-slate-700">성도명 (직분)</p>
    <p class="text-[12px] text-slate-500 mt-0.5">업종 또는 주소</p>
    <!-- 유선전화가 있을 때만 -->
    <p class="text-[12px] font-bold text-duranno-600 mt-0.5 tabular-nums">02-0000-0000</p>
  </div>
</div>
```

- `data-biz`는 검색용 보조 속성입니다(현재 검색 UI는 제거됨). 셀을 추가할 때 같은 형식으로 채워 두세요.
- 표 위 문구 **"성도들이 운영하는 사업장 총 N곳"** 의 숫자를 실제 셀 개수와 맞춰야 합니다. (2026-12-06 기준 39곳)
- **휴대전화 번호(`010-`)는 절대 넣지 않습니다.** 유선 전화만, 그것도 사업장 공개 번호일 때만.
- 목록은 주보 5장 기준입니다. 추가·삭제는 교회 사무실 확인을 받은 뒤 반영하세요.

### 6.6 두란노 약어 해설

`ACRONYMS_DATA` (찾기: `const ACRONYMS_DATA = [`)

```javascript
{
  abbr: "오.작.밤",
  highlightHtml: '<strong class="text-star-orange font-black">5</strong>(오)일 간의 ...',  // 강조 색 포함 HTML
  subNote: "홀수달 첫째 주간(월~금) 매일 저녁 8시",
  plainText: "5일 간의 작정 밤기도회"   // 검색 매칭용 평문
}
```

- `plainText`는 검색 정규화에 쓰이므로 **태그 없이** 씁니다.
- 약어를 새로 추가하면 '교회 소개 → 약어 해설' 그리드와 검색이 자동 반영됩니다.

### 6.7 성전 사진·담임목사님 사진·홈 슬라이드쇼

- **담임목사님 사진**: `MEDIA_CONFIG.pastorPhotos[]` `{src,title,caption}` (현재 4장, 4초 자동 슬라이드쇼 + 썸네일 클릭 전환 + 큰 사진 모달 — 아래 6.10의 「담임목사 사진 슬라이드쇼」 참고). 친필 서명은 `assets/pastor-signature.png`(투명 PNG).
- **예배당 성전 사진**: `MEDIA_CONFIG.campuses.unyang.photos[]` / `.banghwa.photos[]` `{src,category,title,caption}`
- **홈 히어로 슬라이드쇼**: HTML에 직접 있습니다 (찾기: `class="hero-slide is-active"`). 슬라이드 하나당 **같은 사진을 두 번** 씁니다.

```html
<div class="hero-slide" data-ar="1.333">
  <div class="hero-slide-blur"  style="background-image:url('assets/unyang-05-sanctuary-a.jpg');"></div>
  <div class="hero-slide-photo" style="background-image:url('assets/unyang-05-sanctuary-a.jpg');"></div>
</div>
```

- `data-ar`은 사진 가로/세로 비율(가로 사진 1.777, 세로 사진 1.333). 틀리면 사진이 잘려 보입니다.
- 슬라이드는 **4초마다 자동 교차 페이드**이며, 첫 장은 `<link rel="preload" as="image">`로 미리 받습니다. 첫 장을 바꾸면 preload 경로도 함께 바꾸세요.
- 사진이 5장을 넘으면 로딩이 느려집니다. 5~7장 유지 권장.

### 6.8 예배 실시간 라이브 팝업 (2026-12-11 추가)

예배 시작 **5분 전**부터 예배 시간대까지, 두 유튜브 채널이 **지금 방송 중인지** 확인해 라이브 영상으로 바로 연결하는 팝업입니다.

- **화면**: `#worshipLiveModal` (다른 모달과 같은 `openModal`/`closeModal` 구조, `MODAL_IDS`에 등록됨)
- **예배 시간표**: `WORSHIP_LIVE_SERVICES` (index.html 내부)

| 예배 | 요일 | 방화 | 운양 | 확인 시간 |
| --- | --- | --- | --- | --- |
| 새벽예배 | 월~토 | 05:00 · 06:30 | 05:00 · 06:00 | 시작 5분 전부터 70분 |
| 주일낮예배 | 일 | 06:30 · 08:30 · 10:30 · 13:30 | 07:30 · 09:30 · 11:30 · 13:30 | 시작 5분 전부터 90분 |
| 주일저녁찬양예배 | 일 | 20:00 | 20:00 | 시작 5분 전부터 90분 |
| 수요기도회 | 수 | 11:00 · 20:00 | 11:00 · 20:00 | 시작 5분 전부터 90분 |
| 목요초교파성회 | 목 | 20:00 | 20:00 | 시작 5분 전부터 100분 |

- **판별 방법**: `BOARD_API_URL + '?action=live'` 한 번으로 두 채널을 확인합니다 (서버 30초 캐시). 응답:
  `{ok, checkedAt, unyang:{live,url,title,channelUrl}, banghwa:{...}}` — 방송 중일 때만 `live:true` 이고 `url`이 `https://www.youtube.com/watch?v=...` 입니다.
- **유튜브 썸네일 (2026-12-27 추가)**: `worshipLiveCardHtml()`이 `info.videoId` 또는 `extractYoutubeVideoId(info.url)`로 11자리 영상 ID를 뽑아, 있을 때만 카드 헤더 아래에 16:9 썸네일 클릭 링크(`<a target="_blank" rel="noopener noreferrer">` + `<img src="https://i.ytimg.com/vi/{ID}/maxresdefault.jpg" loading="eager">`)를 그립니다. `extractYoutubeVideoId`는 `watch?v=…`·`youtu.be/…`·`/live/…`·`/embed/…`·`/shorts/…`만 지원하고 형식이 아니면 `''`를 돌려줘 썸네일 없이 기존 카드만 표시합니다. 썸네일 이미지에 설교 제목·날짜가 이미 들어 있으므로 **재생 버튼·LIVE 배지 같은 오버레이는 얹지 않습니다.** `onerror="handleWorshipLiveThumbError(this)"`가 `maxresdefault.jpg` 실패 → `hqdefault.jpg` → 둘 다 실패하면 썸네일 링크 영역을 `display:none`으로 숨깁니다(깨진 이미지 아이콘 없음). 모달 카드(`bg-white rounded-3xl`)에는 `max-h-[90vh] overflow-y-auto`가 있어 두 예배당이 동시에 방송 중일 때도 모바일(390×844)에서 하단 `닫기`·`오늘 이 예배 다시 보지 않기` 버튼을 스크롤로 누를 수 있습니다.
- **화면 동작**
  - 예배 시간대에 접속하면 확인 후 **방송 중인 예배당만** 카드로 표시합니다(둘 다면 2장, 한 곳이면 1장).
  - 아직 방송이 안 켜졌으면 **30초 간격으로 15회(약 7~8분)** 다시 확인하고, 켜지는 순간 팝업을 띄웁니다 (`LIVE_POLL_INTERVAL_MS`, `LIVE_POLL_MAX_TRIES`).
  - **"오늘 이 예배 다시 보지 않기"** → `localStorage['durannoWorshipLiveSkip']` 에 `날짜:예배키` 저장 → 같은 날 그 예배는 다시 띄우지 않습니다.
  - 예배 시간대가 아니어도 **상단 `김포운양 라이브` · `서울방화 라이브` 버튼**은 페이지 로드 때 한 번 확인해, 방송 중이면 `watch?v=...` 로 연결하고 `LIVE` 배지를 붙입니다(아니면 채널 주소 유지).
- **송구영신예배 당일 억제 (2026-12-31 21:40 추가)**: `isWorshipLivePopupSuppressed()`가 `isSongguActive()`(2027-01-01 02:00 KST 전)일 때 `#worshipLiveModal` 자동 표시를 막고, 대신 `#songguWelcomeModal`의 `방화 라이브 보기`·`운양 라이브 보기` 버튼으로 연결합니다(6.12 참고).
- **서버 쪽(Apps Script)**: `?action=live` 분기와 `LIVE_CHANNELS`·`parseLivePage_`·`checkChannelLive_`. 서버 코드는 이 저장소에 없습니다.
  유튜브가 서버 요청에는 축약 페이지를 주기 때문에, **`currentVideoEndpoint`(현재 재생 영상) + `videoDetails` 가 함께 있고 `LIVE_STREAM_OFFLINE`이 아닐 때만** 방송 중으로 판단합니다. 이 조건은 방송 중/아님이 실제로 확인된 뒤 정한 것이므로 **임의로 바꾸지 마세요.**
- **서버 코드에 `script.external_request` 권한이 추가되어 있습니다.** Apps Script 승인을 지우면 이 기능이 멈춥니다(게시판은 계속 동작).
- **교회에 확인할 것**: 방화예배당은 새벽예배를 자체 채널(`두란노 방화예배당`)로, 운양은 `두목TV`로 송출한다고 들었습니다. 다른 예배도 채널이 다르면 `LIVE_CHANNELS`의 채널 ID만 바꾸면 됩니다.

---

### 6.9 예배별 본문 말씀 보기 (2026-12-16 추가 → **2027-01-03 제거**)

> **2027-01-03 윤준님 지시("일단 성경 본문 나온 곳들은 다 없애자 그냥")로 이 기능과 아래 `scriptureText`·`본문말씀보기`·`renderScriptureVersesHtml`·`toggleServiceScripture`·`#sundayScriptureBody`·`item.verses`가 모두 index.html에서 제거되었습니다.** 이 절은 기록으로만 남깁니다. 예배별 말씀 카드는 장·절 참조·제목·설교자만 표시하고, 성경 본문은 대한성서공회 공식 링크(`#dailyBibleModal`의 `오늘의 말씀 보러가기 ↗`)로만 연결합니다.

예배·설교 탭의 **예배별 말씀 카드**마다 `본문말씀보기` 버튼을 두어, 카드 안에서 성경 본문(개역개정)을 펼쳐 봅니다.

- **데이터**: `WEEKLY_DATA.sermon.banghwaSermons[]` · `unyangSermons[]` 각 항목의 **`scriptureText`**
  - 개역개정 본문 전문을 **줄바꿈 없이 한 줄 문자열**로 넣습니다. 절 번호는 본문 안에 `1 `, `13 ` 처럼 숫자와 공백으로 그대로 적습니다(화면에서 자동으로 굵게 강조).
  - **장을 넘기는 본문**(예: `창 16:15~17:1`)은 다음 장 첫 절을 `17:1 아브람이…`처럼 **장:절 번호와 공백**으로 적습니다. 절 분리 정규식이 `\d+:\d+`와 `\d+`를 모두 절 번호로 인식해(`17:1`도 한 줄로 분리) 굵은 번호 그대로 표시합니다 (2026-12-26 추가).
  - 주보 본문 표기(`scripture`)와 **같은 범위**로 넣습니다. 예: `scripture: "눅 12:13~21"` → `scriptureText`는 13~21절 전체.
  - 비워 두면 그 카드에는 버튼이 생기지 않습니다(본문을 모를 때는 억지로 채우지 말고 비워 둡니다). 예: 성탄발표회·세례식 안내처럼 설교 본문이 없는 카드는 `scriptureText`를 비워 두어 본문말씀보기 버튼이 없습니다.
- **화면**: `renderServiceSermonsByCampus()`가 카드마다 `#serviceScripture-{campus}-{idx}` 패널을 만들고, `toggleServiceScripture(panelId, btn)`가 `hidden` 클래스를 토글하며 버튼 글자를 `본문말씀보기 ▾` ↔ `접기 ▴`, `aria-expanded`를 바꿉니다.
- **주일 성경 본문 큰 카드도 같은 규칙**(2026-12-16 추가): 예배 탭 왼쪽 파란 카드의 본문은 `#sundayScriptureBody`에 `bindWeeklyData()`가 같은 함수 `renderScriptureVersesHtml(text, numberClass, rowClass)`로 그립니다. 절 분리 정규식은 이 함수 한 곳에만 있으니 **고칠 때는 함수만 고치면 두 곳이 함께 바뀝니다.** 절 번호 색만 배경에 맞춰 넘깁니다 — 예배별 카드(흰 배경)는 `font-extrabold text-duranno-600`, 주일 카드(파란 배경)는 `font-extrabold text-amber-300`.
- **주의**: `scriptureText`는 `escapeHtml()`을 거친 뒤 절 번호만 `<span>`으로 감싸므로, 본문에 `<`·`>`·`&`가 있어도 그대로 글자로 보입니다. 카드 순서(`idx`)가 패널 id에 쓰이므로 **예배 항목 순서를 바꾸면 패널 id도 함께 바뀝니다**(문제 없음).

---

### 6.10 담임목사 · 섬기는 분들 2탭 (2026-12-30 추가)

`#page-pastor`를 **탭 1 `담임목사`** 와 **탭 2 `섬기는 분들`** 두 화면으로 나눴습니다.

- **탭 전환 바**: `#page-pastor` 맨 위 카드 안 2열 버튼. 버튼 id `#pastorTab-senior`(`담임목사`, 부제 `이상문 목사`) / `#pastorTab-staff`(`섬기는 분들`, 부제 `부목사 · 전도사 · 사역자`, 모바일에서는 부제 숨김). `onclick="switchPastorTab('senior'|'staff')"`, 활성은 `aria-selected="true"` + `.pastor-tab[aria-selected="true"]` CSS(`#0B5FA5` 배경·흰 글자).
- **탭 1 `#pastorPanel-senior`**: 앵커 `#pastor-main`(카드 상단) · `#pastor-tv`(TV 설교 방송 카드 바로 위) · `#pastor-greeting`(인사말 섹션). 상단 2열은 좌 `#pastorPhotoCol`(`lg:col-span-5`, 사진 `#pastorPhotoBox` = `aspect-[4/4.5]` + 슬라이드쇼 레이어 `#pastorSlideStage` + 썸네일 `#pastorThumbsGrid` + 도트 `#pastorSlideDots`) / 우 `lg:col-span-7`(학력·교단·교계 섬김 1단 목록, `담임목사님 TV 설교 방송 안내` 카드). 그 아래 전체 폭 `#pastor-greeting`에는 `담임목사 인사말 · 목회 비전`(인용 박스 2개, 3대 비전 `md:grid-cols-3` 카드, 서명 줄 + `assets/pastor-signature.png`). 사진을 누르면 `openPastorLightbox()`로 큰 사진 모달.
- **탭 2 `#pastorPanel-staff`**: 앵커 `#pastor-staff`(패널 맨 위). 부목사(임동훈·남기호)·전도사(김혜정·안기표·윤 준)·장로·협동전도사·사무간사·사역자 명단이 각각 별도 섹션 카드로 들어 있습니다. 명단을 고칠 때는 `id="pastorPanel-staff"` 안을 찾으세요.
- **함수**: `switchPastorTab(tabKey)` 하나가 두 버튼의 `aria-selected`와 두 패널의 `hidden` 클래스를 함께 토글합니다(`'staff'`가 아니면 `'senior'`). `DOMContentLoaded`에서 `switchPastorTab('senior')`를 한 번 호출해 첫 진입 기본 탭을 정합니다.
- **내비게이션**: 상단 드롭다운 `#navDrop-pastor`·모바일 `#mobPanel-pastor`의 세 항목(담임 이상문 목사 / TV 설교 방송 / 섬기는 분들)은 `navGo('pastor', anchorId, {pastorTab:'senior'|'staff'})`로 해당 탭을 연 뒤 앵커로 스크롤합니다. `navGo`의 `opts.pastorTab` 처리 한 줄이 `switchBoardTab`·`switchBoardCampus`보다 먼저 실행됩니다.
- **주의**: `#pastor-tv`는 탭 1, `#pastor-staff`는 탭 2 안에 있어서 해당 탭이 닫혀 있으면 숨겨진 패널을 가리킵니다. 링크를 새로 걸 때는 반드시 `navGo(..., {pastorTab})`를 함께 쓰세요.
- **담임목사 사진 슬라이드쇼 (2026-12-30)**: 4장이 **4초마다**(`PASTOR_SLIDE_INTERVAL = 4000`) 자동 순환합니다. 두 레이어 `#pastorMainImg`(보이는 사진) / `#pastorMainImgNext`(다음 사진)가 `.pastor-slide`이며, `opacity .7s ease-in-out` 크로스페이드 + `transform: scale(1.0 → 1.03)` 4.4초 은은한 줌. 전환이 끝나면(`PASTOR_SLIDE_SWAP_MS = 760`) 보이는 레이어가 늘 `#pastorMainImg`가 되도록 id를 맞바꿉니다(`settlePastorSlideLayers`). 현재 번호는 `#pastorSlideStage.dataset.slideIndex`.
  - **정지 조건**: 사진 영역(`#pastorPhotoCol`) 마우스 호버(`pastorSlideHoverPaused`), 키보드 포커스(`:focus-visible`), 라이트박스(`#photoLightboxModal`) 열림, `#pastorPanel-senior`/`#page-pastor` 숨김(섬기는 분들 탭·다른 페이지), `document.hidden`, `prefers-reduced-motion: reduce`(자동 전환 없음, 전환 모션 0). 다시 보이면 `syncPastorSlideshow(true)`로 4초를 새로 셉니다(훅: `navigateTo`·`switchPastorTab`·`openLightbox`·`closeModal`의 `photoLightboxModal` 종료·`visibilitychange`).
  - **수동 전환**: 썸네일 또는 도트를 누르면 `selectPastorPhoto(idx)` → `swapPastorSlideTo`로 즉시 전환하고 타이머를 4초부터 다시 셉니다. 캡션(`#pastorPhotoTitle`·`#pastorPhotoCaption`)·썸네일 활성 테두리·도트가 함께 동기화됩니다.
  - **대체 카드**: 사진을 못 불러오면 `#pastorImgFallback`(null 안전 인라인 `onerror` + `syncPastorFallback()`).
  - 사진 주소·문구를 바꿀 때는 `MEDIA_CONFIG.pastorPhotos[]`만 고치면 됩니다(첫 장은 HTML의 `#pastorMainImg src`도 함께 맞추세요).
- **담임목사 인사말 · 목회 비전 (2026-12-30)**: `#pastor-greeting`의 문구는 목사님 인사말 원문을 토씨까지 그대로 옮긴 것입니다(임의 수정 금지). 서명 이미지 `assets/pastor-signature.png`는 `이상문` 목사님 친필 서명만 투명 PNG(RGBA, 먹색 `#2C2428` 단색 + 알파)로 꺼낸 것 — 다시 만들 때는 `tools/make_pastor_signature_2026_12_30.py`.

---

### 6.11 온라인 헌금 계좌 (푸터 · QR 모달, 2026-12-30 추가)

`<footer>`의 `온라인 헌금 안내` 카드 오른쪽에 계좌 카드 두 줄이 있고, 줄마다 `복사` 버튼이 있습니다.

- **운양 계좌**: 라벨 `수협 · 예금주: 두란노교회`, 번호 `1130-0051-7532 (운양)`, 버튼 `copyText('1130-0051-7532', '운양 수협 헌금 계좌번호가 복사되었습니다.')`
- **방화 계좌**: 라벨 `수협`, 번호 `1010-0549-8379 (방화)`, 버튼 `copyText('1010-0549-8379', '방화 수협 헌금 계좌번호가 복사되었습니다.')`. **방화 계좌의 예금주는 확인되지 않아 표기하지 않았습니다.** 확인되면 라벨 `수협`을 `수협 · 예금주: ○○○`로 고치세요.
- **온라인 헌금 QR 모달(`#offeringQrModal`)**: 이미지 `assets/qr-offering.jpg`는 1130-0051-7532 계좌용 포스터(그림 안에 계좌·예금주 인쇄)이므로 이미지는 그대로 두고, 아래 문구에 두 계좌를 병기합니다: `계좌: 수협 1130-0051-7532 (운양 · 예금주: 두란노교회)` / `수협 1010-0549-8379 (방화)`.
- 계좌를 바꿀 때는 이 절의 네 곳(푸터 번호 표시·푸터 `copyText` 인자·버튼 `aria-label`·모달 문구)을 함께 고치세요.

---

### 6.12 송구영신예배 탭 · 메인 안내 팝업 · 2027-01-01 02:00 KST 자동 만료 (2026-12-31 추가)

2026~2027 송구영신예배(2026-12-31 목) 안내를 `부흥회 · 포스터` 페이지의 **`송구영신예배` 탭**과 **메인 안내 팝업**으로 보여 주고, **2027-01-01 새벽 2시(KST)**가 지나면 사용자 화면에서 자동으로 사라지게 한 기능입니다.

- **데이터 (데이터 구역, `POSTERS_DATA` 바로 아래)**
  - `const SONGGU_EXPIRE_AT = Date.parse('2027-01-01T02:00:00+09:00');` — 만료 기준 시각(ms) **한 곳** 정의. `isSongguActive(now)`가 `Date.now() < SONGGU_EXPIRE_AT`로 판단합니다.
  - `SONGGU_WORSHIP` — `thumbSrc: 'assets/songgu-2027-thumb.jpg'`(2048×1152, 원본 그대로), `scriptureRef: '이사야 32:8'`·`scriptureText`, `dateLabel: '2026년 12월 31일(목)'`, `summaryTime: '1부 방화 저녁 9시 · 2부 운양 저녁 11시'`, `campuses.banghwa`(1부·서울방화예배당 21:00)·`campuses.unyang`(2부·김포운양예배당 23:00). 각 예배당: `dateTime`·`ansuTime`·`intro`·`sections[]`(1부~5부: `part`·`title`·`time`·`leader`·`subtitle`·`place`·`readout`(교독)·`items[]`(찬양·찬송·성경봉독 `verses`·특별찬송·말씀·축도·새벽의 말씀)·`steps[]`(5부 안수기도 참여 순서))·`notices[]`(교회 소식 및 안내 5건).
  - 원본은 `(방화)송구영신순서지2025-2026 (1).hwp`·`(운양)송구영신순서지2026-2027 (2).hwp`. **교회 소식 및 안내(2쪽)는 HWP 본문이 아니라 그림**이라 렌더링 화면에서 옮겨 적었습니다.
- **포스터 탭 (`#page-posters`)**
  - 집회 구분 필터: `전체` / `송구영신예배` / `오.작.밤`. `송구영신예배` 탭 → `#songguWorshipSection`에 `buildSongguWorshipSectionHtml()`: 16:9 썸네일(`#songguThumbBtn`, 클릭 시 `openSongguZoom()` → 라이트박스 원본) → 요약 바(일시·1부/2부·이사야 32:8) → 1부/2부 전환 탭(`#songguTab-banghwa`·`#songguTab-unyang`, `setSongguCampus`) → 선택한 예배당의 1~5부 순서 → 교회 소식 및 안내 → `YouTube 두목TV 라이브 참여`·`썸네일 크게 보기` 버튼.
  - **예배당 필터 연동**: `setPosterCampus('banghwa'|'unyang')` → `activeSongguCampus`도 함께 변경(서울방화=1부, 김포운양=2부). `setSongguCampus`는 반대로 `activePosterCampus`를 맞춥니다. `전체` 예배당 필터에서는 마지막으로 본 1부/2부가 유지됩니다.
  - `전체` 집회 구분 → 송구영신예배 **대표 카드**(`buildSongguTeaserCardHtml`, CTA → `openSongguTab()`) + 오.작.밤 통합 포스터 대표 카드(`buildPosterFeatureCardHtml`). `오.작.밤` 탭 → 송구영신 영역 숨김.
  - 요약 문구: 송구영신 탭 `송구영신예배 · 1부 서울방화예배당`, 전체(만료 전) `${예배당} · 전체 2개 (송구영신예배 · 오.작.밤)`.
- **메인 안내 팝업 (`#songguWelcomeModal`, `MODAL_IDS` 등록 → 배경 클릭·Escape 닫기 공통 처리)**
  - 홈 최초 접속 시 `maybeShowSongguWelcome()`이 **1회** 자동 표시(`songguWelcomeShownThisVisit`). 조건: 만료 전 · `currentPage === 'home'` · 오늘 하루 보지 않기 아님 · 예배 라이브 팝업/다른 모달이 떠 있지 않음.
  - 구성: 썸네일(`#songguWelcomeThumbBtn`) + `2026~2027 송구영신예배 안내` + `1부 · 서울방화 저녁 9시` / `2부 · 김포운양 저녁 11시` + 이사야 32:8 한 줄 + `예배 정보 · 순서 보기 →`(`#songguWelcomeCta`) + `오늘 하루 보지 않기`(`#songguWelcomeTodayBtn`) + `닫기`. 카드 `max-h-[90vh] overflow-y-auto`.
  - **썸네일 또는 CTA 클릭 → `openSongguWorshipFromPopup()`**: 팝업을 닫고 `openSongguTab()`이 `activePosterCategory='송구영신예배'`로 `renderPosters()` → `navigateTo('posters', true, false)` → `window.scrollTo(0, 0)`.
  - **`오늘 하루 보지 않기`**: `localStorage['durannoSongguWelcomeHideUntilV2'] = String(SONGGU_EXPIRE_AT)` 저장 후 닫음(팝업 만료까지 다시 안 뜸). 지우면 다시 표시. (2026-12-31 21:40 라이브 버튼을 넣으며 키를 `…HideUntil` → `…HideUntilV2`로 올림 — 이전 키로 오늘 이미 숨긴 사용자도 새 팝업을 보게 함. 이전 키는 더 이상 읽지 않음.)
  - **충돌 방지**: `showWorshipLive()`가 `#worshipLiveModal`을 열기 전에 `closeSongguWelcomeModal()` 호출, 송구영신 팝업은 라이브 팝업이 떠 있으면 뜨지 않음.
  - **팝업 안 라이브 버튼 (2026-12-31 21:40 추가)**: 이사야 32:8 아래 빨간 박스에 `#songguLiveBtnBanghwa`(`방화 라이브 보기`, 서울방화 1부 · 저녁 9시)와 `#songguLiveBtnUnyang`(`운양 라이브 보기`, 김포운양 2부 · 저녁 11시) 두 버튼. **서울방화(두란노방화예배당)·김포운양(두목TV)은 유튜브 채널이 달라 버튼이 2개**이며 둘 다 `target="_blank" rel="noopener noreferrer"`. `applySongguLiveButtons(data)`가 `?action=live` 결과(`live && url`)로 방송 중인 버튼을 실제 라이브 영상(`watch?v=…`)으로 연결하고 `LIVE` 배지를 붙이며, 아니면 `channelUrl`(없으면 기본 채널 주소)로 연결합니다. 22:45 KST 전에는 방화 1부, 그 뒤 02:00 KST까지는 운양 2부 버튼에 빨간 테두리(`ring-2 ring-red-300 ring-offset-2`) 강조. `#songguLiveStatus`에 `서울방화 1부 방송 중` 같은 상태 문구. `refreshSongguLiveStatus()`가 팝업을 열 때·억제 중 60초 감시(`checkWorshipLiveSlot`)마다 다시 확인합니다.
- **당일 라이브 팝업 대체 (2026-12-31 21:40 추가, `isWorshipLivePopupSuppressed`)**: `isSongguActive()`(즉 `Date.now() < SONGGU_EXPIRE_AT`)인 동안에는 **별도 예배 라이브 팝업 `#worshipLiveModal`을 자동으로 띄우지 않습니다** — 방화 1부(21:00)뿐 아니라 운양 2부(23:00) 시간대까지 같은 기준입니다. `showWorshipLive()`·`pollWorshipLive()`·`checkWorshipLiveSlot()`·`initWorshipLive()` 네 곳에서 억제하며, 그동안에도 상단 라이브 버튼(`applyLiveStatusToHeader`)과 송구영신 팝업 라이브 버튼은 최신 라이브 상태로 갱신됩니다. **2027-01-01 02:00 KST가 지나 `isSongguActive()`가 false가 되면 기존 라이브 팝업 로직이 수정 없이 그대로 동작합니다.** 송구영신 관련 코드를 다시 쓸 때 이 억제 조건도 함께 확인하세요.
- **자동 만료 (`Date.now() >= SONGGU_EXPIRE_AT`, 2027-01-01 02:00 KST)**
  - 팝업: 자동 표시 안 함, `maybeShowSongguWelcome()`·`openSongguWorshipFromPopup()`·`openSongguTab()` 모두 차단(수동 열기 불가).
  - 탭: 집회 구분 필터에서 `송구영신예배` 버튼 미생성, `#songguWorshipSection` 숨김·`innerHTML=''`, `activePosterCategory`가 `송구영신예배`면 `전체`로 폴백. `filterPosters('송구영신예배')`도 `전체`로 폴백.
  - `전체` 보기: 송구영신 대표 카드 없음, 오.작.밤 통합 포스터는 그대로 표시. `#songgu` 해시 딥링크도 `전체`로 폴백.
  - 페이지를 열어 둔 경우: `startSongguExpiryWatch()`가 30초마다 확인해 만료 시 열린 팝업을 닫고 `renderPosters()`로 화면을 내립니다.
  - 만료 후 `송구영신예배` 관련은 아무것도 건드리지 않습니다 — 다시 쓰려면 `SONGGU_WORSHIP`·`SONGGU_EXPIRE_AT`만 새 일정으로 바꾸면 됩니다.
- **교회 확인 필요 (순서지 원본 대조)**: 운양 머리말 `22:50~00:30`과 4부 `00:00~00:20`·5부 안수기도 `00:20~01:00`이 10분 겹칩니다(홈페이지는 원본 표기 그대로). 방화 4부에는 `말씀`이 3부에 있고, 운양은 `말씀`이 4부 `새해를 여는 기도` 뒤에 있습니다(원본 그대로).

---

### 6.13 사진 크게 보기 확대·이동(줌/팬) (2026-12-31 추가)

공용 사진 라이트박스 `#photoLightboxModal`에서 작은 글씨를 확대해 읽을 수 있도록 **휠·핀치 줌과 드래그 이동**을 넣었습니다. 행사 앨범·성전 사진·포스터·송구영신 썸네일 모두 같은 라이트박스를 씁니다.

- **상태**: `lightboxZoomState = { scale, tx, ty }` (1.0x~4.0x, 이동 px). `window.getLightboxZoom()`로 현재 값을 읽습니다.
- **조작**
  - 마우스 휠: `#lightboxStage`의 `wheel`(`passive:false`, `preventDefault`) → `zoomLightboxAt(scale × e^(-deltaY×0.002), clientX, clientY)` — **커서 아래 지점을 고정**한 채 확대·축소. `deltaMode===1`이면 ×33.
  - 두 손가락 핀치(모바일): `touchstart`(2손가락)에서 거리 기록 → `touchmove`에서 거리 비율로 확대(가운데 지점 기준).
  - 드래그 이동: `scale > 1.01`일 때만 마우스 `mousedown`→`mousemove`(window)→`mouseup`, 모바일은 한 손가락 `touchmove`(preventDefault). `clampLightboxPan()`이 무대 밖으로 완전히 벗어나지 않게 제한.
  - 1.0x 모바일 좌우 스와이프(이전/다음 사진, 45px)는 **그대로** 동작합니다(`initLightboxSwipe`). 확대 상태에서는 넘기지 않고 이동만 합니다.
  - 보조 컨트롤 `#lightboxZoomBar`: `#lightboxZoomOut`(`−`, `adjustLightboxZoom(-0.25)`), `#lightboxZoomLabel`(현재 배율 `100%`, `aria-live`), `#lightboxZoomIn`(`+`, `+0.25`), `#lightboxZoomReset`(`초기화`). 더블클릭은 1x↔2x 토글. 안내 `#lightboxZoomHint`.
  - CSS: `#lightboxStage` `overflow:hidden`, `.lb-zoomed` `touch-action:none`, `#lightboxImg` `transform-origin:center`·`is-animating`(transition .18s), `.lb-dragging` 커서.
- **자동 초기화**: `openLightbox`·`updateLightboxView`(다음/이전 사진으로 넘길 때)·`closeModal('photoLightboxModal')`(닫기·Escape)에서 `resetLightboxZoom(false)` → 배율 1.0x·위치 (0, 0)·라벨 100%.
- **기존 기능**: 화살표(`stepLightbox`), 키보드 좌우 화살표, 모바일 스와이프, 캡션/카운터, 담임목사 사진 슬라이드쇼 정지 훅은 변경 없습니다.

---

### 6.14 2027 두란노 성경읽기 탭 · 매일 '오늘의 묵상 말씀' 팝업 (2027-01-02 추가)

두란노교회가 2027년 한 해 동안 **연대기 1년 성경통독(1/1~12/31, 총 1,189장)** 을 하도록, 통독표 탭과 매일 뜨는 '오늘의 묵상 말씀' 팝업을 넣었습니다.

- **데이터 (`index.html` 안)**
  - `BIBLE_READING_2027` — 365개 항목 `{ date: '2027-MM-DD', day: 1..365, section: '구간명', reading: '범위' }` (예: `{ date: '2027-01-02', day: 2, section: '태초·족장', reading: '창세기 4-6장' }`). 화면에는 `-`를 en dash로 바꿔 `창세기 4–6장`처럼 보여 줍니다(`formatBibleReading`).
  - `BIBLE_READING_SECTIONS` — 12개 구간 `{ name, start, end, books }` (태초·족장 1–30 → 요한계시록 361–365). 각 구간 끝 다음 날부터 다음 구간입니다.
  - `BIBLE_READING_IMAGES` — 통독표 4장 라이트박스 항목(`src`, `title`, `caption`).
  - 원본 통독표 이미지 4장(1/4: 1/1~4/5, 2/4: 4/6~7/9, 3/4: 7/10~10/12, 4/4: 10/13~12/31)에서 옮겼고 **365일·날짜 연속·총 1,189장·66권 각 장이 정확히 한 번씩** 들어 있는지 파이썬으로 검증했습니다. 통독표를 고치면 `BIBLE_READING_2027`과 `tools/bible_reading_2027_data.json`(원본 데이터)을 함께 고친 뒤 같은 검증을 다시 하세요.
  - 기간 상수: `BIBLE_READING_START = '2027-01-01'`, `BIBLE_READING_END = '2027-12-31'` (KST 날짜 문자열 비교).
- **소식·나눔 > 2027 두란노 성경읽기 탭 (`#hubPanel-bible`)**
  - 탭 버튼 `#hubTab-bible` (탭 바 맨 끝) · 드롭다운 `#navDrop-news`·모바일 `#mobPanel-news` 항목은 `navGo('news','hubPanel-bible',{hub:'bible'})`.
  - 상단 **오늘 진행 카드** `#bibleTodayCard`: `renderBibleReadingTodayCard()`가 오늘(KST) 기준으로 날짜(`#bibleTodayDate`)·`N일차`(`#bibleTodayDay`)·구간 배지(`#bibleTodaySection`)·구간 책(`#bibleTodaySectionBooks`)·오늘의 말씀(`#bibleTodayReading`)·진행률 바(`#bibleTodayProgressBar`·`#bibleTodayProgressPct`·`#bibleTodayProgressText`)를 채웁니다. `switchHubTab('bible')` 때 다시 그립니다.
  - **통독표 이미지 4장** `#bibleReadingPages`: 데스크톱·태블릿(`md` 이상)은 2단 원본 1장, 모바일(767px 이하)은 좌·우 단을 나눈 세로 크롭 2장을 이어 붙여 글씨가 크게 보입니다. 이미지(버튼)를 누르면 `openBibleReadingLightbox(0~3)` → 공용 `#photoLightboxModal`(휠·핀치 줌 1.0x~4.0x, 확대 후 드래그, −/+/초기화). 이미지는 `loading="lazy"`.
  - 기간 전에는 1월 1일(1일차)을 `2027년 1월 1일(금) 시작` 배지(`#bibleTodayStateBadge`)와 함께, 기간 후에는 12월 31일(365일차)을 `365일 통독 완료` 배지와 함께 보여 줍니다.
- **매일 팝업 `#dailyBibleModal`**
  - 2027-01-01 ~ 2027-12-31(KST)에만 자동으로 뜹니다(`isDailyBibleActive`). `MODAL_IDS`에 등록되어 배경 클릭·Escape로 닫히고, `max-h-[90vh] overflow-y-auto`.
  - 내용: 배지 `오늘의 묵상 말씀` + `2027 두란노 성경읽기`, 날짜 `#dailyBibleDate`(예: `2027년 1월 2일 (토)`), `#dailyBibleDayNum` `N일차` + `/ 365일 중`, 구간 `#dailyBibleSection`·책 `#dailyBibleSectionBooks`, `오늘의 말씀` `#dailyBibleReading`(예: `창세기 4–6장`), 진행률 바.
  - **오늘의 말씀 보러가기 ↗ (2027-01-02 추가 — 대한성서공회 공식 개역개정 링크)**: 팝업의 '오늘의 말씀' 박스 아래 메인 링크 `#dailyBibleReadLink`(`<a target="_blank" rel="noopener noreferrer">`)가 오늘 말씀의 **첫 번째 책·첫 장**을 대한성서공회 공식 성경읽기 페이지로 새 창에서 엽니다. URL 규격은 `https://www.bskorea.or.kr/bible/korbibReadpage.php?version=GAE&book={책코드}&chap={장}`(개역개정 `GAE`, 66권 책 코드는 공식 페이지 `bible/js/bible.list.js`의 `szGAEBook`과 같은 `gen`·`exo`·`psa`·`1jn`·`rev` 등이며, 화면 표기 `요한일서·요한이서·요한삼서`는 공식 이름 `요한1서·요한2서·요한3서` 코드 `1jn`·`2jn`·`3jn`에 대응합니다). 성경 본문은 홈페이지에 저장하지 않고 공식 페이지 링크만 연결합니다(저작권 안전·비용 0원). 구현: `BIBLE_BSKOREA_READ_BASE`·`BIBLE_BSKOREA_BOOK_CODES`·`parseBibleReadingParts(reading)`·`buildBskoreaBibleUrl(book, chap)`·`getBibleReadingBookLinks(reading)`·`renderDailyBibleReadLinks(entry)`를 `refreshDailyBiblePopupContent()`가 호출합니다. 서로 다른 책이 2권 이상인 날(365일 중 79일)만 버튼 아래 `#dailyBibleExtraLinks`에 책별 보조 링크(`욥기 1장부터 보기 ↗` — 그 책의 첫 장, 날마다 최대 3개·총 93개)를 1개씩 표시하고, 1권인 날은 메인 버튼 하나만 보입니다. 버튼 아래 안내 문구는 `대한성서공회 공식 개역개정 페이지가 새 창으로 열립니다.`입니다. 365일 458개 책별 링크(메인 365 + 보조 93) 모두 공식 책 코드·장 번호와 일치하는지 검증했습니다.
  - 버튼: `오늘의 말씀 보러가기 ↗`(메인 링크, 위 항목) · `통독표 전체 보기 →`(보조 버튼 — `openBibleReadingTabFromPopup()` — 모달을 닫고 320ms 뒤 `navGo('news','hubPanel-bible',{hub:'bible'})`), `오늘 하루 보지 않기`(`dismissDailyBibleToday()` → `localStorage['durannoDailyBibleHideDate'] = KST 날짜 'YYYY-MM-DD'`), `확인`/`×`(`closeDailyBibleModal()` — 닫은 날짜는 `dailyBibleDismissedDate`에 기억해 이번 방문·그 날은 다시 띄우지 않음. 저장하지 않으므로 다음 방문에는 다시 뜹니다).
  - 이 기능은 **팝업 `#dailyBibleModal`에만** 있습니다. 소식·나눔 > 2027 두란노 성경읽기 탭(`#hubPanel-bible`)과 예배 라이브 팝업 우선 순서는 바꾸지 않았습니다.
  - **노출 순서(예배 라이브 팝업과의 관계)** — `initDailyBiblePopup()`가 `DOMContentLoaded`에서 `initWorshipLive()` 다음에 실행됩니다.
    1. 예배 시간대가 아니면(`currentWorshipLiveSlot() === null`) 바로 `maybeShowDailyBible()`.
    2. 예배 시간대면 `worshipLiveInitPromise`(라이브 API 확인, 최대 4초)를 기다립니다. 라이브면 `#worshipLiveModal`이 먼저 뜨고(그때 `markDailyBiblePendingAfterLive()`), 성경일독 팝업은 띄우지 않습니다. 라이브가 아니거나 응답이 실패·지연되면 바로 성경일독 팝업을 띄웁니다.
    3. `#worshipLiveModal`이 어떻게 닫히든(닫기·×·배경 클릭·Escape·`오늘 이 예배 다시 보지 않기`) `closeModal('worshipLiveModal')`의 종료 처리에서 `onWorshipLiveModalClosed()`가 불려 180ms 뒤 성경일독 팝업을 이어서 띄웁니다.
    4. 페이지를 열어 둔 채 60초 감시(`checkWorshipLiveSlot`)·30초 폴링으로 라이브가 나중에 뜨면 `showWorshipLive()`가 `handleDailyBibleBeforeWorshipLive()`로 열려 있던 성경일독 팝업을 잠시 닫고(`dailyBibleReopenAfterLive` — 사용자가 닫은 것으로 기록하지 않음) 라이브 팝업을 띄웁니다. 그 라이브 팝업을 닫으면 `onWorshipLiveModalClosed()`가 `force: true`로 성경일독 팝업을 다시 띄웁니다. 두 모달은 동시에 열지 않습니다.
  - **자정·기간 만료**: 30초 간격 `checkDailyBibleDayChange()`(탭이 보일 때만)가 KST 날짜가 바뀌면 탭 카드·팝업 내용을 새 날짜로 바꾸고 새 날짜 팝업을 한 번 띄웁니다. 2027-12-31 24:00(KST)이 지나면 열려 있는 팝업을 닫습니다. `visibilitychange`로 돌아올 때도 확인합니다.
- **주의**: `maybeShowDailyBible()`은 다른 모달이 이미 열려 있으면(`.fixed.inset-0.z-50`) 겹치지 않게 띄우지 않습니다. `worshipLiveInitPromise`는 `initWorshipLive()`가 채우는 전역 `let`입니다.

---

## 7. 절대 지켜야 할 규칙 (보안·개인정보·연동)

### 7-1. 이 저장소는 **공개(Public)** 입니다

커밋하는 순간 전 세계에 공개되고, 검색엔진·아카이브에 남습니다. 아래는 **어떤 이유로도 넣지 않습니다.**

| 금지 항목 | 이유 |
| --- | --- |
| 개인 **휴대전화 번호**(`010-…`) | 성도·교역자 개인정보. 과거에 전수 삭제한 이력이 있음 |
| **개인 이메일 주소**, 개인 SNS 계정 아이디 | 스팸·사칭 표적 |
| **게시판 마스터키**, 관리자 비밀번호·숫자 | 게시판 전체 열람·삭제 권한 |
| 게시판 **Google 스프레드시트 ID**, Apps Script **웹 앱 URL** 확장·재배포 | 연동 파손·악용 위험. 문서에 옮겨 적지도 마세요 |
| 주민번호·헌금 내역·심방 내용 등 민감 정보 | |
| 로컬 개발 경로, 개인 PC 경로 | 외부 AI·기여자에게 의미 없음 |

- 허용되는 연락처는 **교회 대표 유선번호**뿐입니다: 서울방화 `02-2662-5591`, 김포운양 `031-987-9106`.
- **과거 커밋 히스토리**: 2026-12-12에 `git filter-repo`로 2026-12-03 초기 커밋까지의 모든 커밋·모든 브랜치에서 `010-` 휴대전화 번호를 `010-****-****`로 마스킹하고 `main`·`gh-pages`를 force-push했습니다(커밋 해시 전부 변경). 이력 정리 백업은 저장소 밖 `downloads/`에 두었습니다.
- 커밋 전 자기 점검:

```bash
grep -nE "010-|@gmail|@naver|비밀번호|master|마스터키" index.html
git diff --cached | grep -nE "010-|@(gmail|naver|daum)\." 
```

### 7-2. 게시판 연동은 건드리지 않습니다

- `index.html` 안의 **`BOARD_API_URL` 상수**(Apps Script 웹 앱 주소)와, 그 주소로 보내는 `action` 규약(`list`, `photos`, `unlock`, `visit`, `stats`, `live`, `create`, `delete`)은 **임의로 수정 금지**입니다. `unlock`(비밀번호 확인)은 **POST 전용**입니다.
- 서버 코드(Apps Script)는 이 저장소에 없습니다. Google 쪽 프로젝트를 수정해야 하는 일이면 **사람에게 확인**을 받으세요. AI가 임의로 재배포하면 게시판이 멈출 수 있습니다.
- `POST`는 `Content-Type: text/plain`으로 보내 브라우저 preflight를 피하는 구조입니다. `application/json`으로 "고치면" CORS로 막힙니다.
- 사진 첨부는 **최대 3장, 긴 변 800px, JPEG 품질 0.62, dataURL 45,000자 이내**로 압축해 시트 셀에 저장합니다. 이 한도를 늘리면 시트 셀 한도(50,000자)에 걸립니다.
- 압축 함수는 `compressImageFile(file, maxSide, quality)`입니다. 2026-12-03~12-12 사이에 이 정의가 빠져 **사진 첨부가 조용히 실패**하던 버그를 2026-12-12에 복구했습니다. 이 함수를 지우면 다시 사진이 첨부되지 않습니다(글은 사진 없이 저장됨).
- 게시판 **목록(`list`) 응답에는 사진 데이터가 없습니다**(`photoCount` 장수만). 사진은 글 상세를 열 때 `?action=photos&id=` 로, 비밀글은 `unlock` 응답에 함께 받습니다. 목록에 사진을 다시 넣으면 모바일에서 게시판이 느려집니다.
- 목록의 연락처는 **서버에서 마스킹한 값**(`010-****-5678`)만 내려갑니다. 원본은 `unlock` 성공 시에만 옵니다. 화면 마스킹을 없애거나 서버가 원본을 내려주게 바꾸지 마세요.
- **삭제 권한**: 비밀글은 작성 비밀번호(또는 관리자 마스터키), 공개글은 작성 시 적은 **연락처 뒷 4자리**(또는 마스터키)가 맞아야 삭제됩니다. 비밀번호·삭제 확인 실패가 5회 쌓이면 그 글은 10분간 잠깁니다.
- 게시판 목록은 첫 화면에서 미리 부르지 않고 **게시판 화면에 들어갈 때 한 번** 불러옵니다(`ensureBoardInit`).
- 새가족 이름은 목록에서 **마스킹(김○○)** 되어 표시됩니다. 마스킹을 없애지 마세요.
- 방문자 수는 같은 웹 앱의 `visit`/`stats`를 사용합니다. 세션당 1회 증가가 의도된 동작입니다.

### 7-3. SEO·메타태그는 유지합니다

아래는 검색 노출·공유 미리보기에 직결됩니다. **삭제·변경 시 사람에게 확인**하세요.

- `<title>` — `두란노교회 | 사도행전을 이어가는 교회 · Duranno Sungkyul Church`
- `<meta name="description">`
- `<link rel="canonical" href="https://durannochurch.com/">`
- `og:title` / `og:description` / `og:image`(절대 URL, 1200×630) / `og:url` / `twitter:card` 계열
- `<script type="application/ld+json">` 의 `schema.org/Church` (교회명·대표전화·두 예배당 주소·`sameAs` SNS)
- `<meta name="naver-site-verification">` (네이버 소유확인 — 지우면 검색 등록이 풀릴 수 있음)
- `<meta name="robots" content="index, follow">` — **검색 노출을 원하지 않을 때만** 바꿉니다
- `<meta name="color-scheme" content="light only">` / `<meta name="supported-color-schemes" content="light only">` — OS·브라우저 다크모드에서도 라이트 모드(흰 화면)로 고정(2026-12-20 추가). 지우면 삼성인터넷·크롬 자동 다크에서 화면이 어두워질 수 있습니다
- `robots.txt`, `sitemap.xml` (도메인·경로 변경 시 함께 갱신)
- 페이지 제목(`h1`)은 페이지마다 1개. 새 섹션을 넣을 때 `h1`을 중복 생성하지 마세요.

### 7-4. 모바일 확인은 필수입니다

성도 대부분이 휴대폰으로 봅니다. **수정 후 반드시 아래 폭에서 확인**하세요.

| 폭 | 대상 |
| --- | --- |
| 390px | 일반 휴대폰 (가장 중요) |
| 768px | 태블릿 |
| 1024px | 노트북 (히어로 장식 요소로 가로 스크롤이 생기는 기존 이슈가 있음) |
| 1440px | 데스크톱 |

확인 항목: 가로 스크롤 없음, 메뉴 열기/닫기, 탭 전환, 모달 열기/닫기 및 스크롤, 글자 잘림, 버튼 터치 영역(최소 44px), 표(사업장 39곳) 1열 전환.

---

## 8. 배포 절차

### 8-1. 처음 받기

```bash
git clone https://github.com/duranno-church/duranno-church.github.io.git
cd duranno-church.github.io
git checkout gh-pages          # 배포되는 브랜치에서 작업
```

### 8-2. 로컬 미리보기 (빌드 없음)

```bash
python3 -m http.server 8000
# 브라우저에서 http://localhost:8000 열기
```

`index.html`을 파일로 직접 열어도 대부분 동작하지만, 게시판 API 호출은 `file://`에서 막힐 수 있으므로 로컬 서버 사용을 권장합니다.

### 8-3. 수정 → 커밋 → 배포

```bash
# 1) 수정 (index.html, assets/ 추가 등)
# 2) 문법·링크 자체 점검 (선택)
python3 - <<'EOF'
import re, os
html = open('index.html', encoding='utf-8').read()
refs = set(re.findall(r"assets/[A-Za-z0-9_\-./]+", html))
missing = [r for r in sorted(refs) if not os.path.exists(r)]
print('참조', len(refs), '누락', len(missing))
[print(' MISSING', m) for m in missing]
EOF

# 3) 커밋 (바뀐 파일만 명시적으로 add)
git add index.html assets/
git commit -m "12월 13일 주보 반영: 주일 설교·교회 소식·봉사자·릴레이 기도"

# 4) 두 브랜치에 같은 커밋을 푸시
git push origin HEAD:gh-pages
git push origin HEAD:main
```

- 로컬 `main`이 **뒤처져 있어** 푸시가 거부되면 fast-forward로 맞춥니다: `git fetch origin && git branch -f main origin/main` 후 다시 `git push origin main`.
- 두 브랜치 내용이 **갈라졌으면** **force로 덮지 말고** 병합합니다.

```bash
git fetch origin
git merge origin/main        # 충돌 해결 후
git push origin HEAD:gh-pages
git push origin HEAD:main
```

- `git add .`은 피하세요. 테스트 스크립트·백업 파일이 함께 배포됩니다.
- **백업**은 저장소 밖에 둡니다(예: `index.backup-2026-12-13.html`을 로컬에 보관). 저장소에 넣으면 공개·배포됩니다.

### 8-4. 배포 확인

```bash
# 1) Pages 빌드 상태
gh api repos/duranno-church/duranno-church.github.io/pages/builds/latest --jq '{status,created_at}'

# 2) 실제 사이트 응답 (1~2분 뒤)
curl -sI https://durannochurch.com/ | head -5
curl -s https://durannochurch.com/ | grep -c "이번 주에 바꾼 문구"

# 3) 이 문서가 사이트에서 열리는지
curl -sI https://durannochurch.com/AI_GUIDE.md | head -3
```

- 브라우저에서 확인할 때는 **캐시 때문에 옛 화면이 보일 수 있습니다.** 강력 새로고침(Ctrl+Shift+R) 또는 `https://durannochurch.com/?v=2`처럼 쿼리를 붙여 확인하세요.
- 빌드가 `errored`면 `Settings → Pages`와 `gh-pages`의 파일 상태를 확인합니다. 대개 `CNAME` 삭제나 잘못된 파일명(대소문자) 문제입니다.

---

## 9. 배포 후 확인 체크리스트

- [ ] 홈 첫 화면이 3초 안에 뜨고 히어로 사진이 넘어간다
- [ ] 9개 메뉴(데스크톱 드롭다운 / 모바일 아코디언) 모두 열리고 해당 페이지로 이동한다
- [ ] 아래로 스크롤하면 상단 헤더가 숨고, 위로 스크롤·최상단이면 다시 보인다 (전체메뉴·모달 열림 중에는 숨지 않는다)
- [ ] 헤더 로고에 흰 네모 배경이 없고, 다크모드에서도 흰 화면(라이트 모드)으로 보인다
- [ ] 예배·설교: 설교 제목·본문·3대 대지·예배별 말씀 카드가 새 주보와 일치한다
- [ ] 소식·나눔 7개 탭: 교회 소식 / 봉사자 / 릴레이 기도 / 동아리 / 가족 사업장 / 행사 사진 / 2027 두란노 성경읽기가 모두 보인다
- [ ] 2027 두란노 성경읽기 탭: 오늘 진행 카드(N일차/365일·구간·오늘의 말씀·진행률)와 통독표 4장이 보이고, 이미지를 누르면 크게 보기(휠·핀치 줌)가 열린다
- [ ] 매일 팝업: 2027-01-01~12-31(KST)에 하루 1회 '오늘의 묵상 말씀'이 뜨고, 예배 시간대에 라이브가 있으면 라이브 팝업을 닫은 뒤에 이어서 뜨며, `오늘 하루 보지 않기` 후에는 그 날 다시 뜨지 않는다
- [ ] 행사 사진: 새 앨범이 **맨 앞**에 오고, 썸네일 클릭 → 라이트박스 → 좌우 넘기기/닫기가 된다
- [ ] 모바일에서 사진을 좌우로 밀어(스와이프) 이전·다음 사진으로 넘어가고, 세로로 그은 손가락에는 넘어가지 않는다
- [ ] 사진 크게 보기에서 마우스 휠·핀치로 확대(1.0x~4.0x)되고, 확대 상태에서 드래그로 이동하며, `−`/`+`/`초기화`·더블클릭 1x↔2x·Escape 리셋이 동작한다
- [ ] 홈 최초 접속 시 송구영신예배 안내 팝업이 1회 뜨고(2027-01-01 02:00 KST 전), 썸네일·CTA로 송구영신예배 탭으로 이동하며, `오늘 하루 보지 않기` 후에는 다시 뜨지 않는다 — 02:00 KST 이후에는 팝업·탭·카드가 모두 사라지고 오.작.밤 포스터만 보인다
- [ ] 주보 QR 페이지와 온라인 주보 모달이 열린다
- [ ] 모바일 390px에서 가로 스크롤이 없다
- [ ] 콘솔(F12)에 빨간 오류가 없다 (`SyntaxError`, `Unexpected token`이 있으면 JS 문법 오류)
- [ ] 이미지 404가 없다
- [ ] 푸터 유튜브·인스타·카카오톡 링크가 열린다
- [ ] `https://durannochurch.com` 과 `https://두란노교회.com` 둘 다 열린다 (한글 도메인은 리다이렉트)
- [ ] `010-`·개인 이메일이 새로 들어가지 않았다

---

## 10. 알려진 함정과 문제 해결

| 증상 | 원인 | 해결 |
| --- | --- | --- |
| **화면이 하얗게 비어 있음** | ① JS 문법 오류 ② Tailwind CDN 차단/지연 | 콘솔 확인 → `WEEKLY_DATA` 따옴표·쉼표 점검. CDN이 막히는 회선에서는 CSS를 파일에 인라인하는 것이 근본 해결(미적용 과제) |
| 데이터는 고쳤는데 화면이 그대로 | `data-bind` 요소가 아니라 **정적 HTML**을 봐야 하는 곳 | 6.1-3 목록 확인 |
| 메뉴에 옛 날짜(12/6)가 남음 | HTML 정적 문구 미수정 | `· 12/6`, `은혜의 샘 · 12월 6일` 검색해 수정 |
| 행사 사진이 회색 자리로 나옴 | 파일 경로 오타·대소문자·폴더 미생성 | `assets/events/...` 실제 파일명과 정확히 일치시키기 |
| 사진이 세로로 눕거나 잘림 | EXIF 회전 또는 `data-ar` 불일치 | 업로드 전 회전 저장, `data-ar` 수정 |
| 모달이 닫히지 않음 | `closeModal('id')`의 id 오타, `hidden`/`flex` 클래스 | 모달은 `hidden` ↔ `flex` 토글. `openModal`/`closeModal`만 사용 |
| 1024px에서 가로 스크롤 | 히어로 장식 요소 (수정 전부터 있던 문제) | 해당 폭에서 장식 요소 `overflow`/`max-width` 조정 |
| `main` 푸시 거부 | 두 브랜치 히스토리 갈라짐 | `git fetch && git merge origin/main` 후 다시 푸시 |
| 사이트가 안 바뀜 | `main`에만 푸시함 / 캐시 | `gh-pages` 푸시 확인, 강력 새로고침 |
| 게시판 목록이 비어 있음 | Apps Script 권한·배포 문제 또는 네트워크 | **주소를 고치지 말고** 사람에게 보고. 브라우저 차단(광고 차단기)일 수도 있음 |
| 라이브 팝업이 안 뜸 | ① 예배 시간대가 아님 ② 그 채널이 실제로 방송 중이 아님 ③ `localStorage`의 “다시 보지 않기” ④ `?action=live` 응답 확인 | 주소창에서 `BOARD_API_URL?action=live`를 열어 `live`·`error` 값을 확인. 예배 시간표는 `WORSHIP_LIVE_SERVICES` |
| 파일이 갑자기 커짐 | Base64 이미지 추가 | `assets/` 파일로 교체 |

### 10-1. 손대지 말아야 할 것

- `CNAME`, `robots.txt`, `sitemap.xml`의 도메인 문자열 (`durannochurch.com`)
- `BOARD_API_URL`, 게시판 `action` 규약, 사진 압축 상수
- `schema.org/Church` JSON-LD의 구조
- `MEDIA_CONFIG`의 기존 사진 경로(교체는 가능, 삭제는 금지)
- `VALID_PAGES` 배열과 `page-*` 섹션 id (라우팅·히스토리·딥링크가 걸려 있음)

---

## 11. 코드 스타일·수정 규칙

1. **한국어 주석을 유지**하세요. 교회 실무자가 읽습니다.
2. 새 렌더러를 만들면 `function renderXxx()` 형태로 두고, 초기화 시점(`DOMContentLoaded` 핸들러)에서 호출합니다.
3. **사용자 입력을 HTML로 넣을 때는 `escapeHtml()`을 거칩니다.** (게시판 본문·이름·사진 설명)
4. `onclick="fn('값')"` 안에 들어가는 id는 **영문·숫자·`-`·`_`만** 씁니다. (따옴표·한글이 들어가면 스크립트가 깨짐 — `eventSafeId()`가 방어)
5. 새 페이지/탭을 추가할 때:
   - `<section id="page-새이름" class="page-view hidden py-10 md:py-14">` 추가
   - `VALID_PAGES` 배열에 키 추가
   - 데스크톱(`data-nav`)·모바일(`navGo`)·퀵 내비게이션(`quickNav`)에 버튼 추가
   - 접근성: `aria-label`, `aria-expanded`, 키보드(Enter/Space) 동작
6. 모달은 기존 패턴을 복사합니다: `<div id="xModal" class="fixed inset-0 z-50 hidden items-center justify-center bg-black/65 backdrop-blur-sm p-4">` + 내부 `max-h-[88vh] overflow-y-auto`.
7. 버튼·링크 색은 `duranno-600`(주), `duranno-800`(진한), 보조는 `bg-duranno-50 text-duranno-700`.
8. 외부 라이브러리를 새로 추가하지 마세요. 필요하면 먼저 사람에게 물어봅니다(무료·경량 원칙).
9. 한 번에 여러 곳을 고칠 때는 **데이터 → HTML 정적 문구 → 확인** 순서로, 커밋 메시지에 무엇을 바꿨는지 한국어로 남깁니다. (예: `12월 13일 주보 반영: 주일 설교·교회 소식·봉사자·릴레이 기도`)
10. 애매하면 **바꾸지 않고 질문**합니다. 이름·전화번호·일정은 오타 하나가 교회 전체에 퍼집니다.

---

## 12. 참고: 교회 기본 정보 (공개 가능한 범위)

| 항목 | 내용 |
| --- | --- |
| 교회명 | 두란노교회 (예수교대한성결교회) |
| 표어 | 사도행전을 이어가는 교회 |
| 담임 | 이상문 목사 |
| 서울방화예배당 | 서울특별시 강서구 금낭화로 52 · ☎ 02-2662-5591 (담임 임동훈 목사) |
| 김포운양예배당 | 경기도 김포시 모담공원로 62 · ☎ 031-987-9106 (담임 남기호 목사) |
| 유튜브 | `https://www.youtube.com/@durannotv/featured` (두목TV) |
| 인스타그램 | `https://www.instagram.com/duranno_church` |
| 카카오톡 채널 | `https://pf.kakao.com/_lxaxoCT` |

> 여기에 적힌 것 외의 개인 연락처·이메일·계정은 **문서에도 코드에도 추가하지 않습니다.**

---

## 13. 이 문서의 갱신

- 구조(파일·데이터 키·배포 방식)가 바뀌면 **이 문서를 같은 커밋에서 함께 갱신**하세요.
- 문서도 `gh-pages`에 올라가므로 `https://durannochurch.com/AI_GUIDE.md`로 열립니다.
- 문서에 비밀값을 적지 않습니다. 비밀값이 필요한 작업은 저장소 밖(교회 내부 공유)에서 처리합니다.
