# 미션 3-1 · 코딩 없이 내 일을 대신해 주는 AI Agent 만들기

PVQ ZERO HORIZON(`pvqgames.com`) 플레이어 문의·버그 제보(가상 샘플 데이터)를 자동 분류해 Google Sheets에 정리하고 긴급 건만 Gmail로 알리는 노코드 자동화 미션 결과물입니다.

## 한눈에 보기 (팀원·심사용)

- **[심사발표_가이드.html](./심사발표_가이드.html)** — 심사 기준 체크리스트, 증거 캡처, 비교 표, 프롬프트, 코드 시도를 한 페이지에서 읽으며 설명할 수 있는 HTML 페이지

## 필수 산출물 3종

1. **[비교분석보고서.md](./비교분석보고서.md)** *(프로젝트 1)* — Make vs n8n Cloud 동일 워크플로우 구현 및 7개 항목 비교
2. **[설계문서.md](./설계문서.md)** *(프로젝트 2)* — n8n Cloud 기반 자유 주제 자동화 설계, 실행 결과 캡처, 작업 기록, `[자동화]` 프롬프트 3건
3. **[한계기록서.md](./한계기록서.md)** *(산출물 3)* — 노코드 한계 3건 및 `JSON 파싱 및 데이터 정리` Code 노드 JS 코드 시도 기록(4단계 구분)

## 보조 파일 및 증빙

- [`샘플데이터_및_폼질문지.md`](./샘플데이터_및_폼질문지.md) — 개인정보 없는 Google Forms 질문 구성 및 가상 샘플 5건
- [`create_pvq_form.gs`](./create_pvq_form.gs) — Google Forms·연결 시트 생성용 Apps Script
- [`n8n_workflow_pvq_3-1.json`](./n8n_workflow_pvq_3-1.json) — n8n Cloud 워크플로우 정의 파일(인증 키 미포함)
- [`evidence/`](./evidence/) — 마스킹·정리 완료된 스크린샷 6장 (`make_workflow_result.png`, `n8n_workflow.png`, `auto_run_history.png`, `ai_output_passed.png`, `branch_high_gmail.png`, `branch_normal_sheet.png`)

## 보안 점검

- API 키, 토큰, 비밀번호, 개인 이메일 주소 노출 없음
- Gmail 긴급 알림 캡처(`evidence/branch_high_gmail.png`)의 발신자 이름·이메일 주소 마스킹 완료
- 실제 사용자 개인정보·업무 데이터 미사용(가상 샘플 데이터만 사용)
