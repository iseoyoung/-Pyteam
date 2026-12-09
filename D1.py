## 모듈 D1. 문제유형 버튼에 따라 각각 D2(ox) D3(빈칸) D4(서술형) 으로 연결 

from tkinter import *  # tkinter의 모든 함수를 import
import D2
import D3
import D4
import re

# 메인 윈도우(root) 정의
root = Tk()  # tkinter 메인 윈도우 생성
root.withdraw()  # 메인 윈도우 숨기기 (필요한 경우)

# '이다'를 '이/가 아니다'로 변환하는 함수
def modify_text(text):
    return re.sub(r'(\w+)이다', r'\1이/가 아니다', text)

# 문제 유형 선택 화면
def chooseQuiz(root):
    # 새로운 창 생성
    chooseQuiz_screen = Toplevel(root)
    chooseQuiz_screen.title("SKKU 퀴즈 - 문제유형 선택")
    chooseQuiz_screen.geometry("240x280")

    chooseQuiz_label = Label(chooseQuiz_screen, text="문제유형을 선택해주세요.", font=("Arial", 12, "bold"))
    chooseQuiz_label.pack(pady=10)

    # 문제 유형 선택 버튼
    oxQuizButton = Button(
        chooseQuiz_screen, text=modify_text("[난이도 하]\nOX 문제"), font=("Arial", 10), relief="raised", width=20, height=2,
        command=lambda: [chooseQuiz_screen.withdraw(), D2.ox_quiz(root)]
    )
    oxQuizButton.pack(pady=10)

    blankQuizButton = Button(
        chooseQuiz_screen, text=modify_text("[난이도 중]\n빈칸문제"), font=("Arial", 10), relief="raised", width=20, height=2,
        command=lambda: [chooseQuiz_screen.withdraw(), D3.blank_quiz(root)]
    )
    blankQuizButton.pack(pady=10)

    essayQuizButton = Button(
        chooseQuiz_screen, text=modify_text("[난이도 상]\n서술형 문제"), font=("Arial", 10), relief="raised", width=20, height=2,
        command=lambda: [chooseQuiz_screen.withdraw(), D4.essay_quiz(root, chooseQuiz_screen)]
    )
    essayQuizButton.pack(pady=10)

# 프로그램 시작을 위한 함수 정의
def main():
    root.deiconify()  # 메인 윈도우를 화면에 표시
    chooseQuiz(root)  # 문제 선택 화면으로 이동

if __name__ == "__main__":
    main()  # 메인 함수 호출
    root.mainloop()  # 이벤트 루프 실행

