## D5. 종료함수 / 복습함수, 각 문제유형에 따라 복습진행

from tkinter import *
from tkinter import messagebox
import D2
import D3
import D4


# Tk 메인시작화면으로 돌아가는 종료 함수
def end():
    mark_screen.destroy()
    Tk.deiconify()  # Tk 루트화면 다시 복원 


def review_ox(root):
    if not incorrect_questions_ox:  # 오답 리스트가 비어있으면
        import D2
        D2.ox_quiz(root)  # 새로운 전체문제 보여주는 전체복습 
    else:  # 오답 리스트가 비어있지 않으면 
        import D2
        D2.ox_quiz(root, incorrect_questions_ox)  # 틀린 문제만 다시 복습


def review_blank(root):
    if not incorrect_questions_blank:  # 오답 리스트가 비어있으면
        import D3
        D3.blank_quiz(root)  # 새로운 전체문제 보여주는 전체복습
    else:  # 오답 리스트가 비어있지 않으면
        import D3
        D3.blank_quiz(root, incorrect_questions_blank)  # 틀린 문제만 다시 복습


def review_essay(root):
    if not incorrect_questions_essay:  # 오답 리스트가 비어있으면
        import D4
        D4.essay_quiz(root)  # 새로운 전체문제 보여주는 전체복습
    else:  # 오답 리스트가 비어있지 않으면
        import D4
        D4.essay_quiz(root, incorrect_questions_essay)  # 틀린 문제만 다시 복습


# 복습 + 종료 함수
def reviewOrEnd(root, finalScore, incorrect_questions_ox=None, incorrect_questions_blank=None, incorrect_questions_essay=None):
    score_screen = Toplevel(root)
    score_screen.title("SKKU 퀴즈 - 채점 결과")
    score_screen.geometry("450x400")
    score_label = Label(score_screen, text=f"문제 풀이가 완료되었습니다.\n \n 맞춘 개수/총 개수: {finalScore}", fg="black", font=("Arial", 20))
    score_label.pack(pady=40)

    # 복습 버튼
    reviewButton = Button(
        score_screen, text="복습", font=("Arial", 14), relief="groove", width=20, height=2,
        command=lambda: handle_review(root, incorrect_questions_ox, incorrect_questions_blank, incorrect_questions_essay, score_screen)
    )
    reviewButton.pack(side="left", padx=10, pady=10)

    # 종료 버튼
    endButton = Button(score_screen, text="종료", font=("Arial", 14), relief="groove", width=20, height=2,
                       command=score_screen.destroy)
    endButton.pack(side="right", padx=10, pady=10)

# 복습을 처리하는 함수
def handle_review(root, incorrect_questions_ox, incorrect_questions_blank, incorrect_questions_essay, score_screen):
    if not incorrect_questions_ox and not incorrect_questions_blank and not incorrect_questions_essay:
        messagebox.showinfo("복습 없음", "복습할 문제가 없습니다!")
    else:
        score_screen.destroy()
        review_all(root, incorrect_questions_ox, incorrect_questions_blank, incorrect_questions_essay)

# 각 문제 유형에 따라 복습을 시작하는 함수
def review_all(root, incorrect_questions_ox, incorrect_questions_blank, incorrect_questions_essay):
    if incorrect_questions_ox:
        import D2
        D2.review_incorrect_questions()  # OX 문제 복습 시작
    if incorrect_questions_blank:
        import D3
        D3.blank_quiz(root, incorrect_questions_blank)  # 빈칸 문제 복습 시작
    if incorrect_questions_essay:
        D4.review_essay(root)  # 서술형 문제 복습 시작
