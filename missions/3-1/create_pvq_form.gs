/**
 * PVQ ZERO HORIZON 테스트 피드백용 Google Forms + 연결 Google Sheets 자동 생성 스크립트 (Codyssey 3-1)
 *
 * 사용법:
 * 1. https://script.google.com/ 에서 '새 프로젝트' 생성
 * 2. 기본 코드를 모두 지우고 이 파일 내용을 붙여 넣기
 * 3. 상단 '실행' 버튼 클릭 (최초 1회 권한 허용)
 * 4. 하단 '실행 로그'에 출력된 Form URL, Form 응답 URL, Sheet URL 확인
 */

function createPvqFeedbackFormAndSheet() {
  // 1. Google Form 생성 (개인정보 항목 없음)
  const form = FormApp.create('PVQ ZERO HORIZON 테스트 피드백 (Codyssey 3-1)');
  form.setDescription(
    'Codyssey 3-1 노코드 AI 자동화 테스트용 설문입니다. 실제 개인정보(이름·이메일·연락처)는 입력하지 마세요.'
  );
  form.setCollectEmail(false);

  // 질문 1: 테스트 ID
  form.addTextItem()
    .setTitle('테스트 ID')
    .setHelpText('예: tester_01 (실명·이메일 금지)')
    .setRequired(true);

  // 질문 2: 사용자 선택 유형
  const typeItem = form.addMultipleChoiceItem();
  typeItem.setTitle('피드백 유형')
    .setChoices([
      typeItem.createChoice('버그 제보'),
      typeItem.createChoice('밸런스 의견'),
      typeItem.createChoice('기능 제안'),
      typeItem.createChoice('응원·칭찬'),
    ])
    .setRequired(true);

  // 질문 3: 기기·환경
  const envItem = form.addMultipleChoiceItem();
  envItem.setTitle('기기·환경')
    .setChoices([
      envItem.createChoice('PC 브라우저'),
      envItem.createChoice('모바일 QR 조종'),
      envItem.createChoice('기타'),
    ])
    .setRequired(false);

  // 질문 4: 내용
  form.addParagraphTextItem()
    .setTitle('내용')
    .setHelpText('발생한 문제나 의견을 자유롭게 입력하세요.')
    .setRequired(true);

  // 2. 연결될 Google Sheets 생성
  const ss = SpreadsheetApp.create('PVQ_피드백_자동분류_3-1');
  form.setDestination(FormApp.DestinationType.SPREADSHEET, ss.getId());

  // 3. AI 분류 결과를 쌓을 '피드백_정리' 탭 추가
  const summarySheet = ss.insertSheet('피드백_정리');
  summarySheet.appendRow([
    '접수시각',
    '테스트ID',
    '사용자선택유형',
    '기기환경',
    '원문내용',
    'AI유형',
    'AI긴급도',
    'AI요약',
    '처리경로',
  ]);
  summarySheet.setFrozenRows(1);

  Logger.log('=== 생성 완료 ===');
  Logger.log('설문 응답용 URL: ' + form.getPublishedUrl());
  Logger.log('설문 편집용 URL: ' + form.getEditUrl());
  Logger.log('연결 Google Sheets URL: ' + ss.getUrl());
  Logger.log('Google Sheets ID: ' + ss.getId());
}
