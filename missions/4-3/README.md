# Codyssey 4-3 (세미나 C) · AI 기반 소셜 미디어 콘텐츠 자동 생성

> PVQ **ZERO HORIZON** (`pvqgames.com`)의 매일 쌓이는 `devlog/*.md`를 원천 입력으로 삼아, 실제 유입 채널(**X · LinkedIn · YouTube**)용 콘텐츠 초안과 AI 대표 이미지를 자동 생성하고 Google Sheets에 기록하는 파이프라인입니다.

## 협업 도구 링크 및 사용 도구

- **협업 도구(Google Sheets) 보기 링크**: [PVQ_ZERO_HORIZON_소셜콘텐츠_자동생성_4-3](https://docs.google.com/spreadsheets/d/1aUW7Tt65Ay-ohrLLv4kO_QNW9hOkjOLjZNTKsncoplM/edit) *(비공개 개인 폴더인 `second_brain`과 분리된 전용 시트 — 공유 설정을 "링크가 있는 모든 사용자: 뷰어"로 켠 뒤 최종 확인)*
- **자동화 도구**: GitHub Actions (`workflow_dispatch` + `devlog/*.md` push 트리거), Python 3.11
- **생성형 AI / 이미지**: Gemini API (`gemini-2.5-flash`), Imagen API (`imagen-3.0-generate-002`) — Google AI Ultra 플랜 포함 월 \$100 Google Cloud 크레딧 활용 가능
- **기획·검증 보조**: NotebookLM (누적 `devlog` 수치 팩트체크 및 YouTube 소재 발굴)
- **결과물 아카이브**: GitHub 저장소 (`결과물/`) + 전용 Google Sheets (Google Sheets API v4)

## 폴더 구조

```text
4-3/
├── README.md
├── 워크플로우설명.md              # 산출물 1: 단계별 역할·설계 의도
├── 워크플로우구조.png             # 산출물 1: 파이프라인 구조 다이어그램
├── 프롬프트템플릿.md              # 산출물 3: 공통/톤/플랫폼 프롬프트 + 초안→수정→최종 기록
├── 코랩세션리포트.md              # 코랩 세션 리포트 (2장·3-1 표 사전 과제 작성 완료)
├── .github/workflows/
│   └── pvq_social_pipeline.yml    # GitHub Actions 트리거 정의
├── pipeline/
│   └── generate_social.py         # 콘텐츠 생성·검증·Google Sheets 저장 스크립트
└── 결과물/
    ├── X_트위터.md                # 산출물 2: X A/B 초안 + 가중 글자 수 검증
    ├── LinkedIn.md                # 산출물 2: LinkedIn A/B 장문(500자+·소제목)
    ├── YouTube.md                 # 산출물 2: YouTube Shorts/개발로그 패키지
    ├── AB테스트_비교.md           # 보너스 1: 친근한 인디 개발자 vs 전문가 톤 비교
    └── 대표이미지.png             # 산출물 2: AI 생성 16:9 부산 GP 키아트
```

## 실행 방법

### 1. 로컬 드라이런 (API 키 없이 입력·경로 확인)
```bash
python3 pipeline/generate_social.py \
  --source /절대경로/pvq/devlog/2026-12-16.md \
  --tone both \
  --dry-run
```

### 2. GitHub Actions 자동 실행 (Secrets 필요)
저장소 `Settings → Secrets and variables → Actions`에 아래 값을 등록합니다. (코드나 커밋에 절대 직접 적지 않습니다.)
- `GEMINI_API_KEY`: Gemini / Imagen API 키
- `GOOGLE_SHEET_ID`: 보기 권한 공유용 전용 Google Sheets ID
- `GOOGLE_SERVICE_ACCOUNT_JSON`: 해당 시트에 편집 권한을 가진 서비스 계정 JSON

## 제출 전 확인 체크리스트

- [x] 워크플로우 구조 다이어그램(`워크플로우구조.png`) 및 설명(`워크플로우설명.md`) 작성
- [x] GitHub Actions YAML 및 Python 실행 스크립트 구현
- [x] 3개 플랫폼(X · LinkedIn · YouTube) 콘텐츠 결과물 생성 (`pvq/devlog/2026-12-16.md` 기반)
- [x] AI 대표 이미지(`대표이미지.png`) 생성
- [x] 프롬프트 템플릿 및 수정 과정 기록(`프롬프트템플릿.md`) 작성
- [x] 보너스 1 A/B 테스트 비교 분석(`결과물/AB테스트_비교.md`) 작성
- [x] 코랩 세션 리포트 사전 과제(2장, 3-1 표) 작성
- [x] 전용 Google Sheets 생성, 보기 링크 삽입 및 `결과물/협업도구페이지.png` 캡처 추가
- [ ] GitHub Secrets 연동 실실행 (`GEMINI_API_KEY`, `GOOGLE_SHEET_ID`, `GOOGLE_SERVICE_ACCOUNT_JSON` — 현재 드라이런·초안·시트 구성 완료)
- [ ] GitHub 웹 저장소 업로드(키·토큰·이메일 노출 여부 최종 점검)
- [ ] 코랩 세션 진행 후 `코랩세션리포트.md` 3-2~6장 완성 및 제출
