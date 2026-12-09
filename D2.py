## 모듈 D2. ox 한 문제씩 제시, 문제당 정답/오답 판단, 최종 채점 결과, 복습-종료버튼(D5로 이어짐)  

from tkinter import *  # tkinter의 모든 함수를 import
from tkinter import messagebox  # 메시지박스를 사용하기 위해 import 추가
import C  # C 파일의 문제생성결과를 사용하기 위해 임포트
import AB  # AB 파일에서 keyConcept_dic을 사용하기 위해 임포트

# 초기 설정
current_index = 0
correct_answers = 0

# 틀린 문제들을 저장할 리스트
incorrect_questions = []
review_correct_answers = 0  # 복습 시 맞춘 정답 개수를 저장할 변수
review_incorrect_answers = 0  # 복습 시 틀린 정답 개수를 저장할 변수


# ox문제 버튼에 연결될 OX 퀴즈 생성 함수
def ox_quiz(root):
    global oxQuiz_screen, oxQA_list, current_index, correct_answers
    
    # 새로운 창을 만들기 위해 Toplevel 사용
    oxQuiz_screen = Toplevel(root)
    oxQuiz_screen.title("OX 퀴즈")
    oxQuiz_screen.geometry("1000x400")
    # 퀴즈 리스트 생성
    oxQA_list = C.generate_ox_quiz(AB.keyConcept_dic)

    # 첫 번째 문제 표시
    if oxQA_list:
        display_question()
    else:
        messagebox.showinfo("퀴즈 없음", "출제할 문제가 없습니다!")
        oxQuiz_screen.destroy()

# 문제를 표시하는 함수
def display_question():
    global oxQuiz_screen, current_index, quiz_label

    # 현재 인덱스에 해당하는 질문과 정답을 가져옴
    question, correct_answer = oxQA_list[current_index]

    # 기존에 있는 위젯들을 제거하고 새로 추가
    for widget in oxQuiz_screen.winfo_children():
        widget.destroy()

    # 질문 라벨 추가
    quiz_label = Label(oxQuiz_screen, text=question, font=('Arial', 14))
    quiz_label.pack(pady=50)

    # O 버튼
    o_button = Button(oxQuiz_screen, text="O", font=('Arial', 14), command=lambda: check_answer(correct_answer, "O"))
    o_button.pack(side=LEFT, padx=50)

    # X 버튼
    x_button = Button(oxQuiz_screen, text="X", font=('Arial', 14), command=lambda: check_answer(correct_answer, "X"))
    x_button.pack(side=RIGHT, padx=50)

# 정답 확인 함수
def check_answer(correct_answer, user_answer):
    global current_index, correct_answers

    if correct_answer.lower() == user_answer.lower():
        correct_answers += 1
        messagebox.showinfo("정답", "정답입니다!")
    else:
        messagebox.showerror("오답", "틀렸습니다.")
        add_incorrect_question(oxQA_list[current_index][0], correct_answer, user_answer)  # 틀린 문제 추가

    # 다음 문제로 이동
    current_index += 1
    if current_index < len(oxQA_list):
        display_question()
    else:
        # 모든 문제를 완료한 경우 결과 표시
        show_result()

# 오답 저장 함수
def add_incorrect_question(question, correct_answer, user_answer):
    if user_answer != correct_answer:
        incorrect_questions.append((question, correct_answer))



# 결과 표시 함수
def show_result():
    global oxQuiz_screen, correct_answers, oxQA_list, review_correct_answers, review_incorrect_answers

    # 기존 창 파괴
    for widget in oxQuiz_screen.winfo_children():
        widget.destroy()

    # 점수 표시
    score_label = Label(oxQuiz_screen, text=f"퀴즈 완료!\n정답 개수: {correct_answers}/{len(oxQA_list)}", font=("Arial", 14, "bold"))
    score_label.pack(pady=20)

    # 복습 버튼 추가
    review_button = Button(oxQuiz_screen, text="복습", command=review_incorrect_questions, font=("Arial", 12))
    review_button.pack(pady=20)

    # 종료 버튼 추가
    end_button = Button(oxQuiz_screen, text="종료", command=oxQuiz_screen.destroy, font=("Arial", 12))
    end_button.pack(pady=20)


# 복습 함수
def review_incorrect_questions():
    global review_correct_answers, review_incorrect_answers
    review_correct_answers = 0  # 복습 시 정답 개수를 초기화
    review_incorrect_answers = 0  # 복습 시 오답 개수를 초기화

    if not incorrect_questions:
        messagebox.showinfo("복습 없음", "오답인 문제가 없습니다!")
        return

    # 복습 창 생성
    review_window = Toplevel()
    review_window.title("복습 - 오답 문제들")
    review_window.geometry("1000x400")

    question_label = Label(review_window, text="", font=("Arial", 12), wraplength=350, justify="center")
    question_label.pack(pady=20)

    score_label = Label(review_window, text=f"맞춘 개수: {review_correct_answers} / 틀린 개수: {review_incorrect_answers}", font=("Arial", 12, "bold"))
    score_label.pack(pady=10)

    question_index = 0

    def update_score_label():
        score_label.config(text=f"맞춘 개수: {review_correct_answers} / 틀린 개수: {review_incorrect_answers}")

    def next_question():
        nonlocal question_index
        if question_index < len(incorrect_questions):
            question, correct_answer = incorrect_questions[question_index]
            question_label.config(text=f"문제: {question}")
            question_index += 1
        else:
            update_score_label()  # 마지막 상태 업데이트
            messagebox.showinfo("복습 완료", f"모든 오답 문제 복습이 완료되었습니다!\n복습 중 맞춘 개수: {review_correct_answers}\n복습 중 틀린 개수: {review_incorrect_answers}")
            update_main_score()  # 메인 화면의 점수 업데이트
            show_result()  # 결과 화면 업데이트
            review_window.destroy()

    def check_answer(user_answer):
        global review_correct_answers, review_incorrect_answers
        nonlocal question_index
        if question_index == 0 or question_index > len(incorrect_questions):
            messagebox.showinfo("알림", "모든 문제를 복습했습니다. 다시 시도하려면 복습을 시작해주세요.")
            return

        if question_index - 1 >= 0 and question_index - 1 < len(incorrect_questions):
            question, correct_answer = incorrect_questions[question_index - 1]

            if user_answer == correct_answer:
                review_correct_answers += 1
                messagebox.showinfo("정답 확인", "정답입니다!")
                # 정답을 맞춘 경우 오답 리스트에서 제거
                incorrect_questions.pop(question_index - 1)
                question_index -= 1  # 리스트에서 제거했으므로 인덱스 조정
            else:
                review_incorrect_answers += 1
                messagebox.showerror("정답 확인", f"틀렸습니다. 정답은: {correct_answer}")

        update_score_label()
        next_question()

    # O 버튼 추가
    o_button = Button(review_window, text="O", font=("Arial", 10), width=10, height=2,
                      command=lambda: check_answer("O"))
    o_button.pack(side=LEFT, padx=100, pady=100)

    # X 버튼 추가
    x_button = Button(review_window, text="X", font=("Arial", 10), width=10, height=2,
                      command=lambda: check_answer("X"))
    x_button.pack(side=RIGHT, padx=100, pady=100)

    # 첫 번째 문제 표시
    next_question()

# 메인 화면 점수 업데이트 함수
def update_main_score():
    global correct_answers, review_correct_answers, review_incorrect_answers
    correct_answers += review_correct_answers
    # 복습 결과를 반영한 이후, 복습 정답 개수 및 오답 개수 초기화
    review_correct_answers = 0
    review_incorrect_answers = 0


# 복습 함수 연결
if __name__ == "__main__":
    root = Tk()
    root.title("OX 퀴즈 복습 예시")
    root.geometry("700x400")

    start_button = Button(root, text="OX 퀴즈 시작", command=lambda: ox_quiz(root))
    start_button.pack(pady=100)

    review_button = Button(root, text="복습 시작", command=review_incorrect_questions)
    review_button.pack(pady=100)

    root.mainloop()

