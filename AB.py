## 모듈 AB. 사용자의 강의 노트 업로드 + 사용자의 강의 노트로부터 개념:뜻, 핵심어 추출 

from tkinter import filedialog, messagebox
import os
from tkinter import *
from zipfile import ZipFile  # DOCX 파일을 압축 해제하고 내부 XML을 읽는 데 사용
import xml.etree.ElementTree as ET  # Word 파일 내부의 XML 데이터를 이용해 텍스트를 추출하는 데 사용
import re  # ' '로 묶인 핵심어를 추출하는 데 사용
import pdfplumber  # PDF 파일을 불러오는 데 사용

keyConcept_dic = {}  # "개념":"뜻" 으로 구성된 딕셔너리 (ex. "파이썬":"프로그래밍 언어")
keyWord_dic = {}  # "개념":(핵심어들 튜플) 로 구성된 딕셔너리 (ex. "파이썬": ("프로그래밍", "언어"))

# 사용자의 PDF 파일을 열고 텍스트로 변환하여 추출하는 함수
def uploadAndConvert_pdf(file_path):
    try:
        text = ""
        # pdfplumber를 사용하여 PDF 파일 열기 -> 추출해 text 변수로 저장
        with pdfplumber.open(file_path) as pdf:
            # 모든 페이지의 텍스트를 순회하며 추출
            for page in pdf.pages:
                extracted_text = page.extract_text()
                if extracted_text:
                    text += extracted_text + "\n"
        if not text.strip():  # 파일이 비었거나 추출된 텍스트가 없을 경우
            messagebox.showerror("오류", "PDF 파일에서 유효한 텍스트를 추출하지 못했습니다.")
        return text
    except Exception as e:
        messagebox.showerror("오류", f"PDF 파일을 처리하는 중 오류가 발생했습니다: {e}")
        return ""

# 사용자의 워드 파일을 열고 텍스트로 변환하여 추출하는 함수
def uploadAndConvert_docx(file_path):
    try:
        text = ""
        with ZipFile(file_path) as docx:
            xml_content = docx.read("word/document.xml")
            tree = ET.ElementTree(ET.fromstring(xml_content))
            root = tree.getroot()

            for elem in root.iter():
                if elem.tag.endswith("}t"):  # 텍스트 노드만 선택
                    text += elem.text if elem.text else ""
                    text += "\n"
        if not text.strip():  # 파일이 비었거나 추출된 텍스트가 없을 경우
            messagebox.showerror("오류", "DOCX 파일에서 유효한 텍스트를 추출하지 못했습니다.")
        return text
    except Exception as e:
        messagebox.showerror("오류", f"DOCX 파일을 처리하는 중 오류가 발생했습니다: {e}")
        return ""

# 사용자의 TXT 파일을 열고 텍스트로 변환하여 추출하는 함수
def uploadAndConvert_txt(file_path):
    text = ""
    encodings = ['utf-8', 'latin-1', 'cp1252', 'utf-16', 'ascii']  # 추가적인 인코딩 시도

    for encoding in encodings:
        try:
            with open(file_path, "r", encoding=encoding) as f:
                text = f.read()
            if text.strip():  # 텍스트가 비어 있지 않다면 성공으로 간주
                return text
        except UnicodeDecodeError:
            continue  # 다음 인코딩으로 시도
        except Exception as e:
            messagebox.showerror("오류", f"TXT 파일을 처리하는 중 오류가 발생했습니다: {e}")
            return ""

    # 모든 인코딩 시도가 실패했을 경우
    messagebox.showerror("오류", "TXT 파일에서 유효한 텍스트를 추출하지 못했습니다.")
    return ""

# 사용자의 파일을 열고 텍스트로 변환하여 추출하는 최종 함수
def uploadAndConvert_main():
    # 파일 선택창 열기
    file_path = filedialog.askopenfilename(
        title="강의노트를 업로드하세요",
        filetypes=[("Text files", "*.txt"), ("PDF files", "*.pdf"), ("Word files", "*.docx")]
    )

    if not file_path:
        messagebox.showerror("오류", "파일을 선택하지 않았습니다.")
        return ""

    # 파일 형식 확인 및 처리
    text = ""
    if file_path.endswith(".pdf"):
        text = uploadAndConvert_pdf(file_path)  # PDF 추출
    elif file_path.endswith(".docx"):
        text = uploadAndConvert_docx(file_path)  # DOCX 추출
    elif file_path.endswith(".txt"):
        text = uploadAndConvert_txt(file_path)  # TXT 추출
    else:
        messagebox.showerror("오류", "지원하지 않는 파일 형식입니다. PDF, DOCX, TXT 파일 중 하나를 업로드해 주세요.")
        return ""

    return text  # 텍스트 반환

# 추출된 텍스트 데이터를 저장하고 처리하는 함수
def uploadAndStore(text):
    if not text:
        messagebox.showerror("오류", "유효하지 않은 텍스트 데이터입니다.")
        return

    global keyConcept_dic, keyWord_dic
    keyConcept_dic.clear()  # 기존 데이터 초기화
    keyWord_dic.clear()  # 기존 데이터 초기화

    lines = text.splitlines()
    for line in lines:
        line = line.strip()

        # ':' 기호로 나누어져 있는지 확인
        if ":" in line:
            key, value = map(str.strip, line.split(":", 1))
            keyConcept_dic[key] = value

            # `' '`로 묶인 핵심어가 있는지 확인
            keywords = re.findall(r"[‘'](.*?)[’']", line)
            if keywords:
                cleaned_keywords = tuple(kw.replace("'", "").replace("‘", "").replace("’", "").strip() for kw in keywords)
                keyWord_dic[line] = cleaned_keywords

    # 결과 확인 및 GUI로 사용자에게 알림
    if not keyConcept_dic:
        messagebox.showwarning("경고", "구분된 텍스트(: 사용)가 없으므로 이후 OX 퀴즈와 서술형 문제에 응시할 수 없습니다.")
    if not keyWord_dic:
        messagebox.showwarning("경고", "핵심어(' ' 사용)가 없으므로 이후 빈칸 문제에 응시할 수 없습니다.")

    # 결과 알림 출력
    messagebox.showinfo("처리 완료", "파일 처리가 완료되었습니다.")

