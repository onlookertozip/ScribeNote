"""
OpenAI API를 사용한 PDF 내용 요약 프로그램
extracted_texts 폴더의 텍스트 파일들을 읽어서 OpenAI API로 요약합니다.
"""

import os
from pathlib import Path
from openai import OpenAI


def read_extracted_text(text_file_path):
    """
    추출된 텍스트 파일을 읽습니다.
    
    Args:
        text_file_path (str): 텍스트 파일 경로
        
    Returns:
        str: 파일 내용
    """
    try:
        with open(text_file_path, 'r', encoding='utf-8') as f:
            return f.read()
    except Exception as e:
        return f"오류 발생: {str(e)}"


def summarize_text_with_openai(text, api_key, model="gpt-4o-mini", max_tokens=1000):
    """
    OpenAI API를 사용하여 텍스트를 요약합니다.
    
    Args:
        text (str): 요약할 텍스트
        api_key (str): OpenAI API 키
        model (str): 사용할 모델 (기본값: gpt-4o-mini)
        max_tokens (int): 요약 최대 토큰 수
        
    Returns:
        str: 요약된 텍스트
    """
    try:
        client = OpenAI(api_key=api_key)
        
        # 텍스트가 너무 길면 처음 부분만 사용 (약 15,000자)
        text_to_summarize = text[:15000] if len(text) > 15000 else text
        
        response = client.chat.completions.create(
            model=model,
            messages=[
                {
                    "role": "system",
                    "content": "당신은 학술 논문을 요약하는 전문가입니다. 논문의 핵심 내용을 명확하고 간결하게 요약해주세요."
                },
                {
                    "role": "user",
                    "content": f"다음 논문의 내용을 한국어로 요약해주세요:\n\n{text_to_summarize}"
                }
            ],
            max_tokens=max_tokens,
            temperature=0.7
        )
        
        return response.choices[0].message.content
    
    except Exception as e:
        return f"요약 중 오류 발생: {str(e)}"


def summarize_all_pdfs(
    extracted_texts_folder="extracted_texts",
    output_folder="summaries",
    api_key=None,
    model="gpt-4o-mini"
):
    """
    추출된 모든 PDF 텍스트를 OpenAI API로 요약합니다.
    
    Args:
        extracted_texts_folder (str): 추출된 텍스트 파일들이 있는 폴더
        output_folder (str): 요약을 저장할 폴더
        api_key (str): OpenAI API 키
        model (str): 사용할 OpenAI 모델
    """
    if not api_key:
        print("오류: OpenAI API 키가 필요합니다.")
        return
    
    # 폴더 확인
    texts_path = Path(extracted_texts_folder)
    if not texts_path.exists():
        print(f"오류: '{extracted_texts_folder}' 폴더를 찾을 수 없습니다.")
        return
    
    # 출력 폴더 생성
    output_path = Path(output_folder)
    output_path.mkdir(exist_ok=True)
    
    # 텍스트 파일 목록 가져오기
    text_files = list(texts_path.glob("*.txt"))
    
    if not text_files:
        print(f"'{extracted_texts_folder}' 폴더에 텍스트 파일이 없습니다.")
        return
    
    print(f"\n총 {len(text_files)}개의 텍스트 파일을 찾았습니다.")
    print("="*80)
    print(f"사용 모델: {model}")
    print("="*80)
    
    summaries_info = []
    
    # 각 텍스트 파일 처리
    for idx, text_file in enumerate(text_files, 1):
        print(f"\n[{idx}/{len(text_files)}] 요약 중: {text_file.name}")
        
        # 텍스트 읽기
        content = read_extracted_text(str(text_file))
        
        # OpenAI API로 요약
        print("   → OpenAI API 호출 중...")
        summary = summarize_text_with_openai(content, api_key, model)
        
        # 요약 파일명 생성
        output_filename = text_file.stem + "_요약.txt"
        output_file_path = output_path / output_filename
        
        # 요약을 파일로 저장
        with open(output_file_path, 'w', encoding='utf-8') as f:
            f.write(f"원본 파일: {text_file.name}\n")
            f.write(f"요약 모델: {model}\n")
            f.write(f"{'='*80}\n\n")
            f.write("### 요약 내용\n\n")
            f.write(summary)
        
        print(f"   ✓ 저장 완료: {output_file_path}")
        
        # 요약 정보 저장
        summaries_info.append({
            'original_file': text_file.name,
            'summary_file': output_filename,
            'summary': summary
        })
    
    print("\n" + "="*80)
    print(f"✓ 모든 PDF 요약 완료!")
    print(f"✓ 요약 파일 위치: {output_path.absolute()}")
    
    return summaries_info


def main():
    """메인 함수"""
    print("="*80)
    print("OpenAI API를 사용한 PDF 내용 요약 프로그램")
    print("="*80)
    
    # OpenAI API 키 설정 (환경 변수에서 가져오기)
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        print("오류: OPENAI_API_KEY 환경 변수를 설정해주세요.")
        print("예: export OPENAI_API_KEY='your-api-key-here'")
        return
    
    # 모델 설정
    model = "gpt-4o-mini"
    
    # 요약 실행
    summaries_info = summarize_all_pdfs(
        extracted_texts_folder="extracted_texts",
        output_folder="summaries",
        api_key=api_key,
        model=model
    )
    
    # 통합 요약 보고서 생성
    if summaries_info:
        report_path = Path("summaries") / "전체_요약_보고서.md"
        with open(report_path, 'w', encoding='utf-8') as f:
            f.write("# PDF 논문 요약 보고서\n\n")
            f.write(f"**사용 모델**: {model}\n")
            f.write(f"**요약 논문 수**: {len(summaries_info)}개\n\n")
            f.write("---\n\n")
            
            for idx, info in enumerate(summaries_info, 1):
                f.write(f"## {idx}. {info['original_file']}\n\n")
                f.write(f"{info['summary']}\n\n")
                f.write("---\n\n")
        
        print(f"\n✓ 통합 요약 보고서 생성: {report_path.absolute()}")


if __name__ == "__main__":
    main()

