# Chrome Extension 코딩 가이드 (Codex/코딩 에이전트 전달용)
Task: **Korean ↔ English 번역 크롬 확장 프로그램** (2개 페이지: 번역 UI + 설정 페이지)

> 목표: 사용자가 팝업(번역 페이지)에서 한국어/영어를 상호 번역하고, 설정 페이지에서 API URL과 API Key를 입력/저장하여 확장 프로그램이 해당 API를 호출해 번역 결과를 보여준다.

---

## 0) 핵심 요구사항 요약

### 기능
1. **번역 페이지 (Popup)**  
   - 제공된 와이어프레임  레이아웃 참고 /Users/jeahyungchung/Project/chrome_ext/b_translate/wireframe.png, 
   - Source 언어 선택(ko/en/auto), Target 언어 선택(ko/en)
   - 입력 텍스트 영역 + Translate 버튼
   - 결과 출력 영역 + Copy(클립보드 복사) 버튼
   - Swap(언어 스왑) 버튼(선택)
   - API URL / API Key가 미설정이면 “설정 페이지로 이동” 안내

2. **설정 페이지 (Options)**  
   - API URL 입력
   - API Key 입력(비밀번호 타입)
   - Save 버튼
   - 저장 성공/실패 토스트/메시지 표시
   - 저장값은 `chrome.storage.sync` (가능하면 sync, 제한 문제 있으면 local fallback)

### 번역 방향
- Korean → English
- English → Korean
- (선택) Source=auto이면 간단한 언어 감지(한글 포함 여부)로 ko/en 추정

---

## 1) 기술 스택 / 구현 방식 권장

### 권장
- **Chrome Extension Manifest V3**
- UI: 순수 HTML/CSS/JS (프레임워크 없이)  
  - 이유: 가볍고 Codex가 빠르게 완성 가능
- 네트워크: `fetch()`로 API 호출 (Service worker 또는 popup에서 직접 호출)

### 아키텍처 권장
- Popup(UI) ↔ Options(설정) ↔ (선택) Service Worker(백그라운드)
- 설정 저장/읽기: `chrome.storage.sync`
- API 호출 시 공통 유틸: `src/shared/api.js`, `src/shared/storage.js`

---

## 2) 폴더 구조 (권장)

```
translator-extension/
  manifest.json
  src/
    popup/
      popup.html
      popup.css
      popup.js
    options/
      options.html
      options.css
      options.js
    shared/
      storage.js
      api.js
      lang.js
    assets/
      icon16.png
      icon48.png
      icon128.png
  README.md
```

---

## 3) UI/레이아웃 상세 (와이어프레임 반영)

### 3.1 Popup (번역 페이지) - 화면 요소
- Title: “AI Translator”
- Row 1:
  - Source dropdown (왼쪽)
  - Target dropdown (오른쪽)
- Row 2:
  - Input textarea (placeholder: “Please enter the content you want to translate”)
- Row 3:
  - 작은 버튼들 영역(선택):
    - Swap(↔)
    - Clear
  - Translate 버튼 (오른쪽 정렬)
- Row 4:
  - Output textarea/readonly div (placeholder: “Translated result”)
  - Copy 버튼 (하단 왼쪽/오른쪽)

> 스타일은 단순한 카드 형태 + 라운드 보더. Tailwind 없이 CSS로 구현.

### 3.2 Options (설정 페이지) - 화면 요소
- Title: “Settings”
- Form:
  - API URL (text)
  - API Key (password)
  - Save button
- 메시지:
  - 저장 성공: “Saved”
  - 저장 실패/검증 오류: “Please enter valid API URL / API Key”

---

## 4) 동작 시나리오

### 4.1 첫 실행
- Popup 열기 → 저장된 API 설정 읽기
- 설정 미존재 시:
  - Translate 버튼 비활성화 또는 클릭 시 안내
  - “Open Settings” 버튼/링크로 options 페이지 열기

### 4.2 번역 실행
1. 사용자가 Source/Target 선택 + 입력 텍스트 작성
2. Translate 클릭
3. 설정(API URL/Key) 로드
4. API 호출
5. 결과 표시
6. Copy 버튼으로 결과 복사 가능

### 4.3 언어 감지 (선택)
- Source가 `auto`일 때:
  - 입력에 한글(가-힣)이 포함되면 `ko`, 아니면 `en`
  - Target은 Source에 따라 반대로 자동 세팅(선택)

---

## 5) API 스펙 가정 (코딩 에이전트가 구현해야 할 인터페이스)

> 실제 API 스펙이 다를 수 있으므로, 아래 형태로 “어댑터”를 만들고 쉽게 수정 가능하도록 작성.

### 요청 (예시)
- URL: `${API_URL}/translate`
- Method: `POST`
- Headers:
  - `Content-Type: application/json`
  - `X-API-Key: ${API_KEY}` 
- Body JSON:
```json
{
  "source_language": "ko",
  "target_language": "en",
  "text": "안녕하세요"
}
```

### 응답 (예시)
```json
{
  "original_text": "Hello",
  "translated_text":"안녕",
   "source_language": "en",
   "target_language": "ko",
   "evaluation_score": 0.95,
  "attempts": 1

}
```

> 반드시 `src/shared/api.js`에서 한 곳에서만 API 호출 로직을 관리하게 만들 것.

---

## 6) Manifest V3 설정

### 필수
- `manifest_version: 3`
- `action.default_popup: "src/popup/popup.html"`
- `options_page: "src/options/options.html"`
- permissions:
  - `"storage"`
  - `"clipboardWrite"` (copy를 `navigator.clipboard`로 하면 없어도 되는 경우가 있으나, 브라우저 정책에 따라 필요할 수 있음)
- host_permissions:
  - `"<all_urls>"` 대신 **가능하면 최소 권한**으로:
    - 사용자가 입력하는 API URL이 도메인이 다양할 수 있어 난감하면 `<all_urls>` 사용, 대신 문서에 이유 명시
    - 더 안전한 방식: `https://*/` 형태로 제한하거나, Options에서 입력한 origin만 사용하도록 검증

### 예시 manifest.json (요지)
```json
{
  "name": "AI Translator",
  "description": "Korean ↔ English translator",
  "version": "0.1.0",
  "manifest_version": 3,
  "action": {
    "default_title": "AI Translator",
    "default_popup": "src/popup/popup.html"
  },
  "options_page": "src/options/options.html",
  "permissions": ["storage"],
  "host_permissions": ["<all_urls>"],
  "icons": {
    "16": "src/assets/icon16.png",
    "48": "src/assets/icon48.png",
    "128": "src/assets/icon128.png"
  }
}
```

---

## 7) 저장소(Storage) 설계

### 키 이름
- `apiUrl`: string
- `apiKey`: string

### 저장 함수 (shared/storage.js)
- `getSettings(): Promise<{ apiUrl: string, apiKey: string }>`
- `setSettings({ apiUrl, apiKey }): Promise<void>`

### 검증 규칙
- apiUrl:
  - 빈 값 불가
  - `new URL(apiUrl)` 파싱 가능해야 함
  - trailing slash 정리(선택)
- apiKey:
  - 빈 값 불가
  - 공백 trim

---

## 8) Popup 구현 상세 (src/popup/popup.js)

### 상태
- `sourceLang` (`auto|ko|en`)
- `targetLang` (`ko|en`)
- `inputText`
- `outputText`
- `loading`

### UX
- loading 시 버튼 disable + “Translating…” 표시
- 입력이 비어있으면 Translate 비활성화
- 결과 영역은 readonly (textarea) 또는 div
- 에러 처리:
  - 설정 없음: “Please set API URL/Key in Settings”
  - 네트워크 오류: “Network error”
  - API 오류: “API error: …”

### Options 열기
- `chrome.runtime.openOptionsPage()` 사용

---

## 9) Options 구현 상세 (src/options/options.js)

### 로드
- 페이지 열릴 때 `getSettings()` 호출하여 input에 채움

### 저장
- Save 클릭
- 검증
- `setSettings()` 호출
- 성공 메시지 표시(3초 후 자동 숨김)

---

## 10) 공통 유틸 구현 상세

### 10.1 src/shared/lang.js
- `detectSourceLang(text): "ko"|"en"`
  - 한글 정규식: `/[가-힣]/`
- `getDefaultTarget(source): "en"|"ko"`

### 10.2 src/shared/api.js
- `translate({ apiUrl, apiKey, source, target, text }): Promise<string>`
- 헤더는 한 곳에서만 정의
- 응답 파싱 실패 시 명확한 에러 메시지

---

## 11) 보안/안전 주의사항 (최소 요건)

- API Key는 사용자 로컬/동기 저장소에 저장되며 **완전한 보안 저장소가 아님**을 문서에 명시
- 가능한 경우:
  - API Key를 짧은 만료 토큰으로 사용
  - 서버에서 origin 제한 / rate limit 적용
- Options에 “키를 공유하지 마세요” 안내(선택)

---

## 12) 테스트 체크리스트

- [ ] 설치 후 Popup 열었을 때 설정 없으면 안내 문구 + 설정 링크 동작
- [ ] Options에서 저장 → Popup에서 즉시 반영
- [ ] ko→en 번역 정상 동작
- [ ] en→ko 번역 정상 동작
- [ ] auto 감지 시 한글 포함/미포함에 따라 동작
- [ ] 빈 입력 시 번역 불가 처리
- [ ] API 장애/오류 메시지 UI에 표시
- [ ] Copy 버튼 동작

---

## 13) 빌드/실행 방법 (개발자 모드 로드)

1. Chrome에서 `chrome://extensions` 이동
2. 우측 상단 “Developer mode” 활성화
3. “Load unpacked” 클릭
4. 프로젝트 루트 `translator-extension/` 폴더 선택
5. 툴바에서 확장 아이콘 클릭 → Popup 확인
6. 설정 페이지 진입 후 API URL/Key 저장 → 번역 테스트

---

## 14) 코딩 에이전트에게 요구하는 산출물

- 위 폴더 구조대로 **완성된 소스코드**
- `manifest.json` 포함 (MV3)
- Popup/Options UI 구현
- `storage.js`, `api.js`, `lang.js` 유틸 구현
- 간단한 `README.md` (설치/설정/사용법/주의사항)

---

## 15) 구현 시 유의사항 (실수 방지)

- MV3에서는 background 페이지 대신 **service worker**를 쓰지만, 본 프로젝트는 **popup에서 직접 fetch**해도 됨(간단).  
  - 단, CORS/권한 이슈가 있으면 host_permissions와 API 서버 CORS 설정을 점검.
- popup은 DOM이 닫히면 상태가 날아가므로, 필요 시 마지막 입력/결과를 storage에 저장(선택).
- Options에서 URL 입력 시 `https://` 포함하도록 유도.


# 추가기능
- popup 페이지 우측 상단에  설정 아이콘을 표시하고 이 버튼을 클릭하면 설정 페이지로 이동 하도록 하세요
- 설정 페이지에서 다시 팝업 페이지로 이동 하는 버튼을 적당한 위치에 추가 하세요
- 번역 버튼을 클릭하면 404에러가 발생하는데 fetch 함수에서 설정값을 사용하고 있는지 확인해 주세요