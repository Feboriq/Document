# AutoRun · Play Console 상세 설문 답변

> **후원 포함 제출 후보** 설정 화면 진입과 복귀 시 Google Play 상품과 미완료 주문을 조회합니다. 사용자가 선택한 일회성 구매만 결제하며 승인된 주문의 구매 토큰은 소비 처리에 사용합니다. 후원에 따른 혜택은 없습니다. [이용약관](https://feboriq.github.io/document/autorun/policy/terms/)

`com.feboriq.autorun` · [기본 신고서와 빌드 식별값](play-console.md) · [개인정보처리방침](privacy-policy.ko.md)

2026년 12월 20일 기준 제출용 빌드에 대한 입력안입니다. 실제 콘솔에서 앞선 응답으로 생략되는 후속 문항은 건너뜁니다. 새 기능이나 다른 활성 버전이 있으면 해당 동작까지 합쳐 답합니다.

## 대상 연령과 가족 정책

**선택** — 13~15세, 16~17세, 만 18세 이상.

만 12세 이하 세 구간은 선택하지 않습니다. 성인 전용 제한은 사용하지 않습니다. 기기 자동화 도구로서 미취학 아동을 겨냥한 캐릭터나 놀이를 제공하지 않습니다. 국가에 따라 13~17세도 아동에 해당할 수 있으므로 배포 지역 기준으로 가족 정책을 확인합니다. 아동 대상 광고나 소셜 기능은 없습니다.

**접근 전 고지와 동의**

[화면 문구와 철회 방법](consent.md)을 확인합니다. 처음에 ‘동의하고 시작’을 눌러야 앱 목록을 읽습니다. 블루투스는 별도로 ‘동의하고 계속’을 누른 뒤 필요한 시스템 권한을 요청합니다. 앱 설정에서 동의를 철회해도 규칙은 보존됩니다.

## 앱 액세스

회원가입, 로그인, 유료 자격, 일회용 코드 또는 특정 지역 제한 없음. 블루투스 조건은 실제 주변 기기와 페어링이 필요합니다. 추가 장비 등으로 제한되는 기능을 묻는 경우 이 조건과 아래 절차를 제공합니다.

**심사용 영문 설명**

> No account or subscription is required. Review the app list disclosure and tap “동의하고 시작” to proceed. Select a launchable app, enable charging, tap “저장” (Save) and connect a charger for at least three seconds. For Bluetooth, pair a device in Android first, enable the Bluetooth condition, review the disclosure, tap “동의하고 계속”, grant Nearby devices access if prompted, select the device, tap “저장” and reconnect it. To test startup, enable the boot rule, tap “저장”, restart and unlock the device. Check launch delay and cooldown settings. Android background restrictions can prevent the selected app from opening.

## 데이터 보안

후원 처리와 SDK 진단은 모든 활성 빌드를 대조해 신고합니다. 기기 내 처리 항목을 아래처럼 구분했습니다. 앱 밖에서 사용자가 별도로 보내는 지원 이메일은 앱의 자동 전송에 포함하지 않습니다.

| 데이터 유형 | 기기 내 처리 및 판단 근거 | 수집 / 공유 |
| --- | --- | --- |
| 위치 | 정확한 위치와 대략적 위치 모두 사용하지 않음 | 없음 / 없음 |
| 개인 정보 | 이름, 이메일, 계정 ID를 요구하지 않음 | 없음 / 없음 |
| 금융 정보 | 카드 정보는 Google Play에서 직접 처리. 앱은 구매 상태를 조회하고 승인된 토큰을 소비 | 구매 내역 및 서비스 제공자 예외 확인 |
| 건강 및 피트니스 | 건강 정보와 운동 기록 처리 없음 | 없음 / 없음 |
| 메시지 | 이메일·문자·채팅을 읽지 않음 | 없음 / 없음 |
| 사진 및 동영상 | 미디어 보관함 접근 없음 | 없음 / 없음 |
| 오디오 파일 | 페어링 여부만으로 오디오를 녹음하거나 읽지 않음 | 없음 / 없음 |
| 파일 및 문서 | 사용자 문서 접근 없음. 앱 전용 저장공간 사용 | 없음 / 없음 |
| 캘린더 | 일정 접근 없음 | 없음 / 없음 |
| 연락처 | 주소록 접근 없음 | 없음 / 없음 |
| 앱 활동 | 실행 가능한 설치 앱, 앱 검색, 규칙 및 요청 기록을 기기에서만 처리 | 없음 / 없음 |
| 웹 탐색 | 방문 기록 접근 없음 | 없음 / 없음 |
| 앱 정보 및 성능 | 자체 분석 SDK 없음 | 결제 SDK 진단 확인 |
| 기기 또는 기타 ID | 페어링 주소와 설치별 난수로 만든 가명값은 로컬 매칭에만 사용 | 없음 / 없음 |

- **후속 문항** — Google Play 결제와 관련된 수집 목적, 필수·선택 수집, 임시 처리, 전송 중 암호화 여부를 확인합니다. 독립 보안 검토 인증을 주장하지 않습니다.
- **계정 생성 방법** — 앱에서 계정을 만들 수 없음. 외부 계정 로그인도 없음. 계정 삭제 웹 주소는 해당 없음.
- **데이터 삭제** — 서버에 보유한 앱 기록이 없어 별도 서버 삭제 요청 페이지가 없습니다. 선택한 앱의 삭제를 AutoRun이 확인하면 해당 규칙을 지우며, 저장공간 삭제로 모든 로컬 기록을 지웁니다. 권한 철회만으로 설정이 지워지지는 않습니다.

## IARC 콘텐츠 등급

연락처는 kjuns1@naver.com입니다. 유형은 **기타 앱(도구)**입니다. 아래 내용은 화면에 나타나는 질문과 대조할 답변입니다. 최종 국가별 등급은 설문 제출 후 IARC가 산출합니다.

| 질문 주제 | 응답 근거 |
| --- | --- |
| 폭력과 상해 | 설정한 조건에 따라 다른 앱 열기를 요청합니다. 자체 전투나 폭력 장면은 없습니다. 폭력 표현 없음. |
| 공포, 유혈, 성적 콘텐츠, 노출, 욕설, 차별 | 모두 없음 |
| 술·담배·약물, 범죄 조장 | 모두 없음 |
| 현금 도박, 모의 도박, 경품, 유료 무작위 상품 | 모두 없음 |
| 사용자 교류, 이용자 공개 콘텐츠, 위치 공유 | 모두 없음 |
| 디지털 구매, 구독, 광고 | 선택형 일회성 인앱 구매 있음. 구독 및 광고 없음 |
| 무제한 인터넷 접근, 웹 브라우저, 온라인 콘텐츠 피드 | 없음. 다른 앱 실행 요청만 하며 대상 앱의 콘텐츠를 내장하지 않음 |

## 기타 선언과 조건부 양식

| 항목 | 선택 및 근거 |
| --- | --- |
| 광고 포함 / 광고 ID | 각각 아니요. 광고 네트워크와 광고 ID 권한 없음 |
| 정부 관련 앱 | 아니요. 정부 기관을 대리하지 않음 |
| 금융 기능 | 금융 기능을 제공하지 않음. 거래·대출·자산 관리·보상 서비스 없음 |
| 건강 앱 | 건강 관련 기능 없음. Health Connect 접근 없음 |
| 뉴스 및 잡지 | 해당 없음. 뉴스 발행·모음 기능 없음 |
| 소셜·데이트 앱의 아동 안전 기준 | 소셜·데이트 앱에 해당하지 않음 |
| 생성형 AI | 생성형 콘텐츠 기능 없음 |
| 블록체인·토큰 자산 | 발행, 판매, 획득 기능 없음 |
| 민감 권한 | SMS·통화 기록, 전체 파일, 사진·영상, 백그라운드 위치, 접근성 서비스, VPN, 정확한 알람, 포그라운드 서비스, 전체 패키지 조회 권한 없음 |
| 앱별 권한 | 부팅 완료 수신, 블루투스 연결 및 제한된 런처 조회. 기본 신고서에 사용 사유 기재 |

## 참고 기준

[대상 연령](https://support.google.com/googleplay/android-developer/answer/9867159?hl=ko) · [가족 정책](https://support.google.com/googleplay/android-developer/answer/9893335?hl=ko) · [데이터 보안](https://support.google.com/googleplay/android-developer/answer/10787469?hl=ko) · [계정 삭제](https://support.google.com/googleplay/android-developer/answer/13327111?hl=ko) · [콘텐츠 등급](https://support.google.com/googleplay/android-developer/answer/9859655?hl=ko) · [권한](https://support.google.com/googleplay/android-developer/answer/16558241?hl=ko)
