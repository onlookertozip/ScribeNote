"""
PDF 텍스트 추출 프로그램
repository/pdfs 폴더에 있는 모든 PDF 파일의 텍스트를 추출합니다.
"""

import os
import pdfplumber
from pathlib import Path


def extract_text_from_pdf(pdf_path):
    """
    PDF 파일에서 텍스트를 추출합니다.
    
    Args:
        pdf_path (str): PDF 파일 경로
        
    Returns:
        str: 추출된 텍스트
    """
    text = ""
    try:
        with pdfplumber.open(pdf_path) as pdf:
            for page_num, page in enumerate(pdf.pages, 1):
                page_text = page.extract_text()
                if page_text:
                    text += f"\n{'='*80}\n"
                    text += f"페이지 {page_num}\n"
                    text += f"{'='*80}\n"
                    text += page_text + "\n"
        return text
    except Exception as e:
        return f"오류 발생: {str(e)}"


def extract_all_pdfs(pdf_folder, output_folder="extracted_texts"):
    """
    폴더 내 모든 PDF 파일의 텍스트를 추출하여 텍스트 파일로 저장합니다.
    
    Args:
        pdf_folder (str): PDF 파일들이 있는 폴더 경로
        output_folder (str): 추출된 텍스트를 저장할 폴더 경로
    """
    # PDF 폴더 확인
    pdf_path = Path(pdf_folder)
    if not pdf_path.exists():
        print(f"오류: '{pdf_folder}' 폴더를 찾을 수 없습니다.")
        return
    
    # 출력 폴더 생성
    output_path = Path(output_folder)
    output_path.mkdir(exist_ok=True)
    
    # PDF 파일 목록 가져오기
    pdf_files = list(pdf_path.glob("*.pdf"))
    
    if not pdf_files:
        print(f"'{pdf_folder}' 폴더에 PDF 파일이 없습니다.")
        return
    
    print(f"\n총 {len(pdf_files)}개의 PDF 파일을 찾았습니다.")
    print("="*80)
    
    # 각 PDF 파일 처리
    for idx, pdf_file in enumerate(pdf_files, 1):
        print(f"\n[{idx}/{len(pdf_files)}] 처리 중: {pdf_file.name}")
        
        # 텍스트 추출
        extracted_text = extract_text_from_pdf(str(pdf_file))
        
        # 출력 파일명 생성 (PDF 파일명에서 .pdf를 .txt로 변경)
        output_filename = pdf_file.stem + ".txt"
        output_file_path = output_path / output_filename
        
        # 텍스트 파일로 저장
        with open(output_file_path, 'w', encoding='utf-8') as f:
            f.write(f"원본 파일: {pdf_file.name}\n")
            f.write(f"{'='*80}\n\n")
            f.write(extracted_text)
        
        print(f"   ✓ 저장 완료: {output_file_path}")
    
    print("\n" + "="*80)
    print(f"✓ 모든 PDF 텍스트 추출 완료!")
    print(f"✓ 추출된 텍스트 파일 위치: {output_path.absolute()}")


def main():
    """메인 함수"""
    # PDF 파일이 있는 폴더 경로
    pdf_folder = "repository/pdfs"
    
    # 텍스트 추출 실행
    extract_all_pdfs(pdf_folder)
    
    # 추가 옵션: 콘솔에서 특정 PDF 미리보기
    print("\n" + "="*80)
    print("특정 PDF의 텍스트를 미리보고 싶으시면 PDF 파일명을 입력하세요.")
    print("종료하려면 Enter를 누르세요.")
    print("="*80)
    
    while True:
        filename = input("\nPDF 파일명: ").strip()
        if not filename:
            break
        
        if not filename.endswith('.pdf'):
            filename += '.pdf'
        
        pdf_path = Path(pdf_folder) / filename
        if pdf_path.exists():
            print(f"\n{filename}의 텍스트 추출 중...\n")
            text = extract_text_from_pdf(str(pdf_path))
            # 처음 2000자만 출력
            print(text[:2000])
            if len(text) > 2000:
                print("\n... (텍스트가 더 있습니다. 전체 내용은 extracted_texts 폴더의 파일을 확인하세요)")
        else:
            print(f"오류: '{filename}' 파일을 찾을 수 없습니다.")


if __name__ == "__main__":
    main()

