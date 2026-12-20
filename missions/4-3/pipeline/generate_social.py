#!/usr/bin/env python3
"""
PVQ ZERO HORIZON — 멀티채널 소셜 콘텐츠 자동 생성 스크립트 (Codyssey 4-3)

기능:
- PVQ 개발로그(.md) 또는 수동 주제 문자열을 입력받아
  X(트위터), LinkedIn, YouTube(Shorts/영상 패키지) 초안을 생성합니다.
- A/B 테스트 모드(A: 친근한 인디 개발자 톤, B: 수치·엔지니어링 전문가 톤, both)를 지원합니다.
- API 키/토큰/계정 정보는 코드에 넣지 않고 환경 변수(GitHub Secrets)에서만 읽습니다.
- GOOGLE_SHEET_ID와 GOOGLE_SERVICE_ACCOUNT_JSON이 설정된 경우 Google Sheets에 행을 자동 추가합니다.
- GEMINI_API_KEY가 없는 로컬 테스트 환경에서는 --dry-run 모드로 검증 규칙만 점검합니다.
"""

from __future__ import annotations

import argparse
import base64
import datetime as dt
import json
import os
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

GEMINI_MODEL = os.environ.get("GEMINI_MODEL", "gemini-2.5-flash")
IMAGEN_MODEL = os.environ.get("IMAGEN_MODEL", "imagen-3.0-generate-002")

SYSTEM_BASE = """너는 3D 전투기 레이싱 게임 'ZERO HORIZON (pvqgames.com)'의 공식 콘텐츠 에디터다.
원문에 없는 수치, 기능, 배포 상태를 절대 지어내지 마라.
미확인 항목(예: 실제 iPhone 두 대 다른 회선 테스트 등)이 있으면 확정된 사실처럼 쓰지 마라.
금지: 과장된 광고 문구, 허위 성과, 타인 저작물 인용, 내부 이메일/키/토큰 노출."""

TONE_PROFILES = {
    "A": {
        "name": "친근한 인디 개발자 (Build in Public)",
        "instruction": (
            "1인/소규모 게임 개발자가 작업실 밖으로 과정을 솔직하게 공유하는 톤으로 써라. "
            "자연스러운 구어체와 짧은 문장 리듬을 쓰되 가벼운 남발(과도한 이모지)은 피해라."
        ),
    },
    "B": {
        "name": "수치·엔지니어링 전문가 (Technical Breakdown)",
        "instruction": (
            "게임 설계 의사결정과 검증 데이터를 또렷하게 짚어 주는 전문가 톤으로 써라. "
            "핵심 수치, 비교 결과, 남은 검증 과제를 명확히 분리해 신뢰감을 높여라."
        ),
    },
}

PLATFORM_SPECS = {
    "X": {
        "filename": "X_트위터.md",
        "max_weighted": 280,
        "prompt": (
            "X(트위터)용 게시물 1개를 작성하라.\n"
            "- 반드시 가중 글자 수 280자(한글 1자=2, 영문/숫자/공백=1 기준) 이내로 맞춰라.\n"
            "- 첫 문장에 가장 흥미로운 변화나 수치를 훅으로 넣어라.\n"
            "- 해시태그는 2~3개만 깔끔하게 붙여라 (#ZEROHORIZON 포함)."
        ),
    },
    "LinkedIn": {
        "filename": "LinkedIn.md",
        "min_chars": 500,
        "prompt": (
            "LinkedIn용 장문 인사이트 포스트 1개를 작성하라.\n"
            "- 반드시 공백 포함 500자 이상으로 작성하라.\n"
            "- 2~3개의 소제목(###)으로 구조를 나눠 가독성을 높여라.\n"
            "- 단순히 업데이트 나열이 아니라 '왜 이런 선택을 했는지'와 '무엇이 아직 미확인인지'를 담아라.\n"
            "- 마지막 줄에 독자가 답하기 쉬운 질문 1개를 붙여라."
        ),
    },
    "YouTube": {
        "filename": "YouTube.md",
        "prompt": (
            "YouTube Shorts / 개발로그 영상 패키지를 작성하라.\n"
            "- 제목 후보 2개 (40자 이내)\n"
            "- 오프닝 3초 훅 대사 1문장\n"
            "- 30~45초 분량의 핵심 스크립트 (구간별 시간 표기)\n"
            "- 영상 설명란 초안 (pvqgames.com 링크 포함) + 해시태그 5개 내외"
        ),
    },
}


def x_weighted_length(text: str) -> int:
    """Approximate X weighted character count (CJK=2, ASCII=1)."""
    total = 0
    for ch in text:
        total += 2 if ord(ch) > 0x07FF else 1
    return total


def call_gemini_text(api_key: str, prompt: str) -> str:
    url = (
        f"https://generativelanguage.googleapis.com/v1beta/models/"
        f"{GEMINI_MODEL}:generateContent?key={api_key}"
    )
    payload = {
        "system_instruction": {"parts": [{"text": SYSTEM_BASE}]},
        "contents": [{"role": "user", "parts": [{"text": prompt}]}],
        "generationConfig": {"temperature": 0.65},
    }
    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=60) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    return data["candidates"][0]["content"]["parts"][0]["text"].strip()


def call_imagen(api_key: str, prompt: str, out_path: Path) -> None:
    url = (
        f"https://generativelanguage.googleapis.com/v1beta/models/"
        f"{IMAGEN_MODEL}:predict?key={api_key}"
    )
    payload = {
        "instances": [{"prompt": prompt}],
        "parameters": {"sampleCount": 1, "aspectRatio": "16:9"},
    }
    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=90) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    b64 = data["predictions"][0]["bytesBase64Encoded"]
    out_path.write_bytes(base64.b64decode(b64))


def validate_output(platform: str, text: str) -> tuple[bool, str]:
    clean = re.sub(r"\s+", " ", text).strip()
    if platform == "X":
        wlen = x_weighted_length(clean)
        ok = wlen <= PLATFORM_SPECS["X"]["max_weighted"]
        return ok, f"X weighted={wlen}/280"
    if platform == "LinkedIn":
        clen = len(text.strip())
        has_sub = "###" in text or "##" in text
        ok = clen >= PLATFORM_SPECS["LinkedIn"]["min_chars"] and has_sub
        return ok, f"LinkedIn chars={clen}, has_subheadings={has_sub}"
    if platform == "YouTube":
        ok = ("제목" in text) and ("설명" in text) and ("#" in text)
        return ok, f"YouTube chars={len(text.strip())}, structured={ok}"
    return True, f"chars={len(text.strip())}"


def append_to_google_sheet(rows: list[list[str]]) -> None:
    sheet_id = os.environ.get("GOOGLE_SHEET_ID", "").strip()
    sa_json = os.environ.get("GOOGLE_SERVICE_ACCOUNT_JSON", "").strip()
    if not sheet_id or not sa_json:
        print("[INFO] Google Sheets env vars not set; skipping sheet append.")
        return

    from google.oauth2 import service_account
    from googleapiclient.discovery import build

    info = json.loads(sa_json)
    creds = service_account.Credentials.from_service_account_info(
        info, scopes=["https://www.googleapis.com/auth/spreadsheets"]
    )
    service = build("sheets", "v4", credentials=creds)
    body = {"values": rows}
    service.spreadsheets().values().append(
        spreadsheetId=sheet_id,
        range="A:G",
        valueInputOption="USER_ENTERED",
        body=body,
    ).execute()
    print(f"[INFO] Appended {len(rows)} row(s) to Google Sheet.")


def load_source(source_path: str, manual_topic: str) -> tuple[str, str]:
    if manual_topic.strip():
        return "manual_topic", manual_topic.strip()
    p = Path(source_path)
    if not p.exists():
        raise FileNotFoundError(f"Source file not found: {p}")
    return str(p), p.read_text(encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description="PVQ multi-channel content generator")
    parser.add_argument("--source", default="devlog/2026-12-16.md")
    parser.add_argument("--topic", default="")
    parser.add_argument("--tone", choices=["A", "B", "both"], default="both")
    parser.add_argument("--output-dir", default="결과물")
    parser.add_argument("--generate-image", action="store_true")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    out_dir = Path(args.output_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    source_label, source_text = load_source(args.source, args.topic)
    api_key = os.environ.get("GEMINI_API_KEY", "").strip()
    tones = ["A", "B"] if args.tone == "both" else [args.tone]
    now = dt.datetime.now(dt.timezone(dt.timedelta(hours=9))).strftime("%Y-%m-%d %H:%M KST")

    if args.dry_run or not api_key:
        print(f"[DRY-RUN] Source: {source_label} ({len(source_text)} chars)")
        print(f"[DRY-RUN] Tones: {tones}, Output dir: {out_dir}")
        if not api_key:
            print("[WARN] GEMINI_API_KEY is missing. Set it via GitHub Secrets or env var.")
        return 0

    sheet_rows: list[list[str]] = []

    for platform, spec in PLATFORM_SPECS.items():
        sections = [
            f"# {platform} 콘텐츠 초안 ({source_label})",
            f"\n> 생성 시각: {now} · 모델: `{GEMINI_MODEL}`\n",
        ]
        for t in tones:
            profile = TONE_PROFILES[t]
            prompt = (
                f"[톤앤매너: Version {t} — {profile['name']}]\n"
                f"{profile['instruction']}\n\n"
                f"[플랫폼 조건]\n{spec['prompt']}\n\n"
                f"[원천 자료]\n{source_text}"
            )
            generated = call_gemini_text(api_key, prompt)
            ok, report = validate_output(platform, generated)
            status = "PASS" if ok else "REVIEW"
            sections.append(f"## Version {t} · {profile['name']} (`{status}` · {report})\n")
            sections.append(generated + "\n")
            sheet_rows.append([now, source_label, platform, f"Version {t}", status, report, generated])

        target = out_dir / spec["filename"]
        target.write_text("\n".join(sections), encoding="utf-8")
        print(f"[OK] Wrote {target}")

    if args.generate_image:
        img_prompt = (
            "Cinematic game key art for a futuristic 3D fighter jet racing game set at Busan harbour "
            "at twilight. Sleek white and cobalt jet banking low above a flooded elevated highway "
            "between bridge piers, glowing cyan dashed surface guide lines, no text, no logos."
        )
        img_out = out_dir / "대표이미지.png"
        try:
            call_imagen(api_key, img_prompt, img_out)
            print(f"[OK] Generated {img_out}")
        except urllib.error.HTTPError as e:
            print(f"[WARN] Image generation failed ({e.code}); check Imagen API access/quota.")

    append_to_google_sheet(sheet_rows)
    return 0


if __name__ == "__main__":
    sys.exit(main())
