# BLUEOUT 10초 광고 스토리보드

> Codyssey 2-1 · AI로 글·그림·영상 만들어 나만의 광고 만들기
> 원본 트레일러: `BLUEOUT-Unity-Fellowship-2026-Trailer.mp4` (78.7초, 1080p30, [YouTube](https://youtu.be/wXSMgzrpHtA))
> 대상 서비스: `BLUEOUT` ([pvqgames.com](https://pvqgames.com/?lang=en))

## [서비스 정체성]

- **서비스 이름**: BLUEOUT (`pvqgames.com`)
- **한 줄 소개**: PC 브라우저에서 바로 달리고 iPhone QR 3D 자이로로 조종하는 3D 전투기 레이싱 게임.
- **톤앤매너**: WipEout식 속도감과 Ace Combat식 교전의 긴장감을 어두운 배경·크림색 워드마크(`#F3EFE6`/`#FAF6EE`)·딥 잉크(`#0C1220`) Game OS 스타일로 짧고 강렬하게 전달한다. 내레이션은 과장 없이 핵심만 담는 평서형 영어 톤을 유지한다.
- **대상 고객**: 별도 설치·계정 없이 PC와 스마트폰만으로 즉각적인 속도감과 전투 레이싱을 경험하고 싶은 게이머.
- **차별점(USP)**: `Sky`(조준) · `Hydro-Skim`(최고속·수냉 재장전) · `Wave-Dive`(추적 회피·`Air Breach`) 3단 공간 레이싱과 무설치 iPhone QR 3D 자이로 조종.
- **캠페인 목표**: **전환** (광고를 본 사람이 `pvqgames.com`에 접속해 라이브 WebGL2 데모를 한 번 플레이하게 만듦).
- **핵심 메시지**: 하늘에서 록온하고, 물속으로 숨고, QR 하나로 폰을 조종기 삼아 지금 바로 달린다.

## 스토리라인과 최종 영상 규격

- **스토리라인 구조**: **가치 전달 구조** (강렬한 전투·부상 훅 → 3단 공간 메커니즘 → 폰 QR 자이로 차별점 → 브랜드·접속 유도 CTA)
- **10초에 넣지 않기로 한 장면과 기준**:
  - 3D 피트 격납고 5기체 소개(`00:07–00:14`), 1인칭 조종석 무전(`00:38–00:48`), 2027 Steam 로드맵 상세(`01:08–01:17` 후반)는 10초 안에 정보 과밀을 막고 **게임 핵심 재미 + 무설치 QR 조작 + 접속 CTA**에만 집중하기 위해 제외했다.

### [최종 영상 파일 정보]

- **파일명**: `광고_BLUEOUT.mp4` *(원본 78.7초 트레일러에서 핵심 4구간을 추출·통합한 10초 제출본)*
- **길이**: **10.00초** *(규격: 5초 이상 10초 이내)*
- **해상도**: **1920×1080** *(16:9, 짧은 변 720px 이상 충족)*
- **프레임레이트**: **30fps** (H.264 / AAC)
- **브랜드 노출 구간**: **7.00–10.00초 (마지막 3.00초)** — `BLUEOUT` 워드마크, `pvqgames.com`, 라이브 데모 CTA 표시

*(참고: 이 과제 원문은 통합 미션의 여행지 추천 웹 서비스를 광고 대상으로 명시합니다. 실제 제출 중인 `BLUEOUT / pvqgames.com`의 대상 변경 인정 여부는 평가 기준에 따라 별도 확인이 필요합니다.)*

## 씬별 스토리보드 (10개 필수 필드)

### [씬 1] 훅 — 추월과 수중 돌파 (`AIR BREACH!`)
- **씬 번호**: 1
- **씬 길이**: 2.00초 (0.00–2.00초 / 원본 `00:00–00:02`)
- **목표 메시지**: 첫 2초 안에 전투기 레이싱의 속도감과 수중 돌파(`AIR BREACH`) 쾌감을 각인한다.
- **화면 구성**: `P8→P3/P4` 추월 주행 직후 물속에서 수면 위로 솟구치는 `AIR BREACH!` 1.0x 실제 플레이 컷. 상단 `LIVE DEMO · 1.0x REAL-TIME` 배지 표시.
- **내레이션**: "Lock missiles in the sky. Dive underwater to break the lock."
- **사용 도구**: 텍스트(기획/문안) + 영상/오디오(실제 게임 1.0x 캡처 + ElevenLabs VO + 디지털 효과음)
- **사용 목적**: 첫 프레임부터 단순 메뉴가 아닌 고속 전투 레이싱 장면을 보여줘 시청 이탈을 막고 게임 장르를 즉시 전달한다.
- **입력 프롬프트 원문 · [오디오 생성]**:
  > Concise, grounded English trailer voiceover, plain-spoken confident tone, crisp pacing: "Lock missiles in the sky. Dive underwater to break the lock."
- **출력 결과 요약**: 약 2초 내외의 단단한 훅 내레이션과 실제 수중 돌파 SFX를 동기화해 첫 컷 몰입감을 확보했다.
- **생성 결과 파일명**: `blueout_s01_hook_v1.mp4` (원본 트레일러 `00:00–00:02` 발췌)

### [씬 2] 3단 공간 메커니즘 — Sky · Hydro-Skim · Wave-Dive
- **씬 번호**: 2
- **씬 길이**: 2.00초 (2.00–4.00초 / 원본 `00:26–00:28`)
- **목표 메시지**: 하늘·수면·수중을 오가는 전략적 레이싱이 이 게임만의 핵심 루프다.
- **화면 구성**: 경쟁 기체가 프레임에 보이는 상태에서 수면 질주(`HYDRO-SKIM · RESUPPLY`)와 잠수 회피(`WAVE-DIVE · DODGE`)로 이어지는 컷 전환 + 짧은 키네틱 키워드 배지.
- **내레이션**: "Skim the waves to reload, dive to break pursuit." *(또는 SFX 포켓 유지)*
- **사용 도구**: 텍스트(키워드 배지·구성) + 이미지/모션(Game OS 오버레이 카드) + 영상/오디오(1.0x 캡처 + 디지털 SFX)
- **사용 목적**: 2초 안에 설명 문장 대신 2~4단어 배지와 화면 변화만으로 3-Domain 위험-보상 구조를 직관적으로 읽게 한다.
- **입력 프롬프트 원문 · [영상 생성]**:
  > Show pack racing transitions between HYDRO-SKIM (speed and water-cooled resupply) and WAVE-DIVE (dodge incoming locks) at strict 1.0x real speed with rivals clearly in frame and zero out-of-bounds warnings.
- **출력 결과 요약**: `8/8` 최하위 컷과 이탈 경고를 모두 제외하고, 경쟁 기체와 함께 물보라·잠수 전환이 또렷한 구간만 채택했다.
- **생성 결과 파일명**: `blueout_s02_domains_v1.mp4` (원본 트레일러 `00:26–00:28` 발췌)

### [씬 3] 차별점 — 무설치 iPhone QR 3D 자이로 조종
- **씬 번호**: 3
- **씬 길이**: 3.00초 (4.00–7.00초 / 원본 `00:52–00:55`)
- **목표 메시지**: 별도 앱 설치 없이 QR 하나로 스마트폰을 3D 자이로 조종기로 쓸 수 있다.
- **화면 구성**: 가로로 든 스마트폰의 기울임 조작과 큰 화면 기체 움직임이 동시에 보이는 클린 랜드스케이프 컷. 현장 마이크 소리는 제거(`-inf`)하고 게임 디지털 오디오를 유지. 하단 `PHONE = 3D GYRO (ZERO INSTALL)` 배지 표시.
- **내레이션**: "Scan one QR to steer with your phone's 3D gyro—zero install."
- **사용 도구**: 텍스트(문안·자막) + 영상(실사용 가로 자이로 컷 합성) + 오디오(ElevenLabs VO)
- **사용 목적**: 키보드/마우스만 보여주는 일반 웹게임과 달리, BLUEOUT의 가장 강한 차별점(무설치 폰 자이로)을 실제 동작으로 증명한다.
- **입력 프롬프트 원문 · [이미지 생성]**:
  > Clean comic-ink Game OS badge overlay on Soft Stone (#F3EFE6) and Deep Ink (#0C1220) with hard shadow: "PHONE = 3D GYRO (ZERO INSTALL)". Keep clear of bottom HUD buttons and avoid giant QR blur blobs.
- **출력 결과 요약**: 세로 안내 문구와 버튼 잘림 없이 가로 폰 버튼이 모두 보이게 크롭을 조정하고, 자막과 VO 타이밍을 맞췄다.
- **생성 결과 파일명**: `blueout_s03_gyro_v1.mp4` (원본 트레일러 `00:52–00:55` 발췌)

### [씬 4] 브랜드 엔딩 카드 & 행동 유도 CTA
- **씬 번호**: 4
- **씬 길이**: 3.00초 (7.00–10.00초 / 원본 `01:12–01:15`)
- **목표 메시지**: 게임 이름(`BLUEOUT`)과 접속 주소(`pvqgames.com`)를 기억하고 지금 바로 플레이하게 만든다.
- **화면 구성**: Soft Stone(`#F3EFE6`) · Deep Ink(`#0C1220`) Game OS 엔드 카드 위에 공식 `blueout-wordmark.png`, `pvq-logo.svg`, `pvqgames.com/?lang=en` 주소 및 `PLAY LIVE DEMO` 안내 표시.
- **내레이션**: "Play the live demo now at pvqgames.com."
- **사용 도구**: 이미지(공식 워드마크·엔드 카드 구성) + 오디오(ElevenLabs VO + 터빈/임팩트 엔딩 SFX)
- **사용 목적**: 마지막 3초를 브랜드와 URL·CTA에 온전히 배정해 기억 회상과 즉시 접속 전환을 유도한다.
- **입력 프롬프트 원문 · [이미지 생성]**:
  > Official BLUEOUT Game OS end card using blueout-wordmark.png and pvq-logo.svg on Soft Stone (#F3EFE6) and Deep Ink (#0C1220) framing with clean hard shadow, prominent URL "pvqgames.com/?lang=en", and crisp arcade-racing contrast. No extra clutter or watermark.
- **출력 결과 요약**: 7.00–10.00초 구간 내내 브랜드명, 워드마크, 접속 주소가 안정적으로 노출되도록 고정 배치했다.
- **생성 결과 파일명**: `blueout_s04_endcard_v1.png` · `광고_BLUEOUT.mp4` (7.00–10.00초)

## 프롬프트 수정 전후 기록

- **대상**: 기존 `11-4-1-2` 10초/21초 시안 대비 `BLUEOUT` 트레일러 편집본의 **씬 3 (폰 조작 구간)** 및 **전반적 영상 퀄리티 개선**
- **수정 전 (기존 `11-4-1-2` 초안)**:
  > "옮기기는 폰 조작 화면이랑 쟁반이 공 받는 게 같이 보이게" (Swift 코드 기반 단순 애니메이션 도형으로 표현)
  - **문제점**: 초기 도형 기반 애니메이션이라 실제 게임의 속도감·타격감·그래픽 완성도가 전달되지 않았고, 21초 시안에서는 폰 화면이 로고에 머물러 조작 피드백이 흐렸다.
- **수정 후 (`BLUEOUT` 트레일러 반영)**:
  > "Clean landscape horizontal phone steering & Wave-Dive footage (wider unclipped crop, all buttons visible, zero portrait Korean orientation prompt, zero giant QR blur blob), room mic muted (-inf), paired with crisp 1.0x real-speed gameplay and kinetic badge `PHONE = 3D GYRO (ZERO INSTALL)`."
  - **수정 후 결과와 이유**: 실제 Unity 6.3 WebGL2(60 FPS, 17.4 MiB) 플레이 영상과 가로 폰 자이로 컷을 조합해 제품 신뢰도와 시각적 완성도를 크게 높였다. 현장 잡음(마이크)을 제거하고 디지털 게임 오디오·짧은 VO 포켓을 분리해 소리가 선명해졌다.

## 사용 도구 목록과 파일명 규칙

| 구분 | 도구 | 용도 및 사용 조건 확인 |
|---|---|---|
| **텍스트 생성** | Gemini / Codex | 스토리보드 구조, 씬별 목표 메시지, 영어 VO 대본, 키네틱 배지 카피 작성 |
| **이미지 생성** | Game OS 브랜드 에셋 + ImageGen (기존 씬 배경 참고) | 공식 `blueout-wordmark.png`, `pvq-logo.svg`, 오버레이 배지·엔드 카드 구성 |
| **영상 생성/캡처** | Unity 6.3 WebGL2 `MediaRecorder` 1.0x 실제 캡처 + `ffmpeg` 통합 | 고화질 1080p30 실플레이 4구간 추출 및 10.00초 MP4 컷 편집 통합 (별도 유료 스톡 미사용) |
| **오디오 생성** | ElevenLabs (포함 크레딧) + Web Audio 디지털 SFX | 영어 간결 내레이션(VO) 생성 및 타격·추진음 믹싱 *(상업 이용 전 유료 플랜/라이선스 조건 확인 필요)* |

- **파일명 규칙**: `서비스명_씬번호_역할_버전.확장자` (예: `blueout_s03_gyro_v1.mp4`), 최종 제출본은 과제 규격에 맞춰 `스토리보드_BLUEOUT.pdf`, `광고_BLUEOUT.mp4`로 구분한다.
- **안전·윤리 점검**: 실존 인물·타사 상표를 생성 대상으로 사용하지 않았고, 직접 촬영한 불필요한 인물 얼굴이나 외부 유료 스톡은 넣지 않았다.

## 작업 기록 (작업 하나당 한 항목)

1. `2026-12-19 04:24 KST` — Unity Fellowship #44 최종 제출용 `BLUEOUT-Unity-Fellowship-2026-Trailer.mp4` (78.7초, 1080p30) 완성 및 YouTube 일부 공개 업로드 확인.
2. `2026-12-20 13:22 KST` — Codyssey 2-1 과제 규격(5~10초 이내 MP4, 스토리보드 PDF, 씬별 10개 필드, 수정 전후) 대조 점검.
3. `2026-12-20 13:33 KST` — 기존 `11-4-1-2` 도형 시안 대신 고화질 `BLUEOUT` 트레일러를 2-1 제출본으로 전환하기로 결정.
4. `2026-12-20 13:35 KST` — 78.7초 원본에서 핵심 4구간(훅 2초 + 3단 공간 2초 + QR 자이로 3초 + 브랜드 엔드카드 3초 = 10.00초)을 선정하고 제외 구간 기준을 문서화.
5. `2026-12-20 13:36 KST` — `스토리보드_BLUEOUT.md` 작성 및 `스토리보드_BLUEOUT.pdf` 변환.
6. `2026-12-20 14:35 KST` — 로컬 `ffmpeg`로 원본 트레일러에서 `광고_BLUEOUT.mp4`(10.00초, 300프레임, 1920×1080, 30fps, H.264/AAC, 7.14 MiB) 추출 완료.
