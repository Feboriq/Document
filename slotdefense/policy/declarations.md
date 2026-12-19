# 텍스트 전선 2013 · 상세 설문과 심사 메모

`com.feboriq.slotdefense` · [기본 신고서](play-console.md) · [개인정보처리방침](privacy-policy.ko.md)

## 대상 연령과 가족 정책

아동을 포함한 전 연령 대상. **선택** — 만 5세 이하, 6~8세, 9~12세, 13~15세, 16~17세, 만 18세 이상. 가족 정책 적용 대상이며 실제 콘텐츠 등급은 IARC 설문 결과를 따릅니다.

대상 연령은 실제 설계 대상을 기준으로 합니다. IARC 등급은 별도입니다. 지역별 아동 연령 기준, SDK 적합성, 구매 화면의 문구와 가격 표시를 점검합니다. 특히 실제 돈과 게임 골드를 분명하게 구분하고 어린이에게 결제를 재촉하지 않도록 검토합니다.

## 앱 액세스

1. 로비에서 유닛 아이콘과 ‘공격·처치 정보’를 열어 능력과 게임 규칙을 확인합니다.
2. 첫 실행 기준 ‘9급 AI · 전투 시작’을 선택합니다. 양측은 빈 진영과 0G로 시작합니다. 골드가 모이면 유닛을 소환합니다. 급수전은 승리 +1점, 패배·기권 −1점, 무승부 0점입니다. 9급은 0점 아래로 내려가지 않고 2점에 8급으로 승급합니다. 상위 급수에서는 강등도 가능합니다. 1급 4점에 명인이 됩니다. 연습전은 승점에 영향을 주지 않습니다.
3. 로비의 ‘♡ 개발자 응원하기’에서 일회성 후원 상품을 확인하고 ‘닫기’로 돌아갑니다. 실제 결제는 게임 심사에 필요하지 않습니다.

**심사용 영문 설명**

> No game account, access code or purchase is required. In the lobby, tap “9급 AI · 전투 시작” to start a match against the computer. Wait for gold, then select a unit to summon it. Reach two points at Rank 9 to advance. Ranked wins add a point, losses and resignations cost a point, and draws leave points unchanged. Practice does not affect rank. The optional “♡ 개발자 응원하기” dialog uses Google Play for one-time purchases. Tap “닫기” to dismiss it. Purchases grant no gameplay benefits. Product availability depends on Google Play.

## 데이터 보안

| 항목 | 현재 확인한 처리 | 콘솔 판단 |
| --- | --- | --- |
| 앱 활동 · 게임 기록 | 전투 로그는 메모리에서 처리. 현재·최고 급수, 명인 여부, 승점, 급수전·연습전 전적과 중단한 급수전 재개 정보는 앱 내부 rank.bin에 저장 | 게임 기록 자체는 기기 전용. 수집·공유 대상에서 제외 |
| 금융 정보 · 구매 내역 | Google Play에서 상품 ID·구매 상태·토큰을 받고 승인 건의 토큰을 Play로 돌려보내 소비 처리 | 구매 내역 수집 여부 우선 확인. 목적은 앱 기능. 제3자 공유 여부는 아래 기준으로 판단 |
| 사용자 결제 정보 | 카드 정보는 Google Play가 직접 처리하고 앱이 읽지 않음 | 결제 서비스 직접 수집 예외가 충족되는 카드 정보는 앱 수집으로 신고하지 않음 |
| 앱 정보 및 성능 · 기기 또는 기타 ID | 앱 자체 광고·분석 코드 없음. 결제 라이브러리 및 전송 구성요소가 병합됨 | 진단, 앱 상호작용, 기기 식별자 전송은 실제 포함 SDK와 설정에서 확인 |
| 개인정보 · 이메일 | 앱 계정과 인앱 문의 양식 없음. 사용자가 외부 메일로 보내는 문의만 처리. 개발자 본인만 열람하고 문의 처리 완료 30일 후 해당 메일 삭제 | 앱 내 수집과 별도. 실제 인앱 전송이 추가되면 재분류 |
| 위치, 건강 및 피트니스, 메시지, 사진·동영상, 오디오, 파일 및 문서, 캘린더, 연락처, 웹 탐색 | 게임 기능에서 읽거나 보내지 않음 | 자체 기능 기준 해당 없음 |

**최종 선택 기준**

- FEBORIQ 지원 SDK 0.0.1과 Google Play Billing 9.2.1을 기준으로 검토했습니다. 앱에서 후원 창을 열지 않아도 로비가 활성화되면 미처리 구매를 조회할 수 있습니다. 후원 선택 여부만으로 모든 데이터 처리가 선택 사항이라고 답하지 않습니다.
- 실제 배포본에서 앱 또는 SDK가 신고 대상 정보를 기기 밖으로 전송하면 **예**를 선택합니다. 구매 내역이 해당하면 금융 정보 → 구매 내역 → 앱 기능을 검토합니다. 데이터별로 필수·선택, 임시 처리, 공유 여부, 목적을 기재합니다. 사용자에게 수집을 거절할 선택권이 있는지 따로 확인합니다.
- 서비스 제공업체 예외와 이용자가 직접 시작한 거래의 공유 예외는 실제 처리 조건을 충족하는 범위에서만 적용합니다. 자동 조회와 결제 대행사의 자체 목적 처리는 별도로 확인합니다. 기기 내 메모리 처리와 외부 서버의 임시 처리를 혼동하지 않습니다.
- 모든 활성 버전의 결제 및 진단 통신을 확인한 결과 신고할 수집·공유가 전혀 없을 때만 **아니요**를 선택합니다. 전송 암호화도 모든 관련 경로를 확인한 후 답합니다. 독립 보안 검토 인증을 주장하지 않습니다.
- 앱 계정은 만들지 않습니다. 기기에서 데이터 삭제 또는 제거로 진행 기록을 지울 수 있습니다. Google Play 주문 내역은 별도로 관리되며 앱 삭제가 환불을 의미하지 않습니다.

## IARC 콘텐츠 등급

| 문항 | 답변 근거 |
| --- | --- |
| 분류 | 게임 · 1인 전략 게임. 기기 내 컴퓨터 상대이며 온라인 상대가 아닙니다. |
| 폭력 | 전투 표현 있음. 작은 도트 병사와 판타지 캐릭터가 자동으로 싸우고 체력이 줄며 유닛이 사라집니다. 공격·처치 문구가 있습니다. 사람 형태의 대상과 판타지 대상을 모두 검토합니다. 실제 유혈·신체 훼손 묘사는 확인되지 않았습니다. |
| 구매와 무작위성 | 실제 화폐로 선택적 후원 가능. 유료 무작위 상품 없음. 확률에 따른 전투 피해는 구매와 연결되지 않습니다. |
| 도박과 보상 | 베팅·현금 환전·실물 보상 없음. 유닛 판매 시 돌아오는 골드는 게임 안에서만 사용합니다. |
| 상호작용 | 채팅, 사용자 게시물, 위치 공유, 온라인 대전 없음. |
| 기타 | 성적 콘텐츠, 욕설, 약물·주류, 현실적인 공포 표현은 검토한 게임 내용에서 확인되지 않았습니다. 최종 화면과 모든 문구를 다시 확인합니다. |

## 금융 기능과 판매자 상태

게임에 은행, 대출, 디지털 지갑, 송금, 투자, 보험, 리워드 교환, 크라우드펀딩 플랫폼 기능은 없습니다. 금융 기능은 ‘앱에서 금융 기능을 제공하지 않음’으로 작성합니다. 별도로 인앱 구매를 표시하고, 디지털 혜택 없는 후원 방식이 Play 결제 정책에 맞는지 출시 전에 확인합니다.

무료·무광고이며 보상 없는 일회성 후원을 선택할 수 있습니다. 판매자 지위는 계정 전체의 영업 활동과 배포 국가를 확인한 뒤 계정 소유자가 신고합니다. [공개 이용약관](https://feboriq.github.io/document/slotdefense/policy/terms/)

## 공식 기준

[데이터 보안과 결제 처리 예외](https://support.google.com/googleplay/android-developer/answer/10787469?hl=ko) · [사용자 데이터](https://support.google.com/googleplay/android-developer/answer/10144311?hl=ko) · [타겟층](https://support.google.com/googleplay/android-developer/answer/9867159?hl=ko) · [가족 정책](https://support.google.com/googleplay/android-developer/answer/9893335?hl=ko) · [등급](https://support.google.com/googleplay/android-developer/answer/9859655?hl=ko) · [결제](https://support.google.com/googleplay/android-developer/answer/10281818?hl=ko) · [금융 기능](https://support.google.com/googleplay/android-developer/answer/13849271?hl=ko) · [판매자 상태](https://support.google.com/googleplay/android-developer/answer/17594752?hl=ko)
