"""
PDF 텍스트 추출 프로그램
repository/pdfs 폴더에 있는 모든 PDF 파일에서 텍스트를 추출합니다.
"""

import os
import pdfplumber
from pathlib import Path


def extract_text_from_pdf(pdf_path):
    """
    PDF 파일에서 텍스트를 추출합니다.
    
    Args:
        pdf_path: PDF 파일 경로
        
    Returns:
        추출된 텍스트 문자열
    """
    text = ""
    try:
        with pdfplumber.open(pdf_path) as pdf:
            print(f"  - 총 {len(pdf.pages)} 페이지 처리 중...")
            for page_num, page in enumerate(pdf.pages, 1):
                page_text = page.extract_text()
                if page_text:
                    text += f"\n{'='*80}\n"
                    text += f"페이지 {page_num}\n"
                    text += f"{'='*80}\n"
                    text += page_text + "\n"
        return text
    except Exception as e:
        print(f"  - 오류 발생: {str(e)}")
        return None


def save_text_to_file(text, output_path):
    """
    추출된 텍스트를 파일로 저장합니다.
    
    Args:
        text: 저장할 텍스트
        output_path: 출력 파일 경로
    """
    try:
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(text)
        print(f"  - 저장 완료: {output_path}")
    except Exception as e:
        print(f"  - 저장 오류: {str(e)}")


def process_pdfs(pdf_folder, output_folder):
    """
    폴더 내 모든 PDF 파일을 처리합니다.
    
    Args:
        pdf_folder: PDF 파일들이 있는 폴더 경로
        output_folder: 추출된 텍스트를 저장할 폴더 경로
    """
    # 출력 폴더 생성
    os.makedirs(output_folder, exist_ok=True)
    
    # PDF 파일 목록 가져오기
    pdf_files = list(Path(pdf_folder).glob("*.pdf"))
    
    if not pdf_files:
        print(f"'{pdf_folder}' 폴더에 PDF 파일이 없습니다.")
        return
    
    print(f"\n총 {len(pdf_files)}개의 PDF 파일을 찾았습니다.\n")
    
    # 각 PDF 파일 처리
    success_count = 0
    for idx, pdf_path in enumerate(pdf_files, 1):
        print(f"[{idx}/{len(pdf_files)}] {pdf_path.name} 처리 중...")
        
        # 텍스트 추출
        text = extract_text_from_pdf(pdf_path)
        
        if text:
            # 출력 파일명 생성 (PDF 파일명.txt)
            output_filename = pdf_path.stem + ".txt"
            output_path = os.path.join(output_folder, output_filename)
            
            # 텍스트 저장
            save_text_to_file(text, output_path)
            success_count += 1
        
        print()
    
    print(f"{'='*80}")
    print(f"완료: {success_count}/{len(pdf_files)} 개의 파일이 성공적으로 처리되었습니다.")
    print(f"추출된 텍스트는 '{output_folder}' 폴더에 저장되었습니다.")
    print(f"{'='*80}")


def main():
    """메인 함수"""
    # 경로 설정
    pdf_folder = "repository/pdfs"
    output_folder = "repository/extracted_texts"
    
    print("="*80)
    print("PDF 텍스트 추출 프로그램")
    print("="*80)
    
    # PDF 처리
    process_pdfs(pdf_folder, output_folder)


if __name__ == "__main__":
    main()

