# PDF 텍스트 추출 프로그램

`repository/pdfs` 폴더에 있는 PDF 파일들의 텍스트를 추출하는 프로그램입니다.

## 설치 방법

1. 필요한 라이브러리를 설치합니다:
```bash
pip install -r requirements.txt
```

## 사용 방법

### 기본 사용법
```bash
python extract_pdf_text.py
```

프로그램을 실행하면:
1. `repository/pdfs` 폴더의 모든 PDF 파일을 자동으로 찾습니다
2. 각 PDF 파일에서 텍스트를 추출합니다
3. 추출된 텍스트를 `extracted_texts` 폴더에 `.txt` 파일로 저장합니다
4. 추출 후 특정 PDF의 텍스트를 미리볼 수 있는 대화형 모드로 전환됩니다

## 출력 결과

- 추출된 텍스트 파일은 `extracted_texts` 폴더에 저장됩니다
- 각 텍스트 파일은 원본 PDF 파일명과 동일한 이름으로 저장됩니다 (확장자만 `.txt`)
- 각 페이지는 구분선으로 분리되어 있습니다

## 현재 처리 가능한 PDF 파일들

- Attention Is All You Need-1706.03762v7.pdf
- Efficient Estimation of Word Representations in-1301.3781v3.pdf
- Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks-2005.11401v4.pdf
- Training language models to follow instructions-2203.02155v1.pdf
- Universal Language Model Fine-tuning for Text Classification-1801.06146v5.pdf

## 요구사항

- Python 3.7 이상
- pdfplumber 라이브러리

## 특징

- 🚀 간단하고 빠른 텍스트 추출
- 📄 페이지별 구분으로 읽기 쉬운 출력
- 💾 자동으로 텍스트 파일 저장
- 🔍 대화형 미리보기 기능
- ⚠️ 오류 처리 및 친절한 메시지

