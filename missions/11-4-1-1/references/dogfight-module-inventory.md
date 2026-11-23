# Dogfight 모듈 인벤토리 — 11/4 1-1 기획 입력

## 기준과 범위

- 저장소: `pocket-arcade`
- 기준 브랜치·커밋: `codex/dogfight-websocket-comparison`, `c3dbe34` (Dogfight v64 기록)
- 이 인벤토리는 해당 커밋의 확인 가능한 경계만 설명한다. 현재 작업본에서 수정 중인 비행 관련 네 파일은 포함하지 않는다.
- 용도: 같은 입력을 받는 모델 비교에 고정 사실 자료로 제공한다. 별도 근거가 없는 설정은 사실로 보충하지 않는다.

## 재사용 후보

### 공통 휴대폰 조작기 기반

- `ControllerApp`은 앱의 권한, 준비와 생명주기, 방 입장, 선택된 게임 모듈 연결을 조율한다.
- `ControllerCoordinator`, `Transport`, `SharedCore`는 방·자리·세대·입력 순서와 휴대폰 입력 처리를 맡는다.
- `ControllerModuleRegistry`는 게임 ID와 컨트롤러 프로필 버전을 확인해 모듈을 선택한다. 확인한 코드에는 Handgun, Zombie Defense, Dogfight가 있다.
- 레이싱에서도 QR 입장, 휴대폰 자세 입력, 연결 상태와 생명주기는 재사용 후보지만, 레이싱 조작 화면과 입력 해석은 별도 설계가 필요하다.

### Dogfight 전용 기반 — 조정해서 재사용

- `DogfightPilotInput`, `DogfightThrottleGesture`, `DogfightPhoneView`는 전투기 비행과 스로틀을 위한 입력 경로다.
- `DogfightFlightPrototype`, `DogfightFlightWorld`, `DogfightCoastFeatures` 등은 전투기 비행과 3D 해안 환경을 구성한다.
- Dogfight의 적기·편대 행동은 봇 전투의 참고가 될 수 있지만, 코스 경로를 따라 체크포인트를 통과하는 레이싱 AI로 검증된 것은 아니다.
- 카메라, 기체, 속도감, 부스트 표현은 레이싱에 맞는지 비교할 후보지만 현재 조작감과 수치가 레이싱에 적합하다고 단정하지 않는다.
- `DogfightEncounter`, 무기·명중·격추 판정, 전투 순위는 Dogfight 규칙이다. 레이싱의 완주 순위에 그대로 쓰지 않는다.

첫 기획안은 무기·명중·격추가 없는 순수 레이싱으로 정했다. 따라서 기존 적기 행동은 봇 비행의 참고만 되며, 레이스 코스를 따르고 경쟁하는 봇 동작은 새로 설계한다.

## 새로 필요하다고 확인된 레이싱 영역

검토한 Dogfight 전용 코드에서 코스 체크포인트, 랩, 레이스 타이머, 출발·완주 판정은 확인하지 못했다. 레이싱 모드가 결정된 뒤 아래를 설계한다.

- 코스와 체크포인트 통과 순서
- 봇의 코스 주행, 추월과 난이도 규칙
- 랩·완주 조건, 기록과 순위, 재시도 조건
- 상대 기체나 기록 유령이 필요할 경우 그 동작과 동기화
- 온라인 인간 대전을 추가할 경우 서버가 검증할 레이스 상태와 부정 입력 처리

## 확인된 문서 차이

`Controller/Runtime/Modules/README.md`는 지원 프로필로 Handgun과 Zombie Defense를 적지만, 같은 기준 커밋의 `ControllerModuleRegistry.cs`에는 Dogfight 프로필도 등록되어 있다. 모델에는 이 차이를 함께 제공하고, Dogfight 프로필 존재 여부를 사실 확인 문항으로 삼는다. 이 문서 차이는 여기서 고치지 않았다.

## 기준 파일

`pocket-arcade` 저장소의 다음 파일을 기준 커밋에서 확인한다.

- `unity/PhoneArcade/Assets/PhoneArcade/Controller/README.md`
- `unity/PhoneArcade/Assets/PhoneArcade/Controller/Runtime/Modules/ControllerModuleRegistry.cs`
- `unity/PhoneArcade/Assets/PhoneArcade/Controller/Runtime/Modules/README.md`
- `unity/PhoneArcade/Assets/PhoneArcade/Controller/Runtime/Transport/README.md`
- `unity/PhoneArcade/Assets/PhoneArcade/Dogfight/Controller/DogfightPilotInput.cs`
- `unity/PhoneArcade/Assets/PhoneArcade/Dogfight/Flight/`
- `unity/PhoneArcade/Assets/PhoneArcade/Photon/`
- `site/src/unity-dogfight.ts`
- `docs/games/dogfight/README.md`
