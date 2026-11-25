# pvqgames.com 모션 그래픽 21초 시안

첫 2.8초에 로고의 주황빛이 세로로 퍼지며 폰과 모니터를 연결한다. 기울이기, 옮기기, 겨누기의 세 동작을 차례로 보여준 뒤 로고와 `지금 바로 접속하세요`, `pvqgames.com`으로 끝난다. 사용자는 앞선 시안에서 폰을 옮겨 쟁반으로 공을 받는 동작이 잘 보인다고 확인했다.

| 시간 | 장면 |
| --- | --- |
| 0–2.8초 | 로고와 기기 연결 |
| 2.8–7.8초 | 가로 폰을 기울이면 기체가 함께 기운다. |
| 7.8–12.8초 | 가로 폰을 옆으로 옮기면 쟁반이 움직여 공을 받는다. |
| 12.8–17.8초 | 세로 폰의 방향을 돌리면 조준점이 사과에서 옆의 오렌지로 이동한다. 과일에 조준점이 멈춘 상태를 약 0.7초 보여준다. 폰을 짧게 위로 들면 한 발이 나가고 오렌지 명중과 `+1`이 표시된다. |
| 17.8–21.0초 | 로고 애니메이션과 접속 안내 |

겨누기의 세로 파지, 폰 방향에 따른 조준, 위로 짧게 들어 한 발 쏘는 동작은 Pocket Arcade의 [핸드건 조작 설계](/Users/sunho/Desktop/pocket-arcade/docs/games/handgun/README.md)를 참고했다.

## 구도와 스타일 작업

- 세 조작 컷에 모니터 외곽 900×522, 화면 864×486(16:9), 좌측 동작명 위치를 공통 적용했다. 장면별로 폰의 가로·세로 방향과 움직임을 조정했다. [IBM Carbon 2x Grid](https://www.carbondesignsystem.com/building-blocks/foundations/2x-grid/guidelines)
- 모니터 프레임, 폰, 조작명처럼 여러 컷에 걸쳐 재사용하는 요소는 한 레이아웃에 두면 전체 위치를 한꺼번에 조정할 수 있다. Motion Canvas는 장면을 노드 계층으로 관리할 수 있는 MIT 오픈소스 후보다. 이번 시안은 기존 Swift 렌더러와 이징을 사용했다. [Motion Canvas](https://github.com/motion-canvas/motion-canvas)
- 이미지 생성으로 해안 배경, 과일처럼 교체할 수 있는 재료를 따로 만들 수 있다. 배경은 모니터 화면 안에 잘라 넣고, 과일은 개별 투명 PNG로 배치해 기존 위치와 명중 타이밍을 제어한다. 로고, 폰, 조준점, 자막은 코드 레이어에서 관리한다. 이번 시안의 그림은 코드로 그렸다. [Adobe의 스틸 이미지 및 레이어 가이드](https://helpx.adobe.com/after-effects/desktop/import-files/import-still-images/preparing-importing-still-images.html)

## 산출물과 확인

- [21초 MP4](/Users/sunho/.codex/visualizations/2026/11/08/01a1b9d6-c9d2-7713-ab41-734abf4a62de/pvq-opener-v3/full-flow-v4-aim/pvq-full-21s-v1.mp4) · [주요 프레임](/Users/sunho/.codex/visualizations/2026/11/08/01a1b9d6-c9d2-7713-ab41-734abf4a62de/pvq-opener-v3/full-flow-v4-aim/pvq-full-21s-v1-contact.png)
- 영상 파일에서 1920×1080, 30fps, 21초, 오디오 트랙 1개를 확인했다. 주요 프레임에서 조준 전, 옆 과일에 정지, 명중, 접속 안내를 확인했다. 효과음은 시안용이며 내레이션은 없다.
