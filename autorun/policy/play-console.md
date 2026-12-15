# AutoRun (오토런) · Google Play 신고서

> **빌드별 적용 범위** 아래 결제·데이터 응답은 2026년 12월 13일 신고서에 해시를 기재한 후원 미포함 후보에 한합니다. 현재 개발판에는 Google Play 일회성 후원이 있습니다. 후원 포함 버전 제출 시에는 결제 기능을 표시하고 상품·주문 조회와 구매 토큰 처리, 데이터 보안, 네트워크 권한 및 연령별 구매 보호 조치를 실제 활성 버전과 다시 대조하세요. [이용약관](https://feboriq.github.io/document/autorun/policy/terms/)

검토 기준은 2026년 12월 13일의 `com.feboriq.autorun` 0.1.0 (1)입니다. 제출 후보 AAB의 SHA-256은 `b03ddb36bbc00a9c66b6629132d951b16a7a2a495d77fb4c9075b2429281f1cc`입니다.

[상세 설문 답변 및 근거](declarations.md) · [한국어 방침](privacy-policy.ko.md)

**개인정보처리방침 URL**

https://feboriq.github.io/document/autorun/policy/

**이용약관 URL**

https://feboriq.github.io/document/autorun/policy/terms/

## 앱 콘텐츠

| 항목 | 후원 미포함 후보의 입력안 |
| --- | --- |
| 개인정보처리방침 | 위 한국어·영어 공개 주소를 입력합니다. [영문 원문](privacy-policy.md)도 확인합니다. |
| 앱 액세스 | 모든 기능에 계정이나 유료 자격 없이 접근 가능. 블루투스 조건은 페어링된 기기와 연결 권한이 필요합니다. |
| 데이터 보안 | 필수 사용자 데이터 유형을 수집하거나 공유하나요? **아니요**. 아래 정보는 기기 안에서만 처리합니다. |
| 계정 생성 및 삭제 | 계정 생성 기능 없음. 계정 삭제 URL은 해당 없음. 전체 삭제는 Android 앱 정보에서 저장공간을 지우거나 앱을 제거합니다. |
| 광고 및 광고 ID | 광고 없음. 광고 ID 사용 안 함. |
| 금융 기능 | 제공하는 금융 기능 없음. |
| 건강 앱 | 건강·의료 기능 없음. |
| 정부 앱 · 뉴스 및 잡지 | 두 항목 모두 해당 없음. |
| 결제 및 상호작용 | 인앱 구매, 확률형 상품, 도박, 채팅, 공개 게시물, 위치 공유 없음. |
| 대상 연령 및 콘텐츠 | 13~15세, 16~17세, 만 18세 이상 선택. |

## 심사자 확인 경로

1. 앱 검색에서 기기에 설치된 실행 가능한 앱을 선택하고 충전 조건을 켭니다. 충전기를 연결해 3초 이상 유지합니다.
2. 블루투스 조건은 Android 설정에서 먼저 기기를 페어링합니다. AutoRun에서 주변 기기 권한을 허용하고 해당 기기를 선택한 뒤 다시 연결합니다.
3. 부팅 조건은 재부팅 후 처음 잠금을 해제해 확인합니다. 첫 실행 지연과 재실행 제한을 확인합니다. Android 절전 및 백그라운드 제한에 따라 요청이 지연되거나 화면이 열리지 않을 수 있습니다.

## 데이터 보안과 권한 사용 사유

| 접근 항목 | 심사 설명 |
| --- | --- |
| 앱 목록 | MAIN 및 LAUNCHER 조건에 맞는 앱을 검색하고 선택합니다. 선택한 패키지명과 서명 인증서 지문을 보관해 실행 전 대조합니다. QUERY_ALL_PACKAGES는 선언하지 않습니다. |
| BLUETOOTH_CONNECT | Android 12 이상에서 페어링된 기기 이름과 주소를 읽고 백그라운드 연결 이벤트를 선택한 규칙과 대조합니다. Android 11 이하는 BLUETOOTH를 사용합니다. |
| 기기 식별값 | 설치별 난수와 주소를 SHA-256으로 처리한 값을 설정에 저장합니다. 선택 앱에 기기 정보나 규칙을 전달하지 않습니다. |
| RECEIVE_BOOT_COMPLETED · 충전 | 부팅 완료 신호와 충전 상태를 확인합니다. 중복 실행 방지를 위해 부팅 횟수와 요청 시점을 로컬에 저장합니다. |

**접근 전 고지와 동의**

[화면 문구와 철회 방법](consent.md)을 확인합니다. 처음에 ‘동의하고 시작’을 눌러야 앱 목록을 읽습니다. 블루투스는 별도로 ‘동의하고 계속’을 누른 뒤 필요한 시스템 권한을 요청합니다. 앱 설정에서 동의를 철회해도 규칙은 보존됩니다.

IARC 콘텐츠 등급 설문은 **도구 앱**의 실제 기능으로 답합니다. 자체 게임, 웹 브라우저, 소셜 피드 기능은 없습니다.

## 제출 직전 확인

- [ ] [판매자 상태](../../common/trader-status.md)를 확인합니다. 판매자 앱에는 [이용약관](https://feboriq.github.io/document/autorun/policy/terms/)의 주소를 등록합니다. 개인정보처리방침 주소와 구분합니다.
- [ ] 업로드 파일의 SHA-256을 위 값과 대조하고 이미 사용한 버전 코드는 재사용하지 않습니다.

- [ ] 모든 활성 트랙의 앱과 SDK가 위 응답과 일치하는지 확인합니다. 전송이 추가되면 데이터 유형, 목적, 공유 대상과 암호화 응답을 다시 작성합니다.
- [ ] 로그인·지역 제한 없이 열리는 읽기 전용 HTML 페이지를 앱 내부와 Play Console 양쪽에서 확인합니다. 지원 이메일은 kjuns1@naver.com입니다.
- [ ] 지정한 대상 연령과 실제 사용성을 대조하고 IARC 설문 결과와 콘솔의 추가 선언 요청을 확인합니다.

[앱 콘텐츠](https://support.google.com/googleplay/android-developer/answer/9859455?hl=ko) · [사용자 데이터](https://support.google.com/googleplay/android-developer/answer/10144311?hl=ko) · [데이터 보안](https://support.google.com/googleplay/android-developer/answer/10787469?hl=ko) · [금융](https://support.google.com/googleplay/android-developer/answer/13849271?hl=ko) · [건강](https://support.google.com/googleplay/android-developer/answer/14738291?hl=ko)
