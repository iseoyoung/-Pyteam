## 모듈 D3. 빈칸 한 문제씩 제시, 문제당 정답/오답 판단, 최종 채점 결과, 복습-종료버튼(D5로 이어짐) 

from tkinter import *  # GUI를 위해 tkinter 의 모든 함수를 import
from tkinter import messagebox  
from C import generateBlankQuiz  # 빈칸 문제 생성 함수 import
import AB  # keyWord_dic과 keyConcept_dic을 가져오기 위해 AB 모듈 import

# 전역 변수 정의
incorrect_questions_blank = {}

# 빈칸 문제 버튼에 연결될 blank_quiz() 함수
def blank_quiz(root, incorrect_questions=None):
    global blankQA_list, current_index, correct_answers

    # 오답 리스트가 주어진 경우 복습 문제를 세팅, 그렇지 않으면 전체 문제를 생성
    if incorrect_questions:
        blankQA_list = list(incorrect_questions.items())
    else:
        keyWord_dic = AB.keyWord_dic
        keyConcept_dic = AB.keyConcept_dic
        blankQA_list = generateBlankQuiz(keyWord_dic, keyConcept_dic)

    current_index = 0
    correct_answers = 0

    # 빈칸 문제가 없을 경우 알림
    if not blankQA_list:
        messagebox.showinfo("알림", "빈칸 문제를 생성할 데이터가 없습니다.")
        return

    # 첫 번째 빈칸 문제 표시
    display_blank_quiz(root)

# 빈칸 문제를 표시하는 함수
def display_blank_quiz(root):
    global blankQuiz_screen, entry

    blankQuiz_screen = Toplevel(root)
    blankQuiz_screen.title("SKKU 퀴즈 - 빈칸 문제")
    blankQuiz_screen.geometry("1000x400")  

    item = blankQA_list[current_index]
    blankQuiz_label = Label(blankQuiz_screen, text=item[0], font=("Arial", 14))
    blankQuiz_label.pack(pady=50)

    entry = Entry(blankQuiz_screen, font=("Arial", 12), width=30)  # 사용자 입력을 위한 입력 칸 생성
    entry.insert(0, "빈칸에 들어갈 핵심어를 입력하세요.")  # 기본 텍스트 입력
    entry.pack(pady=10)

    # 엔트리 클릭 시 기본 텍스트 지우기
    def on_entry_click(event):
        if entry.winfo_exists() and entry.get() == "빈칸에 들어갈 핵심어를 입력하세요.":
            entry.delete(0, "end")  # 텍스트 지우기
            entry.config(fg="black")  # 텍스트 색을 검정으로 설정

    # 엔트리 입력 필드가 비었을 때 기본 텍스트로 복원하기
    def on_focusout(event):
        if entry.winfo_exists() and entry.get() == "":
            entry.insert(0, "빈칸에 들어갈 핵심어를 입력하세요.")  # 기본 텍스트로 복원
            entry.config(fg="gray")  # 텍스트 색을 회색으로 설정

    entry.bind("<FocusIn>", on_entry_click)  # 입력 필드 클릭 시 동작
    entry.bind("<FocusOut>", on_focusout)  # 입력 필드 포커스 아웃 시 동작

    okButton = Button(blankQuiz_screen, text="확인", font=("Arial", 10), fg="black", bg="white", width=10, height=2,
                      command=lambda: check_answer(root, entry.get(), item[1]))
    okButton.pack(pady=10)

# 정답을 확인하는 함수
def check_answer(root, user_input, correct_answer):
    global correct_answers, current_index, incorrect_questions_blank

    # 정답을 여러 단어로 분리
    correct_words = set(correct_answer.split(", "))
    user_words = set(user_input.split(", "))

    # 정답 확인 후 새로운 창에 표시
    mark_screen = Toplevel(root)
    mark_screen.title("SKKU 퀴즈 - 채점")
    mark_screen.geometry("1000x400")  # 창 크기 확대

    if user_words == correct_words:  # 모든 단어가 일치해야 정답으로 간주
        correct_answers += 1
        mark_label = Label(mark_screen, text="O", font=("Arial", 50, "bold"), fg="blue")
        result_label = Label(mark_screen, text="정답입니다", font=("Arial", 14), fg="blue")

        # 오답 목록에서 제거 (복습에서 제외)
        question = blankQA_list[current_index][0]
        if question in incorrect_questions_blank:
            del incorrect_questions_blank[question]

    else:
        mark_label = Label(mark_screen, text="X", font=("Arial", 50, "bold"), fg="red")
        result_label = Label(mark_screen, text="오답입니다", font=("Arial", 14), fg="red")

        question = blankQA_list[current_index][0]  # 빈칸 문제
        incorrect_questions_blank[question] = correct_answer  # 문제를 key로 정답을 값으로 저장 

    mark_label.pack(pady=15)
    result_label.pack(pady=10)

    next_button = Button(mark_screen, text="다음 문제", font=("Arial", 14), fg="black", bg="white", width=10, height=2,
                         command=lambda: [mark_screen.destroy(), next_quiz(root)])
    next_button.pack(pady=20)

# 다음 문제로 넘어가는 함수
def next_quiz(root):
    global current_index, blankQuiz_screen
    # 현재 빈칸 문제 창을 닫기
    if blankQuiz_screen is not None:
        blankQuiz_screen.destroy()
    
    current_index += 1
    if current_index < len(blankQA_list):
        display_blank_quiz(root)
    else:
        # 모든 문제를 완료한 경우
        score = f"{correct_answers}/{len(blankQA_list)}"
        from D5 import reviewOrEnd  # 여기에서 임포트하여 순환 임포트 방지
        reviewOrEnd(root, score, [], incorrect_questions_blank, {})  # 계산된 점수를 함수로 전달
