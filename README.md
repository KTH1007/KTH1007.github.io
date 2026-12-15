# 김태헌 이력서 (GitHub Pages)

신입 백엔드 개발자 김태헌의 웹 이력서입니다. 본문은 정적 HTML 한 파일이고, PDF는 배포할 때 자동으로 만들어집니다.

- 웹: https://kth1007.github.io/
- PDF: 페이지 우측 상단의 `PDF 다운로드` 버튼을 누르면 `resume.pdf`가 `김태헌 이력서.pdf` 이름으로 내려받아집니다. A4 2쪽이고, 브라우저 인쇄 창을 거치지 않아 날짜나 제목 머리글이 찍히지 않습니다.

## 구성

| 섹션 | 내용 |
| --- | --- |
| 요약 | 원인 파악, 기술 선택, 정합성 기준, 경력 한 줄 |
| 기술 | 백엔드, 데이터, 인프라와 검증, AI 활용 |
| 경력 | 라피치 풀스택 개발 인턴 (2026.04.28 ~ 2026.08.27) |
| 대표 프로젝트 | Ticket Rush |
| 운영 경험 | 모각작 |
| 기타 프로젝트 | Study-Recruit |
| 학력 | 성공회대학교 소프트웨어공학, 정보통신공학 복수전공 |
| 수상 및 활동 | 해커톤 대상, 해커톤 2등, ARTIPICK 해커톤, 대학 연합 IT 동아리, 정보처리기사, 컴퓨터활용능력 2급 |

## 파일

- `index.html`: 이력서 본문. 스타일은 파일 안에 있고, 인쇄용 스타일은 `@media print` 블록에 있습니다.
- `fonts/pretendard/`: Pretendard 웹폰트(400, 600, 700, 800 굵기)와 라이선스(SIL OFL 1.1). 어느 OS에서 열어도, PDF로 만들어도 같은 글꼴로 보이게 합니다.
- `scripts/build_pdf.py`: 헤드리스 Chromium으로 `index.html`을 A4 PDF로 만듭니다.
- `.github/workflows/deploy.yml`: `main`에 push하면 PDF를 새로 만들고 사이트와 함께 배포합니다.

## 배포 설정 (처음 한 번)

저장소 Settings -> Pages -> Build and deployment -> Source를 `GitHub Actions`로 바꿉니다. 이후에는 `index.html`을 고쳐서 push하면 PDF까지 자동으로 갱신됩니다.

## 로컬에서 PDF 확인

```bash
pip install playwright
python -m playwright install chromium
python scripts/build_pdf.py
```

## 수정 방법

문구는 `index.html` 안의 해당 섹션을 직접 고치면 됩니다. 프로젝트 불릿의 `증상:` 같은 머리말은 `<span class="lb">증상:</span>`으로 감싸면 강조 색이 들어갑니다.
