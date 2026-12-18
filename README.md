# FEBORIQ · Android 앱

<img src="common/feboriq.png" width="54" height="54" alt=""> 제작사 **FEBORIQ** · [페보리큐 공식 홈페이지](https://feboriq.github.io/) · [전체 앱](https://feboriq.github.io/apps/) · [문서 목록](https://feboriq.github.io/document/)

## 앱 목록 자동 반영

등록 하네스가 준비한 `<app>/card.json`을 해당 앱의 아이콘·소개·정책 자료와 함께 검토해 PR에 포함합니다. 공개용 제목, 분류(game 또는 utility), 표시 분류, 설명, 대표 순서(0 제외, 1~3 각각 한 개), 배지(빈 문자열, new, updated), 출시 확인 후에만 play에 패키지명(기본 null)을 사용합니다. 새 앱의 약관 기본 테마는 자동으로 제공됩니다. 문서 원본, README의 공개 링크와 공통 신고 자료 검토는 계속 필요합니다.

`python3 -I .github/check.py`로 검사합니다. main에서 Pages가 승인된 카드로 [apps.json](https://feboriq.github.io/document/apps.json)과 문서 목록을 생성합니다. 등록 패키지나 프로필 원본을 공개하지 마세요.

## 기존 앱의 Play Console 선언

**어플 자동실행(JS_AutoRun)** · `jskang.jun.js_autorun`

| 앱 콘텐츠 항목 | 작성 자료 |
| --- | --- |
| 개인정보처리방침 | [공개 방침](https://feboriq.github.io/document/js-autorun) · [URL 등록 절차](js-autorun/privacy-policy.md) |
| 타겟층 및 콘텐츠 | [대상 연령과 콘텐츠](js-autorun/target-audience.md) |
| 데이터 보안 | [수집·공유와 삭제](js-autorun/data-safety.md) |
| 금융 기능 | [금융 기능 유무](js-autorun/financial-features.md) |
| 앱 수준 판매자 상태 | [앱별 선언](js-autorun/app-trader-status.md) |

위 자료는 구버전 전용입니다. 아래 AutoRun과 패키지 및 정책 주소가 다릅니다. Play Console에서 해당 패키지를 선택하고 각 항목을 저장한 뒤 게시 개요에서 미완료 항목과 검토 상태를 확인하세요.

**삭제 전 확인**  [Google의 직접 삭제 요건](https://support.google.com/googleplay/android-developer/answer/9023647?hl=ko)에 따라 계정 소유자는 게시 취소, 검토 중인 변경사항 해소, 활성 설치 기기 1,000대 미만, 거부·차단·정지 여부를 확인합니다. 설치 이력이 있는 수익 창출 앱은 지원팀에 문의합니다. 삭제 확인에는 패키지 이름과 개발자 계정 등록 거래 ID가 필요합니다. 선언 완료만으로 삭제 가능 여부가 결정되지는 않습니다.

## FEBORIQ 앱

앱별 정책 문서를 작성하거나 갱신할 때는 앱 콘셉트에 맞는 소개 페이지도 함께 만들고 검토합니다. 소개는 `intro/index.html`, 개인정보처리방침은 `policy/index.html`에 각각 읽기 전용 HTML 한 파일로 작성합니다. 소개에서 방침으로 연결하고 아래 표와 Pages 배포 목록에 두 페이지를 등록합니다.

Play Console의 개인정보처리방침 URL에는 **공개 방침** 주소를 사용합니다. `policy/` 아래에 한국어와 영어 원문, 공개 HTML, 신고 자료를 모았습니다.

| 앱 | 소개 | 공개 방침 | 원문 | 콘솔 입력 | 상세 설문 | 이용약관 |
| --- | --- | --- | --- | --- | --- | --- |
| <img src="chess/icon.png" width="40" height="40" alt=""> 체스 | [소개](https://feboriq.github.io/document/chess/intro/) | [공개 방침](https://feboriq.github.io/document/chess/policy/) | [한국어](chess/policy/privacy-policy.ko.md) · [English](chess/policy/privacy-policy.md) | [신고서](chess/policy/play-console.md) | [답변 및 근거](chess/policy/declarations.md) | [이용약관](https://feboriq.github.io/document/chess/policy/terms/) · [원문](chess/policy/terms.md) |
| <img src="fivemok/icon.png" width="40" height="40" alt=""> 5mok · 오목 | [소개](https://feboriq.github.io/document/fivemok/intro/) | [공개 방침](https://feboriq.github.io/document/fivemok/policy/) | [한국어](fivemok/policy/privacy-policy.ko.md) · [English](fivemok/policy/privacy-policy.md) | [신고서](fivemok/policy/play-console.md) | [답변 및 근거](fivemok/policy/declarations.md) | [이용약관](https://feboriq.github.io/document/fivemok/policy/terms/) · [원문](fivemok/policy/terms.md) |
| <img src="janggi/icon.png" width="40" height="40" alt=""> 장기 | [소개](https://feboriq.github.io/document/janggi/intro/) | [공개 방침](https://feboriq.github.io/document/janggi/policy/) | [한국어](janggi/policy/privacy-policy.ko.md) · [English](janggi/policy/privacy-policy.md) | [신고서](janggi/policy/play-console.md) | [답변 및 근거](janggi/policy/declarations.md) | [이용약관](https://feboriq.github.io/document/janggi/policy/terms/) · [원문](janggi/policy/terms.md) |
| <img src="autorun/icon.png" width="40" height="40" alt=""> AutoRun | [소개](https://feboriq.github.io/document/autorun/intro/) | [공개 방침](https://feboriq.github.io/document/autorun/policy/) | [한국어](autorun/policy/privacy-policy.ko.md) · [English](autorun/policy/privacy-policy.md) | [신고서](autorun/policy/play-console.md) | [답변 및 근거](autorun/policy/declarations.md) | [이용약관](https://feboriq.github.io/document/autorun/policy/terms/) · [원문](autorun/policy/terms.md) |
| <img src="slotdefense/icon.png" width="40" height="40" alt=""> 텍스트 전선 2013 | [소개](https://feboriq.github.io/document/slotdefense/intro/) | [공개 방침](https://feboriq.github.io/document/slotdefense/policy/) | [한국어](slotdefense/policy/privacy-policy.ko.md) · [English](slotdefense/policy/privacy-policy.md) | [신고서](slotdefense/policy/play-console.md) | [답변 및 근거](slotdefense/policy/declarations.md) | [이용약관](https://feboriq.github.io/document/slotdefense/policy/terms/) · [원문](slotdefense/policy/terms.md) |

**텍스트 전선 2013**은 선택형 Google Play 후원이 포함된 개발판입니다. 서명 후보와 데이터 보안 최종 응답을 확인하기 전에는 신고서를 그대로 제출하지 마세요.

[개발자 계정 거래자 신고](common/trader-status.md) · [AutoRun 접근 고지와 동의](autorun/policy/consent.md)

공개 약관은 각 앱의 `policy/terms.md`에서 관리합니다. 수정 후 `python3 -I .github/terms.py`로 공개 HTML을 갱신하고 `python3 -I .github/check.py`로 원문과 대조합니다. 앱 로고 변경 시 각 앱의 `play/icon-512.png`를 이 저장소의 `<앱>/icon.png`에 복사하고 `python3 -I .github/icons.py`로 소개·방침·약관의 머리글과 탭 아이콘을 갱신합니다. 하단 제작사 표시는 별도 원본 `common/feboriq.png`를 사용합니다. Pages에는 소개·방침·약관 HTML과 구버전 JS_AutoRun의 방침만 게시합니다.

신고서와 상세 설문은 제출 준비 자료입니다. 체스·오목·장기·AutoRun의 12월 13일 후보는 후원 기능이 없는 버전입니다. 후원 포함 개발판에는 그 후보의 결제 및 데이터 보안 답변을 그대로 사용하지 마세요. 제출 전 활성 트랙 전체와 SDK, 파일 해시, 배포 국가를 대조하고 로그아웃 상태에서 주소를 확인하세요. 체스·오목·장기·텍스트 전선 2013은 아동을 포함한 전 연령, AutoRun은 만 13세 이상을 대상으로 합니다. 실제 콘텐츠 등급은 IARC 설문 결과를 따릅니다.

[Google Play 사용자 데이터 정책](https://support.google.com/googleplay/android-developer/answer/10144311) · [데이터 보안](https://support.google.com/googleplay/android-developer/answer/10787469)
